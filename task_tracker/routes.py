from flask import Blueprint, jsonify

bp = Blueprint("main", __name__)

@bp.get("/")
def home():
    
    return jsonify({"message": "hello"})
