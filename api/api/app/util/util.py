from io import BytesIO
import io
import json
import os
import tempfile
from fastapi import File, UploadFile
from openai import OpenAI
import pdfplumber

api_key= ""
def save_file(file: bytes, folderName:str, fileName:str):
    with open(f"{folderName}/{fileName}", "wb") as f:
        f.write(file)
    return f"{folderName}/{fileName}"

def read_file(path: str):
    # with pdfplumber.open(path) as pdf:
    #     text = "".join(page.extract_text() or "" for page in pdf.pages)
    #     return text
    with open(path, "rb") as f:
        data = f.read()
    return data

def rag_ai(role: str,request: str):
    client = OpenAI(
        api_key= api_key
    )
    llm = client.chat.completions.create(
        model="gpt-5",
        messages=[
            {"role": "system", "content": role},
            {"role": "user", "content": request}
        ]
    )
    return llm.choices[0].message.content.replace("\n", "")

async def u_pdf_to_text(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False) as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    text = ""
    with pdfplumber.open(tmp_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text.replace("\n", " ")

def u_pdf_to_text_path(file: bytes):
    text = ""
    with pdfplumber.open(io.BytesIO(file)) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    return text.replace("\n", " ")

def u_analyze_cv(cv_text: str):
    draft_cv = rag_ai(
        "Bạn là 1 AI agent. Hãy tóm gọn CV ngắn gọn trong 100 từ, nêu bật các kỹ năng chính, kinh nghiệm làm việc và thành tựu nổi bật.",
        cv_text
    )
    draft = draft_cv.replace("\n", "")
    result = embedding_text(draft)
    return result

def embedding_text(text: str):
    client = OpenAI(
        api_key= api_key
    )
    embedding = client.embeddings.create(
        model="text-embedding-3-small",
        input=text
    )
    return embedding.data[0].embedding