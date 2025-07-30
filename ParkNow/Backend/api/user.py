from collections import defaultdict
from datetime import datetime
from unittest import result
from flask_restful import Resource, reqparse
from flask_jwt_extended import jwt_required, get_jwt_identity
from model import db, User, ParkingLot, ParkingSpot, Reservation
from flask import jsonify, request
from sqlalchemy import extract, func
# from app import cache
from collections import defaultdict
from api.extensions import cache

def serialize_user(user):
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "full_name": user.full_name,
        "role": user.role,
        "created_at": user.created_at.isoformat() if user.created_at else None,
    }

# GET /api/user_info?role=user&page=1&per_page=10
class UserInfo(Resource):
    def options(self):
        return {}, 200 
    @jwt_required()
    def get(self):
        try:
            role = request.args.get('role')
            page = int(request.args.get('page', 1))
            per_page = int(request.args.get('per_page', 10))

            query = User.query
            if role:
                query = query.filter_by(role=role)

            pagination = query.order_by(User.created_at.desc()).paginate(page=page, per_page=per_page, error_out=False)
            users = [serialize_user(user) for user in pagination.items]

            return {
                "users": users,
                "total": pagination.total,
                "page": pagination.page,
                "pages": pagination.pages,
                "per_page": pagination.per_page
            }

        except Exception as e:
            import traceback
            traceback.print_exc()
            return {"error": str(e)}, 422


class AdminStatsResource(Resource):
    @jwt_required()
    def get(self):

        cached_stats = cache.get("admin_stats")
        if cached_stats:
            print("✅ [CACHE HIT] Returning cached admin stats")
            return cached_stats, 200

        try:
            print("🔄 [CACHE MISS] Computing fresh admin stats...")
            reservations = Reservation.query.all()
            total = len(reservations)

            completed = [r for r in reservations if r.status == 'completed']
            active = [r for r in reservations if r.status == 'active']
            cancelled = [r for r in reservations if r.status == 'cancelled']
            failed = [r for r in reservations if r.payment_status == 'failed']

            total_revenue = sum(r.parking_cost or 0 for r in completed if r.payment_status == 'paid')

            completed_durations = [
                (r.leaving_timestamp - r.parking_timestamp).total_seconds() / 60
                for r in completed
                if r.leaving_timestamp and r.parking_timestamp
            ]
            avg_duration = round(sum(completed_durations) / len(completed_durations), 2) if completed_durations else 0

            # Pie chart: Occupied vs Available spots
            occupied = Reservation.query.filter(Reservation.status == 'active').count()
            total_spots = ParkingSpot.query.count()
            available = total_spots - occupied

            # Bar chart: Top locations by reservation count
            top_locations = (
                db.session.query(ParkingLot.prime_location_name, func.count(Reservation.id))
                .join(ParkingSpot, ParkingSpot.lot_id == ParkingLot.id)
                .join(Reservation, Reservation.spot_id == ParkingSpot.id)
                .group_by(ParkingLot.prime_location_name)
                .order_by(func.count(Reservation.id).desc())
                .limit(5)
                .all()
            )

            # Line chart: Monthly reservations
            current_year = datetime.now().year
            monthly_data = (
                db.session.query(
                    extract('month', Reservation.created_at).label('month'),
                    func.count(Reservation.id)
                )
                .filter(extract('year', Reservation.created_at) == current_year)
                .group_by('month')
                .order_by('month')
                .all()
            )
            month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                           "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
            monthly_reservations = [
                {"month": month_names[int(month) - 1], "count": count}
                for month, count in monthly_data
            ]

            # NEW: Reservation status breakdown
            status_breakdown = {
                "completed": len(completed),
                "active": len(active),
                "cancelled": len(cancelled)
            }

            # NEW: Payment status breakdown
            payment_breakdown = {
                "paid": sum(1 for r in reservations if r.payment_status == 'paid'),
                "unpaid": sum(1 for r in reservations if r.payment_status == 'unpaid'),
                "failed": len(failed)
            }

            # NEW: Revenue by location
            revenue_by_location = (
                db.session.query(ParkingLot.prime_location_name, func.sum(Reservation.parking_cost))
                .join(ParkingSpot, ParkingSpot.lot_id == ParkingLot.id)
                .join(Reservation, Reservation.spot_id == ParkingSpot.id)
                .filter(Reservation.payment_status == 'paid')
                .group_by(ParkingLot.prime_location_name)
                .order_by(func.sum(Reservation.parking_cost).desc())
                .limit(5)
                .all()
            )

            result = {
                "total_reservations": total,
                "completed_reservations": len(completed),
                "active_reservations": len(active),
                "cancelled_reservations": len(cancelled),
                "failed_payments": len(failed),
                "total_revenue": round(total_revenue, 2),
                "avg_duration_minutes": avg_duration,

                "spot_status": {"occupied": occupied, "available": available},
                "top_locations": [
                    {"location": loc, "count": count}
                    for loc, count in top_locations
                ],
                "monthly_reservations": monthly_reservations,

                "active_users": len(set(r.user_id for r in reservations if r.status == 'active')),

                # Newly added fields
                "status_breakdown": status_breakdown,
                "payment_breakdown": payment_breakdown,
                "revenue_by_location": [
                    {"location": loc, "revenue": round(revenue or 0, 2)}
                    for loc, revenue in revenue_by_location
                ]
            }
            cache.set("admin_stats", result)  # 🧠 Cache for 5 minutes
            print("📦 [CACHE STORE] Fresh admin stats cached successfully")
            return result, 200

        except Exception as e:
            print("❌ [ERROR] AdminStatsResource:", str(e))
            cache.delete("admin_stats")
            return {"message": "Server error while fetching stats."}, 500

