from datetime import datetime
import decimal
from fastapi import File, Form, UploadFile
from pydantic import BaseModel
from sqlalchemy import Numeric

# class JDRes:
#     id: int
#     title: str
#     path: str
#     created_at: datetime
#     updated_at: datetime
#     class Config:
#         from_attributes = True
class JDReq:
    title: str
    salary: decimal.Decimal
    file: UploadFile
    def __init__(
        self,
        title: str = Form(...),  
        salary: decimal.Decimal = Form(...), 
        file: UploadFile = File(...)
    ):
        self.title = title
        self.salary = salary
        self.file = file
# class CVRes:
#     id: int
#     id_jd: str
#     embedding_cv: list[float]
#     created_at: datetime
#     path:str
#     status: bool
class CVReq:
    id_jd:int
    file: UploadFile
    def __init__(
        self,
        id_jd: int = Form(...),
        file: UploadFile = File(...)
    ):
        self.id_jd = id_jd
        self.file = file
class CVFilter(BaseModel):
    limit:int
    start:int
