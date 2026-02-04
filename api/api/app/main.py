# main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
# from app.routers import users
from app.routers import analyze_cv
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # hoặc ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# app.include_router(users.router)
app.include_router(analyze_cv.router)