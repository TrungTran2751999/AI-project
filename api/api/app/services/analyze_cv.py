import base64
from datetime import datetime
from io import BytesIO
import io
import json
from fastapi import Depends, FastAPI, UploadFile, File
from langchain_openai import ChatOpenAI
from openai import OpenAI
import pdfplumber
import tempfile
from dotenv import load_dotenv
import os
from sqlalchemy.orm import Session
from app.models.cv_user import CvUser
from app.util.util import embedding_text, rag_ai, read_file, save_file, u_analyze_cv, u_pdf_to_text, u_pdf_to_text_path
from app.schemas.analyze_cv_param import CVFilter, CVReq,JDReq
from app.database import get_db
from app.models.job_descriptions import JobDescription
from sqlalchemy import text
load_dotenv()


def get_result_cv_analysis(cv: str, jd: str):
    request = '{"cv": "' + cv + '", "jd": "' + jd + '"}'
    analysis = rag_ai(
        "Bạn là 1 AI agent. Hãy phân tích CV và so sánh với JD"
        "và trả lời dưới dạng json (nội dung của mỗi object hiển thị dưới dạng):"
        "tech_stack_match: [danh sách các kỹ năng công nghệ phù hợp với JD (chỉ nêu tên công nghệ) với định dạng red-badge html],"
        "missing_tech_stack: [danh sách các kỹ năng công nghệ thiếu so với JD (chỉ nêu tên công nghệ) với định dạng red-badge html],"
        "concrete_step: [danh sách 3 hành động cụ thể để bù đắp các kỹ năng thiếu so với JD với định dạng markdown],"
        "interview_questions: [danh sách 3 câu hỏi phỏng vấn thỏa mãn 3 yếu tố sau"
        "- Câu hỏi đánh thẳng vào các kỹ năng còn thiếu"    
        "- Câu hỏi phỏng vấn kỹ thuật thực tế"
        "- Kiểm tra hiểu biết + kinh nghiệm triển khai, không chỉ lý thuyết] với dịnh dạng markdown.",
        request  
    )
    return json.loads(analysis)

async def pdf_to_text(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    text = ""
    with pdfplumber.open(tmp_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return {"text": text}

def get_list_jd(db: Session, cv_filter:CVFilter):
    if cv_filter.limit == 0 and cv_filter.start == 0:
        list_cv = db.query(JobDescription).all()
        return list_cv
    else:
        list_cv = db.query(JobDescription).offset(cv_filter.start).limit(cv_filter.limit).all()
        return list_cv

def get_list_cv(db: Session):
    #list_cv = db.query(CvUser).all()
    sql = text("""SELECT u.id,
                         u.id_jd, 
                         u.path, 
                         u.status,
                         j.title,
                         u.tech_stack_match,
                         u.missing_tech_stack
                         FROM cv_user u join job_descriptions j 
                         on u.id_jd = j.id""")
    result = db.execute(sql).mappings().all()
    return result

# def get_list_cv_by_id(db: Session, id:int):
#     sql = text("""SELECT u.id, 
#                          u.path, 
#                          u.status,
#                          j.title,
#                          j.tech_stack_match,
#                          j.missing_tech_stack
#                          FROM cv_user u join job_descriptions j 
#                          on u.id_jd = j.id 
#                          WHERE id_jd = :id_jd""")
#     result = db.execute(sql, {"id_jd": id}).mappings().all()
#     return result

def get_jd_by_id(db: Session, id:int):
    jd = db.query(JobDescription).filter(JobDescription.id == id).first()
    return {
        "jd":jd,
        "base_64_jd": base64.b64encode(read_file(jd.path)).decode("utf-8") 
    }

def get_cv_by_id(db: Session, id:int):
    sql = text("""SELECT u.id, 
                         u.path, 
                         u.status,
                         u.concrete_step,
                         u.interview_questions
                         FROM cv_user u
                         WHERE u.id = :id""")
    result = db.execute(sql, {"id": id}).mappings().first()
    return {
        "cv":result,
        "base_64_cv": base64.b64encode(read_file(result["path"])).decode("utf-8")
    }
   
def comparing_cv(db: Session, cvReq:CVReq, cv_text:str = ""):
    sql = text("""SELECT
                    embedding_cv <-> CAST(:cv_embedding AS vector) AS distance 
                  FROM cv_user 
                  WHERE id_jd = :id_jd
                  AND embedding_cv <-> CAST(:cv_embedding AS vector) < 0.5
                  ORDER BY distance ASC LIMIT 1""")
    #embedding_var = embedding_text(await u_pdf_to_text(cvReq.file))
    embedding_var = embedding_text(cv_text)
    result = db.execute(sql, {"cv_embedding": embedding_var, "id_jd": cvReq.id_jd}).mappings().all()

    return len(result) > 0

async def create_cv(db: Session, param: CVReq):
    cv_bytes = await param.file.read()
    cv_text = u_pdf_to_text_path(cv_bytes)
    check_cv = comparing_cv(db, param, cv_text)
    if check_cv:
        return "CV Đã Tồn Tại"
    
    jd = db.query(JobDescription).filter(JobDescription.id == param.id_jd).first()

    if not jd:
        return "JD Không Tồn Tại"  

    jd_text = u_pdf_to_text_path(read_file(jd.path))
    result_analyze = get_result_cv_analysis(cv_text, jd_text)
    #return result_analyze
    new_cv = CvUser(
        id_jd = param.id_jd,
        created_at = datetime.now(),
        embedding_cv = embedding_text(cv_text),
        path = save_file(cv_bytes, "cv", param.file.filename),
        status = None,
        tech_stack_match = result_analyze["tech_stack_match"],
        missing_tech_stack = result_analyze["missing_tech_stack"],
        concrete_step = result_analyze["missing_tech_stack"],
        interview_questions = result_analyze["interview_questions"]
    )
    #return new_cv
    db.add(new_cv)
    db.commit()
    db.refresh(new_cv)
    return {"code":200}
    #return new_cv

async def create_jd(db: Session, param: JDReq):
    new_cv = JobDescription(
        title=param.title,
        path = save_file(await param.file.read(), "jd", param.file.filename),
        created_at=datetime.now(),
        salary = param.salary
    )
    db.add(new_cv)
    db.commit()
    db.refresh(new_cv)
    return new_cv

