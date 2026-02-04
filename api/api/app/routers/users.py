# from fastapi import APIRouter, Depends
# from sqlalchemy.orm import Session

# from app.models.VectorDb import VectorDb
# from app.schemas.face_user import FaceUserRes
# from app.services.face_engine import analyze_face
# from app.database import get_db
# from app.models.user import User
# from app.schemas.user import UserCreate, UserResponse

# router = APIRouter(prefix="/users", tags=["Users"])

# # @router.post("/", response_model=UserResponse)
# # def create_user(user: UserCreate, db: Session = Depends(get_db)):
# #     db_user = User(**user.dict())
# #     db.add(db_user)
# #     db.commit()
# #     db.refresh(db_user)
# #     return db_user

# @router.get("/", response_model=list[UserResponse])
# def get_users(db: Session = Depends(get_db)):
#     return db.query(User).all()

# @router.post("/analyze", response_model=UserResponse)
# def create_vector_image(faceUser: FaceUserRes, db: Session = Depends(get_db)):
#     vector_img = analyze_face(faceUser.base64)
#     vectordb = VectorDb()
#     vectordb.name = faceUser.name
#     vectordb.embedding = vector_img.tolist()   

#     db.add(vectordb)
#     db.commit()
#     db.refresh(vectordb)
#     return vectordb
    