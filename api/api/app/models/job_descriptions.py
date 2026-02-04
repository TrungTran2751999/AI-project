
import datetime
from sqlalchemy import TIMESTAMP, Column, BigInteger, Numeric, String
from app.database import Base

class JobDescription(Base):
    __tablename__ = "job_descriptions"

    id = Column(BigInteger, primary_key=True, index=True)
    title = Column(String, nullable=False)
    path = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False)
    updated_at = Column(TIMESTAMP(timezone=True), nullable=False)
    salary = Column(Numeric(18, 2), nullable=True)