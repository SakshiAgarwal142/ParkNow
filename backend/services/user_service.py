# src/services/user_service.py

from werkzeug.security import generate_password_hash, check_password_hash

def hash_password(password: str) -> str:
    """Return a hashed version of the password."""
    return generate_password_hash(password)

def verify_password(stored_hash: str, provided_password: str) -> bool:
    """Compare provided password with stored hash."""
    return check_password_hash(stored_hash, provided_password)
