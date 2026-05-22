from fastapi import FastAPI
from app.database import engine
from app.models import SQLModel
from app.routers import inspections

app = FastAPI(
    title="安全检查系统",
    description="上传照片，调用深度学习模型判断安全性，并提供查询接口",
    version="1.0.0",
)


@app.on_event("startup")
def on_startup():
    # 自动创建所有表（生产环境应使用 Alembic 迁移）
    SQLModel.metadata.create_all(engine)


# 注册路由
app.include_router(inspections.router)


@app.get("/", tags=["root"])
def read_root():
    return {"message": "Safety Inspection API is running"}