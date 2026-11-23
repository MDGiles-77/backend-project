from datetime import datetime, timedelta, timezone
from flask import Flask, g, jsonify, request, current_app
from functools import wraps
import jwt

def issue_token(user):
    now = datetime.now(timezone.utc)
    ttl = current_app.config["TOKEN_TTL_MINUTES"]
    secret = current_app.config["JWT_SECRET"]
    alg = current_app.config["JWT_ALGORITHM"]

    claims = {
        "sub": str(user.id),
        "role": (user.role),
        "iat": now,
        "exp": now + timedelta(minutes=ttl),
    }
    return jwt.encode(claims, secret, algorithm=alg)

def require_auth(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        header = request.headers.get("Authorization", "")
        if not header.startswith("Bearer "):
            return jsonify({"error": "authorization header must be 'Bearer <token>'"}), 401
        
        token = header[len("Bearer "):]

        try:
            jwt_secret = current_app.config["JWT_SECRET"]
            jwt_algorithm = current_app.config["JWT_ALGORITHM"]
            claims = jwt.decode(token, jwt_secret, algorithms=[jwt_algorithm])
        except jwt.ExpiredSignatureError:
            return jsonify({"error": "token expired"}), 401
        except jwt.InvalidTokenError:
            return jsonify({"error": "invalid token"}), 401

        g.current_user_id = int(claims["sub"])
        g.current_user_role = claims["role"]
            

      
        return f(*args, **kwargs)
                    
    return wrapper
   
    