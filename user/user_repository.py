from typing import Optional, List
from core.database import db_manager
from .i_user_repository import IUserRepository
from .user_dao import UserDAO

class UserRepository(IUserRepository):
    def __init__(self):
        # On utilise directement db_manager.session (scoped_session)
        self.db = db_manager.session

    def create(self, user: UserDAO) -> UserDAO:
        self.db.add(user)
        self.db.commit()
        self.db.refresh(user)
        return user

    def find_by_email(self, email: str) -> Optional[UserDAO]:
        return self.db.query(UserDAO).filter(UserDAO.email == email).first()

    def find_all(self) -> List[UserDAO]:
        return self.db.query(UserDAO).all()

    def find_by_id(self, user_id: str) -> Optional[UserDAO]:
        return self.db.query(UserDAO).filter(UserDAO.user_id == user_id).first()
