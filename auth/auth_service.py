import datetime
import bcrypt
from flask_jwt_extended import create_access_token

from auth.auth_repository import AuthRepository
from auth.auth_dtos import LoginDTO, RegisterDTO
from auth.auth_mapper import AuthMapper
from auth.auth_errors import (
    InvalidCredentialsError,
    EmailAlreadyExistsError,
    UserNotFoundError,
)
from user.user_dtos import UserResponseDTO


class AuthService:
    def __init__(self):
        self.auth_repository = AuthRepository()

    def register(self, register_dto: RegisterDTO) -> UserResponseDTO:
        self._check_email_uniqueness(str(register_dto.email))
        
        # Le RegisterDTO doit avoir le mdp haché
        register_dto.password = self.hash_pswd(register_dto.password)
        
        user_dao = AuthMapper.to_dao(register_dto)
        
        created_user = self.auth_repository.register(user_dao)
        return AuthMapper.to_response_dto(created_user)

    def login(self, login_dto: LoginDTO) -> str:
        user = self._get_user_by_email(str(login_dto.email))
        self._verify_password(login_dto.password, user.hashed_password)
        
        # Utilisation de Flask-JWT-Extended
        return create_access_token(identity=user.user_id)

    def get_current_user(self, user_id: str) -> UserResponseDTO:
        user = self.auth_repository.find_by_id(user_id)
        if not user:
            raise UserNotFoundError()

        return AuthMapper.to_response_dto(user)

    def hash_pswd(self, pswd: str) -> str:
        return bcrypt.hashpw(
            pswd.encode("utf-8"),
            bcrypt.gensalt()
        ).decode("utf-8")

    # --- Private Helpers ---

    def _check_email_uniqueness(self, email: str):
        if self.auth_repository.find_by_email(email):
            raise EmailAlreadyExistsError()

    def _get_user_by_email(self, email: str):
        user = self.auth_repository.find_by_email(email)
        if not user:
            raise InvalidCredentialsError()
        return user

    def _verify_password(self, plain_password: str, hashed_password: str):
        if not bcrypt.checkpw(
            plain_password.encode("utf-8"),
            hashed_password.encode("utf-8"),
        ):
            raise InvalidCredentialsError()