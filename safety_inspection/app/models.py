from datetime import date, datetime
from typing import Optional
from sqlmodel import SQLModel, Field, Relationship


class Team(SQLModel, table=True):
    """施工队"""
    __tablename__ = "teams"
    id: int = Field(default=None, primary_key=True)
    name: str = Field(max_length=100, unique=True)

    # 可选：反向关系，用于方便查询，非必须
    inspections: list["InspectionRecord"] = Relationship(back_populates="team")


class Area(SQLModel, table=True):
    """采区"""
    __tablename__ = "areas"
    id: int = Field(default=None, primary_key=True)
    name: str = Field(max_length=100, unique=True)

    inspections: list["InspectionRecord"] = Relationship(back_populates="area")


class InspectionRecord(SQLModel, table=True):
    """安全检查记录"""
    __tablename__ = "inspection_records"

    id: int = Field(default=None, primary_key=True)
    inspection_date: date                          # 检查日期
    team_id: int = Field(foreign_key="teams.id")   # 施工队编号
    area_id: int = Field(foreign_key="areas.id")   # 采区编号
    shift: str                                     # 班组
    photo_path: str                                # 图片存储路径
    is_safe: bool                                  # 模型判断结果

    # 管理字段
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    is_deleted: bool = Field(default=False)        # 软删除标记
    operator: Optional[str] = None                 # 操作员

    # 关系
    team: Optional[Team] = Relationship(back_populates="inspections")
    area: Optional[Area] = Relationship(back_populates="inspections")