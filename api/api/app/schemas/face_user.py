from pydantic import BaseModel

class FaceUserReq(BaseModel):
    id: int
    name: str
    embedding: str
    class Config:
        from_attributes = True
class FaceUserRes(BaseModel):
    base64: str
    name:str


