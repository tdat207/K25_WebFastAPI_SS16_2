from fastapi import FastAPI
from database import engine, Base

from models import employee_models, project_model, employee_project_model

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hệ thống Quản lý Dự án chia 5 file chuẩn chỉ đã hoạt động!"}