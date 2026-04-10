from flask import Blueprint, jsonify
from http import HTTPStatus as HTTP
from .user_service import UserService

user_bp = Blueprint('user', __name__, url_prefix='/user')
user_service = UserService()

@user_bp.route('/<uuid:user_id>', methods=['GET'])
def get_user(user_id):
    return jsonify({"user_id": str(user_id)}), HTTP.OK

@user_bp.route('/', methods=['GET'])
def list_users():
    users = user_service.list_users()
    return jsonify([u.model_dump() for u in users]), HTTP.OK
