from flask import Blueprint, g, jsonify, request
from sqlalchemy.exc import IntegrityError
from .models import User, Task
from .extensions import db
from werkzeug.security import check_password_hash, generate_password_hash
from .auth_utils import issue_token, require_auth

bp = Blueprint("main", __name__)

@bp.get("/")
def home():
    
    return jsonify({"message": "hello"})

@bp.get("/health")
@require_auth
def health():

    return jsonify({"status": "200 OK"})

@bp.post("/register")
def register():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    errors = {}

    if not email:
        errors["email"] = ["Email is required"]
    
    if not password or len(password) <8:
        errors["password"] = ["Password is required, must be at least 8 characters"]
    
    if errors:
        return jsonify({
            "error": {
                "code": "VALIDATION_ERROR",
                "message": "Invalid registration data",
                "details": errors
            }
        }), 400

    hashed_password = generate_password_hash(password)

    user = User(
            username_email=email, 
            password_hash=hashed_password,
    )
    
    
    db.session.add(user)
            
    try:    
        db.session.commit()
                
    except IntegrityError:
        db.session.rollback()
        return jsonify({
            "code": "EMAIL_TAKEN",
            "message": "A user with that email already exists"
            }), 409
    
    
    else:
        return jsonify({
            "id": user.id, 
            "email": user.username_email,
            "created_at": user.created_at.isoformat()
            }), 201
        

@bp.post("/login")
def login():
    data = request.get_json(silent=True) or {} 
    username_email = (data.get("username_email") or "").strip()
    password = data.get("password") or ""
    if not username_email or not password:
        return jsonify({"error": "username_email and password are required"}), 400

    user = User.query.filter_by(username_email=username_email).first()

    if user is None or not check_password_hash(user.password_hash, password): 
        return jsonify({"error": "invalid username or password"}), 401
    return jsonify(
        {
        "token": issue_token(user),
        "token_type": "Bearer",
        }
    )

@bp.get("/me")
@require_auth
def get_me():

    user = User.query.get(g.current_user_id)

    if user is None: 
        return jsonify({"error": "Not Found"}), 404
    
    return jsonify({
                   "id": user.id,
                   "username_email": user.username_email,
                   "full_name": user.full_name, 
                   "timezone": user.timezone,
                   "bio": user.bio})

@bp.patch("/me")
@require_auth
def update_me():
    
    user = User.query.get(g.current_user_id)
    
    if user is None: 
        return jsonify({"error": "Not Found"}), 404

    data = request.get_json(silent=True)
    
    if not data:
        return jsonify({"error": "a JSON body is required"}), 400
    changed = False

    if "full_name" in data:
        user.full_name = data["full_name"]
        changed = True

    if "timezone" in data:
        user.timezone = data["timezone"]
        changed = True

    if "bio"in data:
        user.bio = data["bio"]
        changed = True

    if not changed:
        return jsonify({"error": "nothing to update"}), 400

    try:
        db.session.commit()
    except IntegrityError:
        return jsonify({"error": "a user with that data already exists"}), 409

    return jsonify({
                       "id": user.id,
                       "username_email": user.username_email,
                       "full_name": user.full_name, 
                       "timezone": user.timezone,
                       "bio": user.bio})
    

