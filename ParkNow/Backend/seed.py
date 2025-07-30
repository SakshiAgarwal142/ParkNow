from app import create_app, db
from model import User, ParkingLot, ParkingSpot, Reservation, LotReview
from services.user_service import hash_password
from datetime import datetime


app = create_app()

def generate_spot_numbers(rows=2, cols=5):
    return [f"{chr(65 + r)}{c + 1}" for r in range(rows) for c in range(cols)]

def create_admin():
    if User.query.filter_by(username='admin').first() is None:
        admin = User(
            username='admin',
            email='admin@parknow.com',
            full_name='Admin User',
            role='admin'
        )
        admin.password_hash = hash_password('adminpassword')
        db.session.add(admin)
        db.session.commit()
        print("[✔] Admin user created.")
    else:
        print("[ℹ] Admin user already exists.")


def create_test_users():
    if User.query.filter_by(role='user').count() == 0:
        users = [
            User(
                username='john',
                email='john@example.com',
                full_name='John Doe',
                role='user',
                password_hash=hash_password('test123')
            ),
            User(
                username='jane',
                email='jane@example.com',
                full_name='Jane Smith',
                role='user',
                password_hash=hash_password('test123')
            )
        ]
        db.session.add_all(users)
        db.session.commit()
        print("[✔] Test users created.")
    else:
        print("[ℹ] Test users already exist.")


def create_parking_lots():
    if ParkingLot.query.count() == 0:
        lots = [
            ParkingLot(
                prime_location_name='IITM Research Park',
                price=30.0,
                address='Kanagam Rd, Tharamani, Chennai',
                pin_code='600113',
                number_of_spots=5,
                is_verified=True
            ),
            ParkingLot(
                prime_location_name='Phoenix Mall',
                price=50.0,
                address='Velachery Main Rd, Chennai',
                pin_code='600042',
                number_of_spots=3,
                is_verified=False
            )
        ]
        db.session.add_all(lots)
        db.session.commit()
        print("[✔] Parking lots created.")
    else:
        print("[ℹ] Parking lots already exist.")

def create_parking_spots():
    if ParkingSpot.query.count() == 0:
        lots = ParkingLot.query.all()
        for lot in lots:
            # Use 2 rows, divide spots roughly across columns
            cols = max(1, lot.number_of_spots // 2)
            spot_numbers = generate_spot_numbers(rows=2, cols=cols)
            limited_spots = spot_numbers[:lot.number_of_spots]
            spots = [ParkingSpot(lot_id=lot.id, spot_number=num) for num in limited_spots]
            db.session.add_all(spots)
        db.session.commit()
        print("[✔] Parking spots added.")
    else:
        print("[ℹ] Parking spots already exist.")



def create_reservations():
    if Reservation.query.count() == 0:
        spot = ParkingSpot.query.filter_by(spot_number='A1').first()
        user = User.query.filter_by(username='john').first()
        if spot and user:
            reservation = Reservation(
                spot_id=spot.id,
                user_id=user.id,
                vehicle_number='TN01AB1234',
                status='active',
                payment_status='paid',
                parking_cost=90.0,
                parking_timestamp=datetime.utcnow()
            )
            db.session.add(reservation)
            db.session.commit()
            print("[✔] Reservation created.")
        else:
            print("[✖] Could not create reservation — missing user or spot.")
    else:
        print("[ℹ] Reservations already exist.")


def create_reviews():
    if LotReview.query.count() == 0:
        lot = ParkingLot.query.first()
        user = User.query.filter_by(username='jane').first()
        if lot and user:
            review = LotReview(
                lot_id=lot.id,
                user_id=user.id,
                rating=5,
                review_tag='safe',
                comment='Well lit and secure area!'
                
            )
            db.session.add(review)
            db.session.commit()
            print("[✔] Review added.")
        else:
            print("[✖] Could not create review — missing user or lot.")
    else:
        print("[ℹ] Reviews already exist.")


def seed_data():
    with app.app_context():
        db.create_all()
        print("\n🚀 Seeding database...")
        create_admin()
        create_test_users()
        create_parking_lots()
        create_parking_spots()
        create_reservations()
        create_reviews()
        print("✅ Done seeding.\n")


if __name__ == "__main__":
    seed_data()