from abc import ABC, abstractmethod
from typing import Optional
from user.user_dao import UserDAO

class IAuthRepository(ABC):

    @abstractmethod
    def register(self, user: UserDAO) -> UserDAO:
        pass

    @abstractmethod
    def find_by_email(self, email: str) -> Optional[UserDAO]:
        pass

    @abstractmethod
    def find_by_id(self, user_id: str) -> Optional[UserDAO]:
        pass
