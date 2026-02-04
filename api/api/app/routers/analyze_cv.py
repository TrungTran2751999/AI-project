from typing import List
from fastapi import Depends, APIRouter, File, UploadFile
from sqlalchemy.orm import Session
from app.schemas.analyze_cv_param import CVFilter, CVReq, JDReq
from app.models.job_descriptions import JobDescription
from app.database import get_db
from app.services.analyze_cv import comparing_cv, create_cv, create_jd, get_cv_by_id, get_jd_by_id, get_list_cv, get_list_jd, get_result_cv_analysis


router = APIRouter(prefix="/api/analyze-cv", tags=["AnalyzeCV"])

@router.post("/cv")
async def pdf_to_text_controller(cv: UploadFile = File(...), jd: UploadFile = File(...)):
    result = await get_result_cv_analysis(cv,jd)
    return result

@router.get("/list-jd")
def get_list_cv_controller(start:int = 0, limit:int = 0, db: Session = Depends(get_db)):
    cv_filter = CVFilter(start=start, limit=limit)
    result = get_list_jd(db, cv_filter)
    return result

@router.post("/create-jd")
async def create_jd_controller(
    param: JDReq = Depends(), 
    db: Session = Depends(get_db)):

    result = await create_jd(db, param)
    return result

@router.post("/create-cv")
async def create_cv_controller(
    param: CVReq = Depends(), 
    db: Session = Depends(get_db)):

    result = await create_cv(db, param)
    return result

@router.get("/list-cv")
def get_list_cv_controller(db: Session = Depends(get_db)):
    result = get_list_cv(db)
    return result

@router.get("/jd-by-id")
def get_jd_by_id_controller(id:int, db:Session = Depends(get_db)):
    return get_jd_by_id(db, id)

# @router.get("/jd-cv-by-id")
# def get_list_cv_by_id_controller(id:int, db:Session = Depends(get_db)):
#     return get_list_cv_by_id(db, id)

@router.get("/cv-by-id")
def get_cv_by_id_controller(id:int, db:Session = Depends(get_db)):
    return get_cv_by_id(db, id)

@router.post("/comparing-cv")
async def comparing_cv_controller(
    param: CVReq = Depends(), 
    db: Session = Depends(get_db)):

    result = await comparing_cv(db, param)
    return result