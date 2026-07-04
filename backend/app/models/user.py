from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy.orm import relationship

from app.database.base import Base


class User(Base):

    __tablename__ = "users"

    id = Column(Integer, primary_key=True)

    full_name = Column(String(150))

    email = Column(String(150), unique=True)

    password = Column(String(200))

    preferred_role = Column(String(200))

    preferred_location = Column(String(200))

    experience = Column(String(100))

    applications = relationship(
        "Application",
        back_populates="user"
    )