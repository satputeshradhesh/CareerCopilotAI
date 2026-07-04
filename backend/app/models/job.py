from datetime import datetime

from sqlalchemy import Column
from sqlalchemy import DateTime
from sqlalchemy import ForeignKey
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Text

from sqlalchemy.orm import relationship

from app.database.base import Base


class Job(Base):

    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True)

    company_id = Column(Integer, ForeignKey("companies.id"))

    role = Column(String(200))

    location = Column(String(200))

    salary = Column(String(100))

    experience = Column(String(100))

    source = Column(String(100))

    url = Column(Text)

    status = Column(String(50), default="New")

    created_at = Column(DateTime, default=datetime.utcnow)

    company_obj = relationship(
        "Company",
        back_populates="jobs"
    )

    applications = relationship(
        "Application",
        back_populates="job"
    )