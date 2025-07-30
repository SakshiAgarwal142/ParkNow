from ast import Not
from math import ceil
from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import json, request
from datetime import datetime
from model import db, Reservation, ParkingLot,ParkingSpot, User
# from tasks import notify_reservation_confirmation
from utils.email_templates.confirmation import booking_confirmation
from utils.email_templates.cancellation import cancellation_email
import traceback
from api.extensions import cache

class AvailableLots(Resource):
    @jwt_required()
    def get(self):
        try:
            cached_data = cache.get("available_lots")
            if cached_data:
                print("🟢 Available lots from cache")
                return json.loads(cached_data), 200  # ✅ Deserialize safely
            
            lots = ParkingLot.query.all()
            if not lots:
                  return {"message": "No parking lots available"}, 404


            data = [
                {
                    "id": lot.id,
                    "prime_location_name": lot.prime_location_name,
                    "price": lot.price,
                    "address": lot.address,
                    "pin_code": lot.pin_code,
                    "number_of_spots": lot.number_of_spots,
                    "available_spots": sum(1 for spot in lot.spots if spot.status == 'A')
                } for lot in lots
            ]

            response_data = {"lots": data}

            # ✅ Manually serialize to string before storing
            cache.set("available_lots", json.dumps(response_data))
            return response_data, 200

        except Exception as e:
            print("❌ Error fetching lots:", e)
            return {"error": str(e)}, 500


class AutoReserveSpot(Resource):
    @jwt_required()
    def post(self):
        try:
            user_id = get_jwt_identity()
            data = request.get_json()

            lot_id = data.get("lot_id")
            vehicle_number = data.get("vehicle_number")
            parking_cost = data.get("parking_cost")

            if not lot_id or not vehicle_number or not parking_cost:
                return {"error": "Missing required field(s): lot_id, vehicle_number, parking_cost"}, 400

            # ✅ Fetch the first available spot in the given lot
            spot = ParkingSpot.query.filter_by(lot_id=lot_id, status='A').first()
            if not spot:
                return {"error": "No available spots in the selected lot"}, 404

            # ✅ Mark the spot as occupied
            spot.status = 'O'

            # ✅ Create reservation
            reservation = Reservation(
                user_id=user_id,
                spot_id=spot.id,
                vehicle_number=vehicle_number,
                parking_timestamp=datetime.utcnow(),
                parking_cost=parking_cost,
                status="active",
                payment_status="pending"
            )
            # ✅ Invalidate cache
            cache.delete("available_lots")  # 🆕
            db.session.add(reservation)
            db.session.commit()
            from tasks import notify_reservation_confirmation
            notify_reservation_confirmation.delay(reservation.id)

            return {
                "message": "Reservation successful",
                "reservation_id": reservation.id,
                "spot_id": spot.id
            }, 201

        except Exception as e:
            db.session.rollback()
            print("❌ Reservation error:", traceback.format_exc())
            return {"error": "Something went wrong. Please try again."}, 500
        
class UserReservationHistory(Resource):
    @jwt_required()
    def get(self, user_id):
        try:
            user = User.query.get(user_id)
            if not user:
                return {"message": "User not found"}, 404

            reservations = Reservation.query.filter_by(user_id=user.id).all()
            if not reservations:
                return {"message": "No reservations found"}, 404

            data = []
            for res in reservations:
                parking_spot = res.parking_spot
                parking_lot = parking_spot.parking_lot if parking_spot else None

                duration_minutes = None
                cost_per_minute = None
                cost_breakdown = "Pending"

                if res.parking_timestamp and res.leaving_timestamp:
                    duration_minutes = ceil((res.leaving_timestamp - res.parking_timestamp).total_seconds() / 60)
                    rate = parking_lot.price if parking_lot else 0
                    cost_per_minute = round(rate / 60, 2)
                    total_cost = round(cost_per_minute * duration_minutes, 2)
                    cost_breakdown = f"₹{cost_per_minute} × {duration_minutes} min = ₹{total_cost}"
                else:
                    total_cost = res.parking_cost

                data.append({
                    "reservation_id": res.id,
                    "vehicle_number": res.vehicle_number,
                    "lot_name": parking_lot.prime_location_name if parking_lot else None,
                    "spot_id": res.spot_id,
                    "parking_timestamp": res.parking_timestamp.strftime("%Y-%m-%d %H:%M:%S") if res.parking_timestamp else None,
                    "leaving_timestamp": res.leaving_timestamp.strftime("%Y-%m-%d %H:%M:%S") if res.leaving_timestamp else None,
                    "parking_cost": res.parking_cost if res.parking_cost else "Pending",
                    "payment_status": res.payment_status,
                    "status": res.status,
                    "duration_minutes": duration_minutes if duration_minutes else "Ongoing",
                    "cost_breakdown": cost_breakdown
                    
                })

            return {"reservations": data}, 200

        except Exception as e:
            print("Error fetching reservation history:", e)
            return {"error": str(e)}, 500




