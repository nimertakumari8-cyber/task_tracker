from flask import Blueprint, request, jsonify
from models import Task
from extensions import db

task_bp = Blueprint("tasks", __name__)

# CREATE TASK
@task_bp.route("/", methods=["POST"])
def create_task():
    data = request.json

    task = Task(
        title=data["title"],
        description=data.get("description"),
        due_date=data.get("due_date"),
        status=data.get("status", "pending"),
        user_id=data["user_id"]
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({"message": "Task created"})


# GET ALL TASKS
@task_bp.route("/", methods=["GET"])
def get_tasks():

    status = request.args.get("status")
    user_id = request.args.get("user_id")

    query = Task.query

    # filter by user
    if user_id:
        query = query.filter_by(user_id=user_id)

    # filter by status
    if status:
        query = query.filter_by(status=status)

    tasks = query.all()

    return jsonify([
        {
            "id": t.id,
            "title": t.title,
            "description": t.description,
            "status": t.status,
            "due_date": t.due_date.isoformat() if t.due_date else None
        }
        for t in tasks
    ])
    


# UPDATE TASK
@task_bp.route("/<int:id>", methods=["PUT"])
def update_task(id):
    data = request.json
    task = Task.query.get(id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.status = data.get("status", task.status)

    db.session.commit()

    return jsonify({"message": "Task updated"})


@task_bp.route("/<int:id>/toggle", methods=["PUT"])
def toggle_task(id):
    task = Task.query.get(id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    if task.status == "pending":
        task.status = "completed"
    else:
        task.status = "pending"

    db.session.commit()

    return jsonify({"message": "Task toggled"})


# DELETE TASK
@task_bp.route("/<int:id>", methods=["DELETE"])
def delete_task(id):
    task = Task.query.get(id)

    if not task:
        return jsonify({"error": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({"message": "Task deleted"})