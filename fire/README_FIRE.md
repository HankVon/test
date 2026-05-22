# 火焰检测系统 (Fire Detection System)

基于 YOLOv8 的火焰检测系统，包含数据集转换、模型训练和推理三个核心模块。

## 项目结构

```
fire/
├── convert_fire_to_yolo.py    # 数据集转换脚本
├── train_fire_detection.py    # 模型训练脚本
├── inference_fire.py          # 推理检测脚本
├── test_fire_detection.py     # 系统测试脚本
├── requirements.txt           # Python 依赖包列表
└── README_FIRE.md             # 本文档
```

## 功能特性

- **数据集自动下载与转换**：从 Kaggle 下载火焰数据集并转换为 YOLO 格式
- **YOLOv8 模型训练**：支持预训练模型微调，可自定义训练参数
- **实时火焰检测**：支持单张图像推理，输出安全判定结果
- **可视化结果**：自动绘制检测框并保存结果图像

## 快速开始

### 1. 环境准备

#### 使用 requirements.txt 安装依赖

```bash
# 创建虚拟环境（推荐）
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

# 安装依赖
pip install -r requirements.txt
```

#### 使用 pip 直接安装

```bash
pip install ultralytics opencv-python scikit-learn kagglehub
```

### 2. 数据集准备

运行数据集转换脚本，自动下载并转换火焰数据集：

```bash
python convert_fire_to_yolo.py
```

转换完成后会生成：
- `fire_yolo/`：YOLO 格式数据集（包含 train/val 划分）
- `fire_data.yaml`：YOLO 数据集配置文件

### 3. 模型训练

使用转换后的数据集训练火焰检测模型：

```bash
python train_fire_detection.py
```

训练参数可在脚本中调整：
- `epochs`：训练轮次（默认 50）
- `batch`：批次大小（默认 16，根据显存调整）
- `imgsz`：输入图像尺寸（默认 640）
- `device`：训练设备（0 为 GPU，设为 "cpu" 使用 CPU）

训练完成后，最佳模型保存在：
```
runs/detect/fire_detect/weights/best.pt
```

### 4. 火焰检测

使用训练好的模型进行火焰检测：

```bash
# 基本使用
python inference_fire.py test_image.jpg

# 指定模型和置信度阈值
python inference_fire.py test_image.jpg --model custom_model.pt --conf 0.6

# 不保存结果图片
python inference_fire.py test_image.jpg --no-save
```

## 运行测试

### 完整流程测试

运行以下命令测试整个流程：

```bash
# 1. 测试数据集转换（需要 Kaggle API 凭证）
python convert_fire_to_yolo.py

# 2. 测试模型训练（需要 GPU 或足够内存）
python train_fire_detection.py

# 3. 测试推理功能（需要训练好的模型）
# 如果没有训练好的模型，可以使用预训练模型进行测试
python inference_fire.py test_image.jpg --model yolov8n.pt
```

### 单元测试

项目包含完整的测试脚本 `test_fire_detection.py`，用于验证系统各模块功能：

```bash
# 运行完整测试套件
python test_fire_detection.py
```

测试脚本会检查：
- ✅ 所有依赖包是否正确安装
- ✅ YOLO 模型能否正常加载
- ✅ OpenCV 图像处理功能
- ✅ 训练、推理、转换模块导入
- ✅ scikit-learn 数据划分功能

### 快速功能测试

```bash
# 仅测试基本功能（不依赖外部数据）
python -c "from ultralytics import YOLO; import cv2; print('基本功能正常')"

# 测试推理模块
python -c "from inference_fire import draw_boxes; print('推理模块导入成功')"

# 测试训练模块
python -c "from train_fire_detection import train; print('训练模块导入成功')"
```