# api/user.py
class UserStatsResource(Resource):
    @jwt_required()
    def get(self):
        identity = get_jwt_identity()

        # 🧠 Caching: Per-user stats key
        cache_key = f"user_stats:{identity}"
        cached_data = cache.get(cache_key)
        if cached_data:
            print(f"✅ [CACHE HIT] Returning cached stats for user {identity}")
            return cached_data, 200
        
        print(f"🔄 [CACHE MISS] Computing fresh stats for user {identity}...")
        user = User.query.get(identity)
        if not user:
            print(f"❌ [ERROR] User {identity} not found")
            return {"error": "User not found"}, 404

        reservations = Reservation.query.filter_by(user_id=user.id).all()

        total = len(reservations)
        active = len([r for r in reservations if r.status == 'active'])
        completed = len([r for r in reservations if r.status == 'completed'])
        cancelled = len([r for r in reservations if r.status == 'cancelled'])

        total_paid = sum(r.parking_cost for r in reservations if r.payment_status == 'paid')
        unpaid_count = len([r for r in reservations if r.payment_status != 'paid'])

        # 1. Parking Duration Chart Data
        durations = [
            {
                "date": r.parking_timestamp.strftime("%d %b"),
                "duration": round((r.leaving_timestamp - r.parking_timestamp).total_seconds() / 60)
            }
            for r in reservations
            if r.status == 'completed' and r.parking_timestamp and r.leaving_timestamp
        ]

        # 2. Monthly Payment Trend (Paid vs Unpaid)
        payment_trend = defaultdict(lambda: {"paid": 0, "unpaid": 0})
        for r in reservations:
            if r.created_at:
                month = r.created_at.strftime("%b")
                key = "paid" if r.payment_status == 'paid' else "unpaid"
                payment_trend[month][key] += 1

        payment_trend_data = [
            {"month": m, "paid": v["paid"], "unpaid": v["unpaid"]}
            for m, v in sorted(payment_trend.items())
        ]

        # 3. Top 3 Locations by Usage
        location_counter = defaultdict(int)
        for r in reservations:
            if r.parking_spot and r.parking_spot.parking_lot:
                location_counter[r.parking_spot.parking_lot.prime_location_name] += 1

        top_locations = sorted(location_counter.items(), key=lambda x: -x[1])[:3]
        top_locations_data = [
            {"location": loc, "count": count} for loc, count in top_locations
        ]

        # 4. Cost Distribution by Lot
        cost_by_lot = defaultdict(float)
        for r in reservations:
            if r.payment_status == 'paid' and r.parking_spot and r.parking_spot.parking_lot:
                cost_by_lot[r.parking_spot.parking_lot.prime_location_name] += r.parking_cost

        cost_distribution = [{"lot": k, "cost": round(v, 2)} for k, v in cost_by_lot.items()]

        # ✅ 5. Monthly Reservation Count (for line chart)
        monthly_counter = defaultdict(int)
        for r in reservations:
            if r.created_at:
                month = r.created_at.strftime("%b")
                monthly_counter[month] += 1

        monthly_trend_data = [
            {"month": m, "count": monthly_counter[m]}
            for m in sorted(monthly_counter)
        ]

        result = {
            "total_reservations": total,
            "active": active,
            "completed": completed,
            "cancelled": cancelled,
            "total_payment": round(total_paid, 2),
            "active_spots_used": active,

            # Chart Data
            "monthly_trend": monthly_trend_data,
            "duration_data": durations,
            "payment_trend": payment_trend_data,
            "top_locations": top_locations_data,
            "cost_distribution": cost_distribution,
            "status_distribution": {
                "active": active,
                "completed": completed,
                "cancelled": cancelled
            }
        }
        cache.set(cache_key, result)  # 🧠 Cache for 2 minutes
        print(f"📦 [CACHE STORE] Cached stats for user {identity} successfully")
        return result, 200


































__all__ = ["UserInfo", "AdminStatsResource"]
