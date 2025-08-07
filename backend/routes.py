# routes.py

from flask import Blueprint, request, jsonify
from models import Task, Comment
from db import db

routes = Blueprint('routes', __name__)

# Create comment
@routes.route("/tasks/<int:task_id>/comments", methods=["POST"])
def add_comment(task_id):
    data = request.get_json()
    content = data.get("content")

    if not content:
        return jsonify({"error": "Content is required"}), 400

    task = Task.query.get(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404

    comment = Comment(content=content, task_id=task_id)
    db.session.add(comment)
    db.session.commit()

    return jsonify({"message": "Comment added", "comment": {"id": comment.id, "content": comment.content}}), 201

# Get all comments for a task
@routes.route("/tasks/<int:task_id>/comments", methods=["GET"])
def get_comments(task_id):
    task = Task.query.get(task_id)
    if not task:
        return jsonify({"error": "Task not found"}), 404

    comments = [{"id": c.id, "content": c.content} for c in task.comments]
    return jsonify(comments)

# Update comment
@routes.route("/comments/<int:comment_id>", methods=["PUT"])
def update_comment(comment_id):
    data = request.get_json()
    content = data.get("content")

    comment = Comment.query.get(comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    comment.content = content
    db.session.commit()

    return jsonify({"message": "Comment updated", "comment": {"id": comment.id, "content": comment.content}})

# Delete comment
@routes.route("/comments/<int:comment_id>", methods=["DELETE"])
def delete_comment(comment_id):
    comment = Comment.query.get(comment_id)
    if not comment:
        return jsonify({"error": "Comment not found"}), 404

    db.session.delete(comment)
    db.session.commit()

    return jsonify({"message": "Comment deleted"})
