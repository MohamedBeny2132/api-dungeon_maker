from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, scoped_session
from core.config import settings

Base = declarative_base()

class Database:
    def __init__(self):
        self.database_url = settings.DATABASE_URL
        self.engine = create_engine(
            self.database_url, 
            connect_args={"check_same_thread": False} if "sqlite" in self.database_url else {}
        )
        self._session_factory = sessionmaker(autocommit=False, autoflush=False, bind=self.engine)
        self.session = scoped_session(self._session_factory)

    def create_all(self):
        Base.metadata.create_all(bind=self.engine)

db_manager = Database()
