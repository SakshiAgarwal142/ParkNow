import csv
from io import StringIO
from flask_restful import Resource
from flask_jwt_extended import jwt_required, get_jwt_identity
from flask import make_response, jsonify
from functools import wraps
from model import db, ParkingLot, ParkingSpot, Reservation, User

class ExportResource(Resource):
    @jwt_required()
    def get(self, user_id):
        current_user = get_jwt_identity()
        if int(user_id) != current_user:
            return {"message": "Unauthorized"}, 403

        reservations = (
            db.session.query(Reservation, ParkingLot)
            .join(ParkingSpot, Reservation.spot_id == ParkingSpot.id)
            .join(ParkingLot, ParkingSpot.lot_id == ParkingLot.id)
            .filter(Reservation.user_id == user_id)
            .all()
        )

        output = StringIO()
        writer = csv.writer(output)

        # Write header
        writer.writerow([
            "Reservation ID", "Spot No.", "Lot Name", "Vehicle No.",
            "Status", "Cost", "Payment", "Parking Time", "Leaving Time"
        ])

        for reservation, lot in reservations:
            writer.writerow([
                reservation.id,
                reservation.spot_id,
                lot.name,
                reservation.vehicle_number,
                reservation.status,
                reservation.parking_cost,
                reservation.payment_status,
                reservation.parking_timestamp,
                reservation.leaving_timestamp
            ])

        output.seek(0)
        response = make_response(output.getvalue())
        response.headers["Content-Disposition"] = f"attachment; filename=reservation_export_user_{user_id}.csv"
        response.headers["Content-Type"] = "text/csv"
        print("Calling notify_csv_export")
         # ✅ Notify after export
        from tasks import notify_csv_export
        notify_csv_export.delay(current_user)

        return response

class ExportAllReservations(Resource):
    @jwt_required()
    def get(self):
        current_user_id = get_jwt_identity()
        user = User.query.get(current_user_id)

        if not user or user.role != 'admin':
            return {"message": "Unauthorized"}, 403

        reservations = (
            db.session.query(Reservation, User, ParkingLot, ParkingSpot)
            .join(User, Reservation.user_id == User.id)
            .join(ParkingSpot, Reservation.spot_id == ParkingSpot.id)
            .join(ParkingLot, ParkingSpot.lot_id == ParkingLot.id)
            .all()
        )

        output = StringIO(newline='')
        writer = csv.writer(output)

        # CSV Headers
        writer.writerow([
            "Reservation ID", "Username", "Vehicle No.", "Lot Name", "Spot No.",
            "Start Time", "End Time", "Status", "Duration (min)",
            "Payment Status", "Cost Breakdown"
        ])

        for r, u, lot, spot in reservations:
            writer.writerow([
                r.id,
                u.username or "N/A",
                r.vehicle_number or "N/A",
                lot.name or "N/A",
                spot.spot_number if spot else "N/A",
                r.parking_timestamp.strftime('%Y-%m-%d %H:%M:%S') if r.parking_timestamp else "N/A",
                r.leaving_timestamp.strftime('%Y-%m-%d %H:%M:%S') if r.leaving_timestamp else "N/A",
                r.status,
                r.duration_minutes if hasattr(r, 'duration_minutes') else "N/A",
                r.payment_status,
                r.cost_breakdown or "N/A"
            ])

        output.seek(0)
        response = make_response('\ufeff' + output.getvalue())  # Add BOM for Excel
        response.headers["Content-Disposition"] = "attachment; filename=all_reservations_export.csv"
        response.headers["Content-Type"] = "text/csv"
        from tasks import export_parking_history_csv
        export_parking_history_csv.delay(current_user_id)

        return response
# class ExportResource(Resource):
#     @jwt_required()
#     def get(self, user_id):
#         identity = get_jwt_identity()

#         # Admins can export for anyone
#         if isinstance(identity, dict) and (identity.get("role") == "admin" or identity.get("id") == user_id):
#             allowed = True
#         # Users can export only their own data
#         elif isinstance(identity, dict) and identity.get("id") == user_id:
#             allowed = True
#         else:
#             allowed = False

#         if not allowed:
#             return {"message": "Access denied"}, 403

#         try:
#             from tasks import export_parking_history_csv
#             csv_data = export_parking_history_csv(user_id)

#             filename = f"reservation_export_user_{user_id}.csv"
#             response = make_response(csv_data)
#             response.headers['Content-Disposition'] = f'attachment; filename={filename}'
#             response.headers['Content-Type'] = 'text/csv'
#             return response
#         except Exception as e:
#             return jsonify({"error": str(e)}), 500


