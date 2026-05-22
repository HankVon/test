from sqlmodel import Session, create_engine

# 数据库连接，生产环境建议从环境变量读取
DATABASE_URL = "sqlite:///./safety.db"
engine = create_engine(DATABASE_URL, echo=False)


def get_session():
    """FastAPI 依赖注入：每请求一个数据库会话"""
    with Session(engine) as session:
        yield session