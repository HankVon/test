# 安全检查系统 (Safety Inspection System)

一个基于 FastAPI 的智能安全检查系统，支持上传现场照片并通过深度学习模型自动判断安全状况，同时提供完整的数据管理和查询功能。

## 功能特性

- **智能安全检测**: 上传现场照片，系统自动调用深度学习模型判断是否安全
- **数据管理**: 完整的检查记录管理，支持施工队、采区、班组等维度
- **RESTful API**: 提供标准化的 API 接口，便于集成
- **分页查询**: 支持按施工队、采区筛选，分页查询检查记录
- **文件存储**: 自动保存上传的图片文件，生成唯一文件名
- **数据库**: 使用 SQLite（开发环境）或 PostgreSQL（生产环境）

## 技术栈

- **后端框架**: FastAPI
- **数据库 ORM**: SQLModel (基于 SQLAlchemy + Pydantic)
- **数据库**: SQLite (默认) / PostgreSQL
- **文件上传**: FastAPI Multipart
- **API 文档**: 自动生成 OpenAPI 文档 (Swagger UI)

## 项目结构

```
safety_inspection/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI 应用入口
│   ├── database.py          # 数据库配置
│   ├── models.py            # 数据模型 (Team, Area, InspectionRecord)
│   ├── schemas.py           # Pydantic 模式
│   ├── services.py          # 业务逻辑层
│   └── routers/
│       ├── __init__.py
│       └── inspections.py   # 检查记录相关路由
├── requirements.txt         # Python 依赖
└── README.md               # 本文档
```

## 快速开始

### 1. 安装依赖

```bash
cd safety_inspection
pip install -r requirements.txt
```

### 2. 运行应用

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

应用将在 `http://localhost:8000` 启动。

### 3. 访问 API 文档

- **Swagger UI**: `http://localhost:8000/docs`
- **ReDoc**: `http://localhost:8000/redoc`

## API 接口

### 1. 上传照片并创建检查记录

**POST** `/inspections/`

**表单参数**:
- `inspection_date`: 检查日期 (格式: YYYY-MM-DD)
- `team_id`: 施工队编号
- `area_id`: 采区编号  
- `shift`: 班组
- `photo`: 图片文件
- `operator`: 操作员 (可选)

**示例**:
```bash
curl -X POST "http://localhost:8000/inspections/" \
  -F "inspection_date=2026-05-22" \
  -F "team_id=1" \
  -F "area_id=1" \
  -F "shift=早班" \
  -F "photo=@/path/to/photo.jpg" \
  -F "operator=张三"
```

**响应**:
```json
{
  "id": 1,
  "inspection_date": "2026-05-22",
  "team_id": 1,
  "area_id": 1,
  "shift": "早班",
  "photo_path": "static/photos/abc123.jpg",
  "is_safe": true,
  "created_at": "2026-05-22T10:30:00",
  "operator": "张三"
}
```

### 2. 分页查询检查记录

**GET** `/inspections/`

**查询参数**:
- `team_id`: 按施工队编号筛选 (可选)
- `area_id`: 按采区编号筛选 (可选)
- `page`: 页码 (默认: 1)
- `size`: 每页数量 (默认: 20, 最大: 100)

**示例**:
```bash
curl "http://localhost:8000/inspections/?team_id=1&page=1&size=10"
```

**响应**:
```json
{
  "total": 100,
  "page": 1,
  "size": 10,
  "items": [
    {
      "id": 1,
      "inspection_date": "2026-05-22",
      "team_id": 1,
      "area_id": 1,
      "shift": "早班",
      "photo_path": "static/photos/abc123.jpg",
      "is_safe": true,
      "created_at": "2026-05-22T10:30:00",
      "operator": "张三"
    }
  ]
}
```

## 数据模型

### 1. 施工队 (Team)
```python
class Team(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str = Field(max_length=100, unique=True)  # 施工队名称
```

### 2. 采区 (Area)
```python
class Area(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    name: str = Field(max_length=100, unique=True)  # 采区名称
```

### 3. 检查记录 (InspectionRecord)
```python
class InspectionRecord(SQLModel, table=True):
    id: int = Field(default=None, primary_key=True)
    inspection_date: date      # 检查日期
    team_id: int              # 施工队编号
    area_id: int              # 采区编号
    shift: str                # 班组
    photo_path: str           # 图片存储路径
    is_safe: bool             # 模型判断结果
    created_at: datetime      # 创建时间
    updated_at: datetime      # 更新时间
    is_deleted: bool = False  # 软删除标记
    operator: Optional[str]   # 操作员
```

## 深度学习模型集成

当前系统使用模拟的深度学习模型进行安全判断。要集成实际的深度学习模型：

1. 修改 `app/services.py` 中的 `predict_safety()` 函数
2. 加载训练好的模型权重
3. 实现图片预处理逻辑
4. 调用模型进行推理

**示例** (使用 PyTorch):
```python
def predict_safety(photo_path: str) -> bool:
    # 1. 加载模型
    model = torch.load("models/safety_model.pth")
    model.eval()
    
    # 2. 预处理图片
    image = preprocess_image(photo_path)
    
    # 3. 推理
    with torch.no_grad():
        output = model(image)
        prediction = output.sigmoid().item() > 0.5
    
    return prediction
```

## 配置说明

### 数据库配置
默认使用 SQLite，如需使用 PostgreSQL:

```python
# app/database.py
DATABASE_URL = "postgresql://user:password@localhost/safety_db"
```

### 文件存储
上传的图片保存在 `static/photos/` 目录，系统会自动创建该目录。

## 生产环境部署

### 1. 使用 Gunicorn + Uvicorn
```bash
gunicorn app.main:app --workers 4 --worker-class uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### 2. 环境变量配置
```bash
export DATABASE_URL="postgresql://user:password@localhost/safety_db"
export SECRET_KEY="your-secret-key"
```

### 3. 数据库迁移 (使用 Alembic)
```bash
# 安装 Alembic
pip install alembic

# 初始化
alembic init migrations

# 生成迁移脚本
alembic revision --autogenerate -m "Initial migration"

# 应用迁移
alembic upgrade head
```

## 开发指南

### 添加新的 API 端点
1. 在 `app/routers/` 目录下创建新的路由文件
2. 在 `app/main.py` 中注册路由
3. 在 `app/services.py` 中实现业务逻辑
4. 在 `app/schemas.py` 中定义请求/响应模式

### 添加新的数据表
1. 在 `app/models.py` 中定义新的模型类
2. 在 `app/schemas.py` 中定义对应的 Pydantic 模式
3. 重启应用，数据库表会自动创建

## 测试

运行测试 (需要先编写测试文件):
```bash
pytest tests/
```

## 故障排除

### 1. 数据库连接失败
- 检查 `DATABASE_URL` 配置
- 确保数据库服务正在运行
- 检查网络连接和防火墙设置

### 2. 文件上传失败
- 检查 `static/photos/` 目录权限
- 确保磁盘空间充足
- 检查文件大小限制 (FastAPI 默认 100MB)

### 3. 模型推理失败
- 检查模型文件路径
- 确保依赖库版本兼容
- 检查图片格式支持

## 贡献指南

1. Fork 项目
2. 创建功能分支 (`git checkout -b feature/amazing-feature`)
3. 提交更改 (`git commit -m 'Add amazing feature'`)
4. 推送到分支 (`git push origin feature/amazing-feature`)
5. 创建 Pull Request

## 许可证

MIT License

## 联系方式

如有问题或���议，请通过以下方式联系：
- 项目仓库: [项目地址]
- 邮箱: [联系邮箱]