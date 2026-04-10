from typing import List, Optional
from .user_repository import UserRepository
from .user_dao import UserDAO
from .user_dtos import UserCreateDTO, UserResponseDTO

class UserService:
    def __init__(self):
        self.user_repository = UserRepository()

    def register_user(self, user_dto: UserCreateDTO) -> UserResponseDTO:
        new_user = UserDAO(
            email=str(user_dto.email),
            hashed_password=user_dto.password  # À HASHER !
        )
        created_user = self.user_repository.create(new_user)
        return UserResponseDTO.model_validate(created_user)

    def get_user_by_email(self, email: str) -> Optional[UserResponseDTO]:
        user = self.user_repository.find_by_email(email)
        if user:
            return UserResponseDTO.model_validate(user)
        return None

    def list_users(self) -> List[UserResponseDTO]:
        users = self.user_repository.find_all()
        return [UserResponseDTO.model_validate(u) for u in users]
