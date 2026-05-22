import os
import uuid
from datetime import datetime
from typing import Optional
from sqlmodel import Session, select
from .models import InspectionRecord
from .schemas import InspectionCreate, InspectionResponse, PagedResponse


# ---------- 模拟深度学习模型 ----------
def predict_safety(photo_path: str) -> bool:
    """
    实际的模型调用，这里仅随机返回 True/False
    替换为：加载模型 → 预处理图片 → 推理 → 返回结果
    """
    import random
    return random.choice([True, False])


class InspectionService:
    def __init__(self, session: Session):
        self.session = session

    def create_inspection(
        self,
        data: InspectionCreate,
        photo_bytes: bytes,
        original_filename: str
    ) -> InspectionResponse:
        # 1. 保存图片
        upload_dir = "static/photos"
        os.makedirs(upload_dir, exist_ok=True)

        # 生成唯一文件名
        ext = original_filename.rsplit(".", 1)[-1] if "." in original_filename else "jpg"
        unique_name = f"{uuid.uuid4().hex}.{ext}"
        save_path = os.path.join(upload_dir, unique_name)

        with open(save_path, "wb") as f:
            f.write(photo_bytes)

        # 2. 调用模型推理
        is_safe = predict_safety(save_path)

        # 3. 写入数据库
        record = InspectionRecord(
            inspection_date=data.inspection_date,
            team_id=data.team_id,
            area_id=data.area_id,
            shift=data.shift,
            photo_path=save_path,
            is_safe=is_safe,
            operator=data.operator,
        )
        self.session.add(record)
        self.session.commit()
        self.session.refresh(record)

        return InspectionResponse.from_orm(record)

    def get_inspections(
        self,
        team_id: Optional[int] = None,
        area_id: Optional[int] = None,
        page: int = 1,
        size: int = 20,
    ) -> PagedResponse:
        # 构建查询条件
        query = select(InspectionRecord).where(InspectionRecord.is_deleted == False)
        if team_id is not None:
            query = query.where(InspectionRecord.team_id == team_id)
        if area_id is not None:
            query = query.where(InspectionRecord.area_id == area_id)

        # 计算总数（生产环境可优化为 count 语句）
        total = len(self.session.exec(query).all())

        # 分页 + 排序
        query = query.order_by(InspectionRecord.created_at.desc()) \
                     .offset((page - 1) * size) \
                     .limit(size)
        records = self.session.exec(query).all()

        items = [InspectionResponse.from_orm(r) for r in records]
        return PagedResponse(total=total, page=page, size=size, items=items)