class ReservationBySpotResource(Resource):

    @jwt_required()
    def get(self, spot_id):
        res = Reservation.query.filter_by(spot_id=spot_id, status='active').first()
        if not res:
            return {"error": "No active reservation"}, 404

        return self.serialize_reservation(res), 200

    def serialize_reservation(self, res):
        return {
            "id": res.id,
            "spot_id": res.spot_id,
            "user_id": res.user_id,
            "vehicle_number": res.vehicle_number,
            "parking_timestamp": res.parking_timestamp.isoformat(),
            "parking_cost": res.parking_cost,
            "status": res.status,
            "payment_status": res.payment_status,
        }
    @jwt_required()
    def post(self, spot_id):
        data = request.get_json(force=True)

        # ✅ Validate required fields
        required = ['vehicle_number', 'parking_cost', 'user_id']
        for field in required:
            if field not in data:
                return {"error": f"Missing field: {field}"}, 400

        # ✅ Lookup the parking spot
        spot = ParkingSpot.query.get(spot_id)
        if not spot or spot.status == 'O':
            return {"error": "Spot not available"}, 400

        # ✅ Create reservation with provided user_id
        reservation = Reservation(
            spot_id=spot.id,
            user_id=data['user_id'],
            vehicle_number=data['vehicle_number'],
            status='active',
            payment_status='paid',
            parking_cost=data['parking_cost'],
            parking_timestamp=datetime.utcnow()
        )

        spot.status = 'O'  # Mark as occupied

        db.session.add_all([reservation, spot])
        db.session.commit()

        return {
            "reservation_id": reservation.id,
            "user_id": reservation.user_id,
            "spot_id": reservation.spot_id,
            "vehicle_number": reservation.vehicle_number,
            "parking_timestamp": reservation.parking_timestamp.isoformat(),
            "status": reservation.status,
            "payment_status": reservation.payment_status,
            "parking_cost": reservation.parking_cost
        }, 201


    # subject, body, html = booking_confirmation(user, spot, reservation)
    # send_async_email.delay(subject=subject, recipients=[user.email], body=body, html=html)
    # subject, body, html = cancellation_email(user, spot, reservation)
    # send_async_email.delay(subject=subject, recipients=[user.email], body=body, html=html)
    
class ReserveSpotResource(Resource):
    @jwt_required()
    def post(self):
        user_identity = get_jwt_identity()
        if user_identity.get("role") != "user":
            return {"error": "Only users can reserve spots"}, 403

        data = request.get_json(force=True)
        required = ['spot_id', 'vehicle_number', 'parking_cost']
        for field in required:
            if field not in data:
                return {"error": f"{field} is required"}, 400

        spot = ParkingSpot.query.get(data['spot_id'])
        if not spot:
            return {"error": "Spot not found"}, 404
        if spot.status == 'O':
            return {"error": "Spot already occupied"}, 400

        reservation = Reservation(
            spot_id=data['spot_id'],
            user_id=user_identity.get("id"),
            vehicle_number=data['vehicle_number'],
            parking_timestamp=datetime.utcnow(),
            parking_cost=data['parking_cost'],
            status='active',
            payment_status='paid'
        )
        spot.status = 'O'

        db.session.add(reservation)
        db.session.commit()
        return {"message": "Spot reserved successfully"}, 201



