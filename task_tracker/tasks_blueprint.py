from flask import Blueprint, g, jsonify, request
from .models import Task
from .extensions import db
from .auth_utils import require_auth

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.get("")
@require_auth
def get_tasks():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 5, type=int)
    if page is None or page < 1:
        return jsonify({"error": "invalid page parameter"}), 400
    if per_page is None or per_page < 1 or per_page > 50:
        return jsonify({"error": "Invalid"}), 400 

    query = Task.query.filter_by(user_id=g.current_user_id).order_by(Task.id)  
    page_obj = query.paginate(page=page, per_page=per_page, error_out=False)

    result = []
    for task in page_obj.items:
        result.append({
            "id": task.id,
            "title": task.title,
            "status": task.status,
            "user_id": task.user_id,
        }) 
        
    return jsonify({
        "items": result,
        "page": page_obj.page,
        "per_page": page_obj.per_page,
        "total": page_obj.total,
        "pages": page_obj.pages,
    }), 200

@tasks_bp.post("")
@require_auth
def post_tasks():
    data = request.get_json() or {}
    errors = {}
    
    if not data.get("title"):
        errors["title"] = "title is required"
        
    if not data.get("status"):
        errors["status"] = "status is required" 

    if errors:
        return jsonify({
            "error": "VALIDATION_ERROR",
            "fields": errors,
        }), 400
    print(errors)

    title = data["title"]
    status = data["status"]

    task = Task(title=title, status=status, user_id=g.current_user_id)

    db.session.add(task)
    
    try:
        db.session.commit()
    except IntegrityError:
        return jsonify({"error": "a user with that data already exists"}), 409
    
    return jsonify({
        "id": task.id,
        "title": task.title,
        "status": task.status,
        "user_id": task.user_id,
        }), 201

@tasks_bp.get("/<int:task_id>")
@require_auth
def get_task(task_id):
    task = Task.query.get(task_id)
        
    if task is None:
        return jsonify({"error": "NOT_FOUND",
                        "resource": "task",
        }), 404
    
    if task.user_id != g.current_user_id:
        return jsonify({
            "error": "FORBIDDEN",
            "reason": "you do not have access to this task",
        }), 403

    return jsonify({
                "id": task.id,
                "title": task.title,
                "status": task.status,
                "user_id": task.user_id,
                }), 200

    
    
@tasks_bp.patch("/<int:task_id>")
@require_auth
def patch_task(task_id):
    task = Task.query.get(task_id)
    if task is None:
        return jsonify({"error": "task not found"}), 404
    if task.user_id != g.current_user_id:
            return jsonify({"error": "not your task"}), 403
        
    data = request.get_json() or {}
    errors = {}
        
    if not data.get("title"):
        errors["title"] = "title is required"
            
    if not data.get("status"):
        errors["status"] = "status is required" 
    
    if errors:
        return jsonify({
            "error": "VALIDATION_ERROR",
            "fields": errors,
        }), 400
    print(errors)
            
    if not data.get("title"):
        return jsonify({"error": "title is required"}), 400
    if not data.get("status"):
        return jsonify({"error": "status is required"}), 400
        
    task.title = data["title"]
    task.status = data["status"]

    try:
        db.session.commit()
    except IntegrityError:
        return jsonify({"error": "a user with that data already exists"}), 409
    
    return jsonify({
        "id": task.id,
        "title": task.title,
        "status": task.status,
        "user_id": task.user_id,
        }), 200

@tasks_bp.delete("/<int:task_id>")
@require_auth
def delete_task(task_id):
    task = Task.query.get(task_id)
    
    if task is None:
        return jsonify({"error": "task not found"}), 404
    if task.user_id != g.current_user_id:
        return jsonify({"error": "not your task"}), 403
    
    db.session.delete(task)
    db.session.commit()
        
    return jsonify({"success": "task deleted"}), 200




