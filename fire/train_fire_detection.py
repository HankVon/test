# train_fire_detection.py
from ultralytics import YOLO

def train():
    # 1. 加载预训练模型 (可选择 yolov8n/s/m/l/x)
    model = YOLO("yolov8n.pt")  # 自动下载预训练权重
    
    # 2. 开始训练
    results = model.train(
        data="fire_data.yaml",   # 数据集配置文件
        epochs=50,               # 训练轮次
        imgsz=640,               # 输入图像尺寸
        batch=16,                # 批次大小（根据显存调整）
        name="fire_detect",      # 实验名称
        pretrained=True,         # 使用预训练权重
        optimizer="AdamW",       # 优化器
        lr0=0.001,               # 初始学习率
        patience=10,             # 早停耐心值
        device=0,                # GPU 设备号，若无 GPU 则设为 "cpu"
        workers=4,
        val=True,
        save=True,
        verbose=True
    )
    
    # 3. 训练完成后，最佳模型保存在 runs/detect/fire_detect/weights/best.pt
    print("训练完成，最佳模型路径: runs/detect/fire_detect/weights/best.pt")
    return results

if __name__ == "__main__":
    train()