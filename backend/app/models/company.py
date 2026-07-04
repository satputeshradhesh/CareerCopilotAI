from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from sqlalchemy.orm import relationship

from app.database.base import Base


class Company(Base):

    __tablename__ = "companies"

    id = Column(Integer, primary_key=True)

    name = Column(String(200))

    website = Column(String(300))

    industry = Column(String(200))

    jobs = relationship(
        "Job",
        back_populates="company_obj"
    )