from sqlalchemy import Column, Integer, String
from app.database import Base
from pgvector.sqlalchemy import Vector

class VectorDb(Base):
    __tablename__ = "vectordb"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    embedding = Column(Vector(512), nullable=False)