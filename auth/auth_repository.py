from typing import Optional

from core.database import db_manager
from auth.i_auth_repository import IAuthRepository
from user.user_dao import UserDAO


class AuthRepository(IAuthRepository):
    def __init__(self):
        self.db = db_manager.session

    def register(self, user: UserDAO) -> UserDAO:
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def find_by_email(self, email: str) -> Optional[UserDAO]:
        return self.db.query(UserDAO).filter(UserDAO.email == email).first()

    def find_by_id(self, user_id: str) -> Optional[UserDAO]:
        return self.db.query(UserDAO).filter(UserDAO.user_id == user_id).first()

