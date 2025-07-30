# 🚗 parking.py - API Endpoints for Parking Lots & Spots
from unittest import result
from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import request
from model import db, ParkingLot, ParkingSpot, Reservation
import re
from math import ceil
from api.extensions import cache

# ✅ Utility: Validate PIN Code
def is_valid_pin(pin_code):
    return bool(re.fullmatch(r"\d{6}", str(pin_code)))

# ✅ Utility: Generate Spot Numbers
def generate_spot_numbers(total, per_row=5):
    rows = ceil(total / per_row)
    return [f"{chr(65 + row)}{col + 1}" for row in range(rows) for col in range(per_row)][:total]
 # Auto-create parking spots
def create_spots_for_lot(lot_id, total_spots):
    spot_numbers = generate_spot_numbers(total_spots)
    for number in spot_numbers:
        spot = ParkingSpot(
            lot_id=lot_id,
            spot_number=number,
            status='A'
        )
        db.session.add(spot)
    db.session.commit()
# 📦 Class: Parking Lot Resource
class ParkingLotResource(Resource):

  # 📥 GET: Fetch all parking lots
    @jwt_required()
    def get(self):
        lots = ParkingLot.query.all()
        return [self.serialize_lot(lot) for lot in lots], 200
    # @jwt_required()
    # def get(self):
    #     cached_data = cache.get("all_parking_lots")
    #     if cached_data:
    #         print("🟢 Parking lots from cache")
    #         return cached_data, 200
    #     lots = ParkingLot.query.all()
    #     result = [self.serialize_lot(lots) for lot in lots], 200
    #     cache.set("all_parking_lots", result, timeout=300)
    #     print("🟡 Cached parking lots")
    #     return result, 200

    # ➕ POST: Create a new parking lot
    @jwt_required()
    def post(self):
        data = request.get_json()

        # Validate required fields
        required_fields = ['prime_location_name', 'price', 'address', 'pin_code', 'number_of_spots']
        for field in required_fields:
            if field not in data:
                return {"msg": f"Missing field: {field}"}, 400

        # Create new parking lot
        new_lot = ParkingLot(
            prime_location_name=data['prime_location_name'],
            price=data['price'],
            address=data['address'],
            pin_code=data['pin_code'],
            number_of_spots=data['number_of_spots'],
            is_verified=data.get('is_verified', False)
        )
        db.session.add(new_lot)
        db.session.commit()
        from tasks import notify_new_parking_lot
        notify_new_parking_lot.delay(new_lot.id)
        # 🅿️ Auto-create parking spots for this lot
        create_spots_for_lot(new_lot.id, new_lot.number_of_spots)
        cache.delete("all_parking_lots")
        return {"message": "Parking lot created successfully", "id": new_lot.id}, 200



    # ✏️ PUT: Update parking lot details
    @jwt_required()
    def put(self):
        data = request.get_json()
        lot_id = data.get('id')
        lot = ParkingLot.query.get(lot_id)

        if not lot:
            return {'message': 'Parking lot not found'}, 404

        old_spot_count = ParkingSpot.query.filter_by(lot_id=lot.id).count()
        new_spot_count = data.get('number_of_spots', old_spot_count)
   
        # ✅ Update lot fields
        lot.prime_location_name = data.get('prime_location_name', lot.prime_location_name)
        lot.price = data.get('price', lot.price)
        lot.address = data.get('address', lot.address)
        lot.pin_code = data.get('pin_code', lot.pin_code)
        lot.number_of_spots = new_spot_count
        lot.is_verified = bool(data.get('is_verified', lot.is_verified))
        db.session.commit()

        # 🔥 Adjust Spots
        if new_spot_count > old_spot_count:
            # Add new spots
            spot_numbers = generate_spot_numbers(new_spot_count, per_row=5)[old_spot_count:]
            for number in spot_numbers:
                new_spot = ParkingSpot(
                    lot_id=lot.id,
                    spot_number=number,
                    status='A'
                )
                db.session.add(new_spot)
            db.session.commit()

        elif new_spot_count < old_spot_count:
            # Delete extra spots (if available)
            spots_to_delete = ParkingSpot.query.filter_by(
                lot_id=lot.id
            ).order_by(ParkingSpot.id.desc()).limit(old_spot_count - new_spot_count).all()

            occupied_spots = [s for s in spots_to_delete if s.status == 'O']
            if occupied_spots:
                return {'error': 'Cannot reduce spots, some are occupied.'}, 400

            for spot in spots_to_delete:
                db.session.delete(spot)
            db.session.commit()

        cache.delete("all_parking_lots")
        cache.delete(f"parking_spots_lot_{lot.id}")

        return {'message': 'Parking lot updated successfully'}, 200



    # 🗑️ DELETE: Delete a parking lot
    @jwt_required()
    def delete(self):
        data = request.get_json()
        lot_id = data.get('id')
        lot = ParkingLot.query.get(lot_id)

        if not lot:
            return {'message': 'Parking lot not found'}, 404

        db.session.delete(lot)
        db.session.commit()

        cache.delete("all_parking_lots")
        cache.delete(f"parking_spots_lot_{lot.id}")
        return {"message": "Parking lot deleted successfully"}, 200

    # 🔄 Utility: Serialize parking lot
    def serialize_lot(self, lot):
        return {
            "id": lot.id,
            "prime_location_name": lot.prime_location_name,
            "price": lot.price,
            "address": lot.address,
            "pin_code": lot.pin_code,
            "number_of_spots": lot.number_of_spots,
            
            "is_verified": lot.is_verified,
            "created_at": lot.created_at.isoformat()
        }
