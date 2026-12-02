import os
import jwt
from datetime import datetime, timedelta, timezone
from functools import wraps
from flask import request, jsonify
from dotenv import load_dotenv

load_dotenv()

def make_token(user):
    payload = {
        "user_id": user["id"],
        "username": user["username"],
        "role": user["role"],
        "exp": datetime.now(timezone.utc) + timedelta(hours=8),
    }
    return jwt.encode(payload, os.getenv("JWT_SECRET_KEY", "dev-only-secret"), algorithm="HS256")

def login_required(roles=None):
    def decorator(function):
        @wraps(function)
        def wrapper(*args, **kwargs):
            header = request.headers.get("Authorization", "")
            if not header.startswith("Bearer "):
                return jsonify({"message": "Silakan login terlebih dahulu."}), 401
            token = header.split(" ", 1)[1]
            try:
                user = jwt.decode(token, os.getenv("JWT_SECRET_KEY", "dev-only-secret"), algorithms=["HS256"])
            except jwt.ExpiredSignatureError:
                return jsonify({"message": "Sesi login berakhir."}), 401
            except jwt.InvalidTokenError:
                return jsonify({"message": "Token tidak valid."}), 401
            if roles and user.get("role") not in roles:
                return jsonify({"message": "Kamu tidak memiliki hak akses."}), 403
            request.current_user = user
            return function(*args, **kwargs)
        return wrapper
    return decorator
