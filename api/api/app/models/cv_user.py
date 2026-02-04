import datetime
from pgvector.sqlalchemy import Vector
from sqlalchemy import ARRAY, TIMESTAMP, Boolean, Column, BigInteger, Numeric, String
from app.database import Base

class CvUser(Base):
    __tablename__ = "cv_user"

    id = Column(BigInteger, primary_key=True, index=True)
    id_jd = Column(BigInteger, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), nullable=False)
    embedding_cv = Column(Vector(1536), nullable=False)
    path = Column(String, nullable=False)
    status = Column(Boolean, nullable=True)

    tech_stack_match = Column(ARRAY(String), nullable=True)
    missing_tech_stack = Column(ARRAY(String), nullable=True)
    concrete_step = Column(ARRAY(String), nullable=True)
    interview_questions = Column(ARRAY(String), nullable=True)
