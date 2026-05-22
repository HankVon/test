#!/usr/bin/env python3
"""
火焰检测系统测试脚本
用于验证系统各模块功能是否正常
"""

import sys
import os
import numpy as np

def test_imports():
    """测试模块导入"""
    try:
        from ultralytics import YOLO
        import cv2
        from sklearn.model_selection import train_test_split
        import kagglehub
        print("✓ 所有依赖包导入成功")
        return True
    except ImportError as e:
        print(f"✗ 导入失败: {e}")
        print("请运行: pip install -r requirements.txt")
        return False

def test_model_loading():
    """测试模型加载"""
    try:
        from ultralytics import YOLO
        model = YOLO("yolov8n.pt")
        print("✓ 预训练模型加载成功")
        return True
    except Exception as e:
        print(f"✗ 模型加载失败: {e}")
        print("注意: 首次运行会自动下载 yolov8n.pt 模型")
        return False

def test_image_reading():
    """测试图像读取和 OpenCV 功能"""
    try:
        import cv2
        
        # 创建一个测试图像
        test_img = np.zeros((100, 100, 3), dtype=np.uint8)
        cv2.rectangle(test_img, (20, 20), (80, 80), (0, 0, 255), -1)  # 红色矩形
        
        # 保存测试图像
        cv2.imwrite("test_temp.jpg", test_img)
        
        # 读取测试图像
        img = cv2.imread("test_temp.jpg")
        if img is not None and img.shape == (100, 100, 3):
            print("✓ 图像读写功能正常")
            
            # 测试绘制功能
            img_copy = img.copy()
            cv2.rectangle(img_copy, (10, 10), (90, 90), (0, 255, 0), 2)
            cv2.putText(img_copy, "Test", (30, 60), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # 清理临时文件
            os.remove("test_temp.jpg")
            return True
        else:
            print("✗ 图像读取失败或尺寸不正确")
            if os.path.exists("test_temp.jpg"):
                os.remove("test_temp.jpg")
            return False
    except Exception as e:
        print(f"✗ 图像测试失败: {e}")
        if os.path.exists("test_temp.jpg"):
            os.remove("test_temp.jpg")
        return False

def test_train_function():
    """测试训练函数导入"""
    try:
        # 测试是否能导入训练模块
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from train_fire_detection import train
        print("✓ 训练模块导入成功")
        return True
    except Exception as e:
        print(f"✗ 训练模块导入失败: {e}")
        return False

def test_inference_function():
    """测试推理函数导入"""
    try:
        # 测试是否能导入推理模块
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from inference_fire import inference, draw_boxes
        print("✓ 推理模块导入成功")
        return True
    except Exception as e:
        print(f"✗ 推理模块导入失败: {e}")
        return False

def test_convert_function():
    """测试转换函数导入"""
    try:
        # 测试是否能导入转换模块
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from convert_fire_to_yolo import convert_dataset
        print("✓ 数据集转换模块导入成功")
        return True
    except Exception as e:
        print(f"✗ 数据集转换模块导入失败: {e}")
        return False

def test_sklearn_function():
    """测试 scikit-learn 功能"""
    try:
        from sklearn.model_selection import train_test_split
        import numpy as np
        
        # 创建测试数据
        X = np.array([[1, 2], [3, 4], [5, 6], [7, 8]])
        y = np.array([0, 1, 0, 1])
        
        # 测试数据划分
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.25, random_state=42
        )
        
        if len(X_train) == 3 and len(X_test) == 1:
            print("✓ scikit-learn 数据划分功能正常")
            return True
        else:
            print("✗ scikit-learn 数据划分结果不正确")
            return False
    except Exception as e:
        print(f"✗ scikit-learn 测试失败: {e}")
        return False

def main():
    """主测试函数"""
    print("=" * 50)
    print("火焰检测系统测试")
    print("=" * 50)
    
    tests = [
        ("依赖包导入", test_imports),
        ("模型加载", test_model_loading),
        ("图像处理", test_image_reading),
        ("训练模块", test_train_function),
        ("推理模块", test_inference_function),
        ("转换模块", test_convert_function),
        ("数据划分", test_sklearn_function),
    ]
    
    passed = 0
    total = len(tests)
    
    for i, (test_name, test_func) in enumerate(tests, 1):
        print(f"\n[{i}/{total}] 测试: {test_name}")
        print("-" * 40)
        if test_func():
            passed += 1
    
    print("\n" + "=" * 50)
    print(f"测试结果: {passed}/{total} 通过")
    print("=" * 50)
    
    if passed == total:
        print("✅ 所有测试通过！系统准备就绪。")
        print("\n下一步:")
        print("1. 运行 python convert_fire_to_yolo.py 准备数据集")
        print("2. 运行 python train_fire_detection.py 训练模型")
        print("3. 运行 python inference_fire.py test_image.jpg 进行推理")
    else:
        print("❌ 部分测试失败，请检查依赖安装和环境配置。")
        print(f"失败数: {total - passed}")
    
    return 0 if passed == total else 1

if __name__ == "__main__":
    sys.exit(main())