class ReleaseSpotResource(Resource):
    @jwt_required()
    def patch(self, spot_id):
        try:
            print(f"🔧 Releasing spot: {spot_id}")
            
            res = Reservation.query.filter_by(spot_id=spot_id, status='active').first()
            if not res:
                print("⚠️ No active reservation found")
                return {"error": "No active reservation found"}, 404

            spot = ParkingSpot.query.get(spot_id)
            if not spot:
                print("❌ Spot not found in DB")
                return {"error": "Spot not found"}, 404

            res.status = 'completed'
            res.leaving_timestamp = datetime.now()
            spot.status = 'A'

            # Calculate duration and cost
            duration_minutes = ceil((res.leaving_timestamp - res.parking_timestamp).total_seconds() / 60)
            if res.parking_timestamp:
                lot = ParkingLot.query.get(spot.lot_id) if spot.lot_id else None
                rate = lot.price if lot else 0  # ₹ per hour
                cost_per_minute = round(rate / 60, 2)
                total_cost = round(cost_per_minute * duration_minutes, 2)
                cost_breakdown = f"₹{cost_per_minute} × {duration_minutes} min = ₹{total_cost} (Paid: ₹{res.parking_cost})"

                res.parking_cost = total_cost
                res.payment_status = "paid"


            db.session.commit()
            # ✅ Invalidate cache
            cache.delete("available_lots")  # 🆕
            cache.delete("admin_all_reservations")  # 🆕
            print("✅ Spot released and reservation updated")

            return {
                "updated_reservation": {
                    "reservation_id": res.id,
                    "spot_id": spot.id,
                    "status": res.status,
                    "leaving_timestamp": str(res.leaving_timestamp),
                    "parking_cost": res.parking_cost,
                    "duration_minutes": duration_minutes,
                    "cost_breakdown": cost_breakdown
                }
            }, 200

        except Exception as e:
            print("❌ Exception occurred:", e)
            return {"error": "Internal server error"}, 500

# ✅ GET /api/admin/all_reservations
class AllReservationsAdmin(Resource):
    def options(self):
        return {}, 200

    @jwt_required()
    def get(self):
        identity = get_jwt_identity()  # returns user id as str
        user = User.query.get(int(identity))
        if not user or user.role != 'admin':
            return {"message": "Unauthorized"}, 403


        print("✅ Reached AllReservationsAdmin")

        # Step 1: Check cache
        cached_data = cache.get("admin_all_reservations")
        if cached_data:
            print("🟢 Returning data from cache")
            return cached_data, 200

        try:
            reservations = Reservation.query.order_by(Reservation.parking_timestamp.desc()).all()
            data = []

            for res in reservations:
                if not res.user or not res.parking_spot or not res.parking_spot.parking_lot:
                    continue

                user = res.user
                spot = res.parking_spot
                lot = spot.parking_lot

                start_time = res.parking_timestamp
                end_time = res.leaving_timestamp or datetime.now()

                # Handle cost and duration only if reservation is complete
                if not start_time:
                    duration_minutes = "Unknown"
                    cost_breakdown = "No timestamp"
                elif not res.leaving_timestamp:
                    duration_minutes = "Ongoing"
                    cost_breakdown = "Reservation not completed yet"
                else:
                    end_time = res.leaving_timestamp
                    duration_minutes = round((end_time - start_time).total_seconds() / 60)
                    rate_per_hour = lot.price or 30
                    rate_per_minute = round(rate_per_hour / 60, 2)
                    calculated_cost = round(duration_minutes * rate_per_minute)
                    cost_breakdown = f"{duration_minutes} min × ₹{rate_per_minute} = ₹{calculated_cost}"

                data.append({
                    "id": res.id,
                    "user_id": user.id,
                    "username": user.full_name,
                    "vehicle_number": res.vehicle_number or "N/A",
                    "lot_name": lot.prime_location_name,
                    "spot_number": spot.spot_number,
                    "parking_timestamp": start_time.isoformat() if start_time else None,
                    "leaving_timestamp": res.leaving_timestamp.isoformat() if res.leaving_timestamp else "Not left yet",
                    "parking_cost": res.parking_cost or 0,
                    "status": res.status or "unknown",
                    "payment_status": res.payment_status or "pending",
                    "cost_breakdown": cost_breakdown,
                    "duration_minutes": duration_minutes if res.leaving_timestamp else "Ongoing"
                })

            cache.set("admin_all_reservations", data)
            print("🟡 Cached fresh data")
            return data, 200

        except Exception as e:
            print("❌ Error in AllReservationsAdmin:", str(e))
            cache.delete("admin_all_reservations")
            cache.delete("available_lots")
            return {"error": "Failed to fetch reservations"}, 500
