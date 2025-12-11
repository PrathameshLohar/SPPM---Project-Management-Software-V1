# Comment routes placeholder
from flask import Blueprint, jsonify, request
from models import db, Comment

comment_routes = Blueprint("comment_routes", __name__)

@comment_routes.route("/", methods=["POST"])
def add_comment():
    data = request.json
    c = Comment(task_id=data["task_id"], message=data["message"])
    db.session.add(c)
    db.session.commit()
    return jsonify({"message": "Comment added"}), 201

@comment_routes.route("/<int:task_id>", methods=["GET"])
def get_comments(task_id):
    comments = Comment.query.filter_by(task_id=task_id).all()
    return jsonify([{
        "id": c.id,
        "message": c.message,
        "timestamp": c.timestamp
    } for c in comments])
