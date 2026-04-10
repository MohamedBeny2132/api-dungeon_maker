from auth.auth_dtos import RegisterDTO
from user.user_dao import UserDAO
from user.user_dtos import UserResponseDTO


class AuthMapper:

    @staticmethod
    def to_dao(register_dto: RegisterDTO) -> UserDAO:
        return UserDAO(
            email=str(register_dto.email),
            hashed_password=register_dto.password
        )

    @staticmethod
    def to_response_dto(user_dao: UserDAO) -> UserResponseDTO:
        return UserResponseDTO.model_validate(user_dao)