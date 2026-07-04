from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import ForeignKey

from app.database.base import Base


class Resume(Base):

    __tablename__ = "resumes"

    id = Column(Integer, primary_key=True)

    user_id = Column(Integer, ForeignKey("users.id"))

    version = Column(String(100))

    file_path = Column(String(500))

    ats_score = Column(Integer)