import os
from dotenv import load_dotenv
from flask import Flask, jsonify, request
from flask_sqlalchemy import SQLAlchemy

load_dotenv()
# from flask_restful import Api, Resource, reqparse
from flask_jwt_extended import JWTManager, create_access_token, jwt_required, get_jwt_identity
from flask_cors import CORS
from model import db, User, ParkingLot, Reservation, ParkingSpot, Reservation
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import timedelta
from api.extensions import cache


import redis
import traceback
from mail  import init_mail, mail
from api.extensions import init_celery
from celery.result import AsyncResult
# from tasks.monthly_report import csv_report, monthly_report, delivery_report



def create_app():
    app = Flask(__name__)

    # --- Database & JWT Config ---
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///../instance/database.sqlite3'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    app.config['JWT_SECRET_KEY'] = os.getenv('JWT_SECRET_KEY', 'dev-jwt-secret')
    app.config['JWT_TOKEN_LOCATION'] = ['headers']
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=1)
    app.config['PROPAGATE_EXCEPTIONS'] = True
    app.config['DEBUG'] = True

    # --- Cache Config ---
    # Defaults to an in-process cache so the app runs without Redis.
    # Set CACHE_TYPE=RedisCache (and run Redis) to enable shared caching.
    redis_url = os.getenv('CACHE_REDIS_URL', 'redis://localhost:6379/0')
    app.config['CACHE_TYPE'] = os.getenv('CACHE_TYPE', 'SimpleCache')
    app.config['CACHE_REDIS_URL'] = redis_url
    app.config['CACHE_DEFAULT_TIMEOUT'] = 300  # 5 minutes

    # --- Celery Config (only needed for async emails and reports) ---
    app.config['CELERY_BROKER_URL'] = os.getenv('CELERY_BROKER_URL', redis_url)
    app.config['CELERY_RESULT_BACKEND'] = os.getenv('CELERY_RESULT_BACKEND', redis_url)

    # --- Initialize Extensions ---
    db.init_app(app)
    cache.init_app(app)
    init_celery(app)
    jwt = JWTManager(app)
    init_mail(app)

    # --- CORS Config ---
    CORS(app, resources={r"/api/*": {
        "origins": "http://localhost:5173",
        "methods": ["GET", "POST", "PUT", "DELETE", "PATCH", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"],
        "supports_credentials": False
    }})

    # --- Register Routes ---
    from api.routes import register_routes
    register_routes(app)

    @app.route("/test_send_email", methods=["GET"])
    def test_send_email():
        send_async_email.delay(
            subject="Reminder to park!",
            recipients=["sakshi@example.com"],
            body_text="Don't forget to park your vehicle today.",
            body_html="<p>Don't forget to <strong>park</strong> your vehicle today.</p>"
        )
        return jsonify({"message": "Email task triggered!"})


    @app.route('/api/export') # this manually triggers the job
    def export_csv():
        result = csv_report.delay() # async object
        return jsonify({
            "id": result.id,
            "result": result.result,

        })

    @app.route('/api/csv_result/<id>') # just create to test the status of result
    def csv_result(id):
        res = AsyncResult(id)
        return send_from_directory('static', res.result)

    @app.route('/api/mail')
    def send_reports():
        res = monthly_report.delay()
        return {
            "result": res.result
        }
















    @app.route('/health')
    def health():
        return jsonify({"status": "ok"}), 200

    @app.before_request
    def log_request_info():
        print("\nIncoming Request:", request.method, request.path)

    @app.errorhandler(422)
    def handle_422(err):
        return jsonify({"error": "422 Unprocessable", "message": str(err)}), 422

    @app.errorhandler(500)
    def handle_500(err):
        traceback.print_exc()
        return jsonify({"error": "Internal Server Error", "message": str(err)}), 500

    @jwt.unauthorized_loader
    def unauthorized_response(callback):
        return jsonify({"error": "Missing or invalid JWT"}), 401

    @jwt.invalid_token_loader
    def invalid_token_loader(error):
        print("INVALID TOKEN:", error)  # Debug print
        return jsonify({"error": "Invalid token"}), 422


    # API: Update Profile
    @app.route('/api/update_profile', methods=['PUT', 'OPTIONS'])
    @jwt_required()
    def update_profile():
        if request.method == 'OPTIONS':
            return '', 200  # Preflight OK

        identity = get_jwt_identity()
        print("JWT Identity (update_profile):", identity)

        if identity is None:
            return jsonify({"error": "Invalid or expired token"}), 401

        user_id = identity['id']
        data = request.get_json()

        user = User.query.get(user_id)
        if not user:
            return jsonify({"message": "User not found"}), 404

        user.full_name = data.get('full_name', user.full_name)
        user.username = data.get('username', user.username)
        user.email = data.get('email', user.email)

        db.session.commit()
        return jsonify({"message": "Profile updated"}), 200

    # API: Get Search Filters
    @app.route("/api/search/filters", methods=["GET"])
    @jwt_required()
    def get_search_filters():
        identity = get_jwt_identity()
        print("JWT Identity (get_search_filters):", identity)

        if identity is None:
            return jsonify({"error": "Invalid or expired token"}), 401

        user_id = identity['id']
        user = User.query.get(user_id)
        role = user.role
        page = request.args.get("page")

        filters = []
        if role == "admin":
            if page == "parking_lot":
                filters = ["lot_name", "spot_id"]
            elif page == "reservations":
                filters = ["username", "vehicle_number"]
        else:  # user
            if page == "reserve":
                filters = ["location", "booking_date"]
            elif page == "my_reservations":
                filters = ["status", "booking_date", "location"]

        return jsonify({"filters": filters})

    # API: Search
    @app.route('/api/search', methods=['GET'])
    @jwt_required()
    def search():
        identity = get_jwt_identity()
        print("JWT Identity (search):", identity)

        if identity is None:
            return jsonify({"error": "Invalid or expired token"}), 401

        role = identity['role']
        user_id = identity['id']
        page = request.args.get('page')
        filters = request.args.to_dict(flat=True)

        results = []

        if role == 'admin' and page == 'parking_lot':
            query = ParkingLot.query
            if 'lot_name' in filters:
                query = query.filter(ParkingLot.prime_location_name.ilike(f"%{filters['lot_name']}%"))
            if 'address' in filters:
                query = query.filter(ParkingLot.address.ilike(f"%{filters['address']}%"))
            if 'pin_code' in filters:
                query = query.filter(ParkingLot.pin_code.ilike(f"%{filters['pin_code']}%"))
            results = [lot.to_dict() for lot in query.all()]

        elif role == 'admin' and page == 'admin':
            query = User.query
            if 'username' in filters:
                query = query.filter(User.username.ilike(f"%{filters['username']}%"))
            if 'email' in filters:
                query = query.filter(User.email.ilike(f"%{filters['email']}%"))
            if 'full_name' in filters:
                query = query.filter(User.full_name.ilike(f"%{filters['full_name']}%"))
            results = [user.to_dict() for user in query.all()]

        elif role == 'user' and page == 'my_reservations':
            query = Reservation.query.filter_by(user_id=user_id)
            if 'vehicle_number' in filters:
                query = query.filter(Reservation.vehicle_number.ilike(f"%{filters['vehicle_number']}%"))
            if 'status' in filters:
                query = query.filter(Reservation.status == filters['status'])
            results = [res.to_dict() for res in query.all()]

        return jsonify(results)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True, host="127.0.0.1", use_reloader=False, port=5000)
