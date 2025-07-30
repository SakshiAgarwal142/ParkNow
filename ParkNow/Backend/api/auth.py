from flask_restful import Resource, reqparse
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from flask import make_response, request, jsonify

from model import User, db
from services.user_service import hash_password, verify_password
from datetime import timedelta
# from tasks import send_async_email
from utils.email_templates.confirmation import signup_confirmation
from api.extensions import cache


# 📌 Signup Endpoint
class SignupResource(Resource):
    
    def options(self):
        return {}, 200  # respond OK to preflight

    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('username', type=str, required=True, help='Username is required')
        parser.add_argument('email', type=str, required=True, help='Email is required')
        parser.add_argument('password', type=str, required=True, help='Password is required')
        parser.add_argument('full_name', type=str, required=True, help='Full name is required')
        parser.add_argument('role',type=str,default='user')
        args= parser.parse_args()
  

        if User.query.filter_by(username=args['username']).first():
            return {"message": "Username already exists"}, 400
        if User.query.filter_by(email=args['email']).first():
            return {"message": "Email already exists"}, 400


        
        new_user = User(
            username=args['username'],
            password_hash=hash_password(args['password']),
            full_name=args['full_name'],
            email=args['email'],
            role=args['role']
        )
        db.session.add(new_user)
        db.session.commit()
        from tasks import notify_new_user
        notify_new_user.delay(new_user.id)
        # ✅ Invalidate any relevant caches (future-proofing)
        cache.delete("all_users")  # Cached user list (if exists)
        cache.delete("admin_stats")  # Cached stats that depend on user count
        cache.delete("admin_all_reservations")  # Just in case user has active bookings

        subject, body, html = signup_confirmation(new_user)
        try:
            send_async_email.delay(subject, [new_user.email], body, html) # type: ignore
        except Exception as e:
            print("🚨 Email send failed:", e)


        return {"message": "User created successfully"}, 200

# 🔐 Login Endpoint
class LoginResource(Resource):
    def options(self):
        return {}, 200  # respond OK to preflight

    def post(self):
        parser = reqparse.RequestParser()
        parser.add_argument('username', type=str, required=True, help='Username is required')
        parser.add_argument('password', type=str, required=True, help='Password is required')  # fix: required=True
        args = parser.parse_args()

        user = User.query.filter_by(username=args['username']).first()

        if not user:
            return {'message': 'User not found'}, 404
        
        if not verify_password(user.password_hash, args['password']):
            return {'message': 'Incorrect password'}, 401
        additional_claims = {
            "username": user.username,
            "role": user.role
        }
        access_token = create_access_token(identity=str(user.id), additional_claims=additional_claims)

        # identity = {
        #     "id": user.id,
        #     "username": user.username,
        #     "role": user.role
        # }

        # access_token = create_access_token(identity=identity)
        user_info = {
            "id": user.id,
            "username": user.username,
            "role": user.role,
            "email": user.email,
            "full_name": user.full_name
        }
        return {'access_token': access_token, 'user': user_info}, 200
class LogoutResource(Resource):
    def options(self):
        return {}, 200  # For CORS preflight

    @jwt_required()
    def post(self):
        try:
            _ = request.get_json(force=False, silent=True)  # Ignore JSON parsing errors
        except Exception as e:
            print("⚠️ JSON parse skipped:", str(e))

        identity = get_jwt_identity()
        print(f"🧹 Logging out user: {identity}")

        return {"message": "Logout successful"}, 200

# class LogoutResource(Resource):
#     def options(self):
#         return {}, 200  # For CORS preflight support

#     @jwt_required()
#     def post(self):
#         print("📥 Incoming Request: POST /api/logout")
#         # try:
#         #     request.get_json(force=False, silent=True)
#         # except Exception as e:
#         #     print("🛑 JSON parse ignored:", str(e))

#         identity = get_jwt_identity()
#         print(f"🧹 Logging out user: {identity}")

#         response = jsonify({"message": "Logged out successfully"})
#         unset_jwt_cookies(response)  # Clears access/refresh tokens from cookies (if using cookies)
#         return response, 200

# class LogoutResource(Resource):
#     def options(self):
#         return {}, 200

#     @jwt_required()
#     def post(self):
#         print("📥 Incoming Request: POST /api/logout")  # ← Add this
#         identity = get_jwt_identity()
#         print(f"🧹 Logging out user: {identity}")

#         response = jsonify({"message": "Logged out successfully"})
#         unset_jwt_cookies(response)
#         return response, 200

# class LogoutResource(Resource):
#     def options(self):
#         return {}, 200  # ✅ CORS preflight support

#     @jwt_required()
#     def post(self):
#         try:
#             _ = request.get_json(silent=True)  # 👈 prevent 422 error if body is empty

#             jti = get_jwt()["jti"]  # type: ignore # ✅ unique token ID
#             redis_client.setex(f"blacklist:{jti}", 3600, "true")  # type: ignore # 🗑️ blacklist for 1 hour (adjust if needed)

#             print(f"🧹 Logged out and blacklisted token {jti}")

#             response = jsonify({"message": "Logout successful"})
#             unset_jwt_cookies(response)  # ✅ removes access/refresh cookies if used
#             return response, 200
#         except Exception as e:
#             print("🔥 Logout error:", str(e))
#             return {"message": "Logout failed", "error": str(e)}, 400
# class Logout(Resource):
#     def options(self):
#         return {}, 200
#     @jwt_required()
#     def post(self):
#         identity = get_jwt_identity()
#         print("Logging out:", identity)
#         response_body = {"message": "Logged out successfully"}
#         response = make_response(response_body, 200)
#         unset_jwt_cookies(response)
#         return response

# class Logout(Resource):
#     @jwt_required()
#     def post(self):
#         identity=get_jwt_identity()
#         print("Logging out:", identity)
#         response = jsonify({"message": "Logged out successfully"})
#         unset_jwt_cookies(response)
#         return response,200

# class Logout(Resource):
#     def options(self):
#         return {}, 200  # CORS preflight support if needed

#     @jwt_required()
#     def post(self):
#         _ = request.get_json(silent=True)  # Prevent 422 errors

#         identity = get_jwt_identity()
#         print("Logging out:", identity)

#         response_body = {"message": "Logged out successfully"}
#         response = make_response(jsonify(response_body), 200)

#         unset_jwt_cookies(response)
#         return response
