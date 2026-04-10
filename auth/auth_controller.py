from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from http import HTTPStatus as HTTP

from auth.auth_dtos import LoginDTO, RegisterDTO
from auth.auth_service import AuthService

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')
auth_service = AuthService()

@auth_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    register_dto = RegisterDTO.model_validate(data)
    user = auth_service.register(register_dto)
    return jsonify(user.model_dump()), HTTP.CREATED


@auth_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    login_dto = LoginDTO(**data)
    token = auth_service.login(login_dto)
    return jsonify({"access_token": token}), HTTP.OK


@auth_bp.route('/me', methods=['GET'])
@jwt_required()
def me():
    user_id = get_jwt_identity()
    current_user = auth_service.get_current_user(user_id)
    return jsonify(current_user.model_dump()), HTTP.OK