# 🅿️ Class: Parking Spot Resource
class ParkingSpotResource(Resource):

    @jwt_required()
    def get(self, spot_id):  # ✅ Accept the spot_id
        spot = ParkingSpot.query.get(spot_id)
        if not spot:
            return {"error": "Spot not found"}, 404
        return self.serialize_spot(spot), 200

    @jwt_required()
    def delete(self, spot_id):  # ✅ Accept the spot_id from URL
        spot = ParkingSpot.query.get(spot_id)

        if not spot:
            return {"error": "Spot not found"}, 404

        # if spot.status == 'O':
        #     return {"error": "Spot has active reservation, cannot delete"}, 400
        linked_reservations = Reservation.query.filter_by(spot_id=spot.id).all()
        if linked_reservations:
            return {"error": "Spot is linked to a reservation, cannot delete"}, 400
        lot_id = spot.lot_id
        db.session.delete(spot)
        db.session.commit()

        cache.delete(f"parking_spots_lot_{lot_id}")
        print(f"🧹 Cache cleared: parking_spots_lot_{lot_id}")
        return {"message": f"Spot {spot.spot_number} deleted successfully"}, 200



    # 🔄 Utility: Serialize parking spot
    def serialize_spot(self, spot):
        data = {
            "id": spot.id,
            "spot_number": spot.spot_number,
            "status": spot.status,
        }
        if spot.status == 'O':
            reservation = Reservation.query.filter_by(spot_id=spot.id, status='active').first()
            if reservation:
                data["reservation"] = {
                    "user_id": reservation.user_id,
                    "vehicle_number": reservation.vehicle_number,
                    "parking_timestamp": reservation.parking_timestamp.isoformat(),
                    "parking_cost": reservation.parking_cost,
                    "status": reservation.status,
                }
        return data
    
    
class ParkingSpotListResource(Resource):
    @jwt_required()
    def get(self, lot_id):
        spots = ParkingSpot.query.filter_by(lot_id=lot_id).all()
        return [self.serialize_spot(spot) for spot in spots], 200
    # @jwt_required()
    # def get(self, lot_id):
    #     cache_key = f"parking_spots_lot_{lot_id}"
    #     cached_data = cache.get(cache_key)
    #     if cached_data:
    #         print("🟢 Spots from cache")
    #         return cached_data, 200

    #     spots = ParkingSpot.query.filter_by(lot_id=lot_id).all()
    #     result = [self.serialize_spot(spot) for spot in spots]
    #     cache.set(cache_key, result, timeout=300)
    #     print("🟡 Cached spots")
    #     return result, 200

    def serialize_spot(self, spot): 
        return {
            "id": spot.id,
            "spot_number": spot.spot_number,
            "status": spot.status,
            "lot_id": spot.lot_id
        }
