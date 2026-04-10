from abc import ABC, abstractmethod
from typing import Optional, List
from .user_dao import UserDAO

class IUserRepository(ABC):

    @abstractmethod
    def create(self, user: UserDAO) -> UserDAO:
        pass

    @abstractmethod
    def find_by_email(self, email: str) -> Optional[UserDAO]:
        pass

    @abstractmethod
    def find_all(self) -> List[UserDAO]:
        pass

    @abstractmethod
    def find_by_id(self, user_id) -> Optional[UserDAO]:
        pass