# convert_fire_to_yolo.py
import os
import shutil
import kagglehub
from pathlib import Path
from sklearn.model_selection import train_test_split

def convert_dataset():
    # 1. 下载数据集
    dataset_path = kagglehub.dataset_download("phylake1337/fire-dataset")
    print(f"Dataset downloaded to: {dataset_path}")
    
    # 原始目录结构：fire_dataset/fire/ 和 fire_dataset/non_fire/
    fire_dir = Path(dataset_path) / "fire"
    non_fire_dir = Path(dataset_path) / "non_fire"
    
    # 2. 创建输出目录
    output_root = Path("fire_yolo")
    for split in ["train", "val"]:
        (output_root / "images" / split).mkdir(parents=True, exist_ok=True)
        (output_root / "labels" / split).mkdir(parents=True, exist_ok=True)
    
    # 3. 收集所有图片路径并标注类别
    data = []
    for img_path in fire_dir.glob("*.*"):
        data.append((img_path, 0))       # 0: fire
    for img_path in non_fire_dir.glob("*.*"):
        data.append((img_path, 1))       # 1: non_fire (但不会写入标签，保留空文件)
    
    # 4. 划分训练/验证集 (80/20)
    train_data, val_data = train_test_split(data, test_size=0.2, random_state=42)
    
    # 5. 复制图片并生成 YOLO 标签
    def process_split(split_data, split_name):
        for img_path, label_class in split_data:
            # 复制图片（保留原名）
            dst_img = output_root / "images" / split_name / img_path.name
            shutil.copy2(img_path, dst_img)
            
            # 生成标签文件 (只有 fire 类有标注框)
            label_file = output_root / "labels" / split_name / (img_path.stem + ".txt")
            if label_class == 0:   # fire: 全图框
                # YOLO 格式: class_id x_center y_center width height (归一化)
                # 全图框即 (0.5, 0.5, 1.0, 1.0)
                with open(label_file, "w") as f:
                    f.write("0 0.5 0.5 1.0 1.0\n")
            else:                  # non_fire: 空文件
                open(label_file, "w").close()
    
    process_split(train_data, "train")
    process_split(val_data, "val")
    
    # 6. 创建 data.yaml 供 YOLO 使用
    yaml_content = f"""
        path: {output_root.resolve()}   # 数据集根目录
        train: images/train
        val: images/val

        names:
        0: fire
    """
    with open("fire_data.yaml", "w") as f:
        f.write(yaml_content)
    print("转换完成，YOLO 数据集已生成在:", output_root.resolve())
    print("配置文件: fire_data.yaml")

if __name__ == "__main__":
    convert_dataset()