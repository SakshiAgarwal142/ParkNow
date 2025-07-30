from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import Enum as SqlEnum
from flask import Flask, request
from datetime import datetime
from flask_login import UserMixin

db = SQLAlchemy()

# ----------------- 👤 User -----------------
class User(UserMixin, db.Model):
    __tablename__ = 'user'

    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    full_name = db.Column(db.String(120), nullable=False)
    role = db.Column(db.String(20), nullable=False, default='user')  # 'admin' or 'user'
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    reservations = db.relationship("Reservation", backref="user", cascade="all, delete-orphan", lazy=True)
    reviews = db.relationship("LotReview", backref="user", cascade="all, delete-orphan", lazy=True)

    
    def is_admin(self):
        return self.role == 'admin'
    
    def get_id(self):
        return str(self.id)


    def __repr__(self):
        return f'<User {self.username}>'
    def __str__(self):
        return self.full_name or self.username

# ----------------- 🅿️ Parking Lot -----------------
class ParkingLot(db.Model):
    __tablename__ = 'parking_lot'

    id = db.Column(db.Integer, primary_key=True)
    prime_location_name = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    address = db.Column(db.String(200), nullable=False)
    pin_code = db.Column(db.String(6), nullable=False)
    number_of_spots = db.Column(db.Integer, nullable=False)
    is_verified = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    spots = db.relationship("ParkingSpot", backref="parking_lot", cascade="all, delete-orphan", lazy=True)
    reviews = db.relationship("LotReview", backref="parking_lot", cascade="all, delete-orphan", lazy=True)

    def __repr__(self):
        return f'<ParkingLot {self.prime_location_name}>'
    
    def __str__(self):
        return self.prime_location_name

# ----------------- 🟦 Parking Spot -----------------
class ParkingSpot(db.Model):
    __tablename__ = 'parking_spot'

    id = db.Column(db.Integer, primary_key=True)
    lot_id = db.Column(db.Integer, db.ForeignKey('parking_lot.id'), nullable=False)
    spot_number = db.Column(db.String(20), nullable=False)
    status = db.Column(SqlEnum('A', 'O', name='spot_status', native_enum=False), default='A')  # A = Available, O = Occupied
    last_updated = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    reservations = db.relationship("Reservation", backref="parking_spot", cascade="all, delete-orphan", lazy=True)

    __table_args__ = (
        db.UniqueConstraint('lot_id', 'spot_number', name='uq_lot_spot'),
    )

    def __repr__(self):
        return f'<ParkingSpot Lot#{self.lot_id} Spot#{self.spot_number}>'
    def __str__(self):
        return f'{self.spot_number} (Lot ID: {self.lot_id})'

# ----------------- 📅 Reservation -----------------
class Reservation(db.Model):
    __tablename__ = 'reservation'

    id = db.Column(db.Integer, primary_key=True)
    spot_id = db.Column(db.Integer, db.ForeignKey('parking_spot.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    vehicle_number = db.Column(db.String(20), nullable=False)  # ✅ Added field
    parking_timestamp = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    leaving_timestamp = db.Column(db.DateTime, nullable=True)
    parking_cost = db.Column(db.Float, nullable=True)
    
    payment_status = db.Column(SqlEnum('pending', 'paid', 'failed', name='payment_status_Sqlenum'), default='pending')  # ✅ Added field
    status = db.Column(SqlEnum('active', 'completed', 'cancelled', name='reservation_status'), default='active')

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Reservation User#{self.user_id} Spot#{self.spot_id} Status:{self.status}>'
    
    def __str__(self):
        return f'Reservation#{self.id} for {self.vehicle_number}'


# ----------------- ⭐ Lot Review -----------------
class LotReview(db.Model):
    __tablename__ = 'lot_review'

    id = db.Column(db.Integer, primary_key=True)
    lot_id = db.Column(db.Integer, db.ForeignKey('parking_lot.id'), nullable=False)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)

    rating = db.Column(db.Integer, nullable=False)  # 1 to 5 stars
    review_tag = db.Column(db.String(50), nullable=True)  # ✅ Added field
    comment = db.Column(db.Text, nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f'<Review Lot#{self.lot_id} by User#{self.user_id} Rating:{self.rating} Tag:{self.review_tag}>'
    
    def __str__(self):
        return f'{self.rating}★ by {self.user.full_name if self.user else "User"}'
