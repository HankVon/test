from datetime import date
from fastapi import APIRouter, Depends, Form, UploadFile, File, Query
from sqlmodel import Session

from app.database import get_session
from app.services import InspectionService
from app.schemas import InspectionResponse, PagedResponse, InspectionCreate

router = APIRouter(prefix="/inspections", tags=["inspections"])


@router.post("/", response_model=InspectionResponse, summary="上传照片并创建检查记录")
async def create_inspection(
    inspection_date: str = Form(..., regex=r"^\d{4}-\d{2}-\d{2}$", example="2026-05-22"),
    team_id: int = Form(..., description="施工队编号"),
    area_id: int = Form(..., description="采区编号"),
    shift: str = Form(..., description="班组"),
    photo: UploadFile = File(..., description="图片文件"),
    operator: str = Form(None, description="操作员"),
    session: Session = Depends(get_session),
):
    # 构造输入数据
    data = InspectionCreate(
        inspection_date=date.fromisoformat(inspection_date),
        team_id=team_id,
        area_id=area_id,
        shift=shift,
        operator=operator,
    )
    # 读取文件字节流
    photo_bytes = await photo.read()
    svc = InspectionService(session)
    return svc.create_inspection(data, photo_bytes, photo.filename)


@router.get("/", response_model=PagedResponse, summary="分页查询检查记录")
def list_inspections(
    team_id: int = Query(None, description="按施工队编号筛选"),
    area_id: int = Query(None, description="按采区编号筛选"),
    page: int = Query(1, ge=1, description="页码"),
    size: int = Query(20, ge=1, le=100, description="每页数量"),
    session: Session = Depends(get_session),
):
    svc = InspectionService(session)
    return svc.get_inspections(
        team_id=team_id,
        area_id=area_id,
        page=page,
        size=size,
    )