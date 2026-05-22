from datetime import date, datetime
from typing import List, Optional
from pydantic import BaseModel


class InspectionCreate(BaseModel):
    """创建检查记录时的输入（不含文件）"""
    inspection_date: date
    team_id: int
    area_id: int
    shift: str
    operator: Optional[str] = None


class InspectionResponse(BaseModel):
    """单条记录的响应"""
    id: int
    inspection_date: date
    team_id: int
    area_id: int
    shift: str
    photo_path: str
    is_safe: bool
    created_at: datetime
    operator: Optional[str] = None

    class Config:
        orm_mode = True  # 允许直接从 ORM 对象转换


class PagedResponse(BaseModel):
    """分页查询响应"""
    total: int
    page: int
    size: int
    items: List[InspectionResponse]