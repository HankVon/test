# inference_fire.py
import cv2
import argparse
from ultralytics import YOLO

def draw_boxes(image, results, class_names):
    """在图像上绘制边界框"""
    for box in results.boxes:
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        conf = float(box.conf[0])
        cls = int(box.cls[0])
        label = f"{class_names[cls]} {conf:.2f}"
        cv2.rectangle(image, (x1, y1), (x2, y2), (0, 0, 255), 2)
        cv2.putText(image, label, (x1, y1 - 10),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
    return image

def inference(image_path, model_path="runs/detect/fire_detect/weights/best.pt",
              conf_threshold=0.5, save_result=True):
    # 1. 加载模型
    model = YOLO(model_path)
    
    # 2. 读取图像
    img = cv2.imread(image_path)
    if img is None:
        raise FileNotFoundError(f"无法读取图像: {image_path}")
    
    # 3. 推理
    results = model(img)[0]  # 单张图像
    
    # 4. 解析结果并安全判定
    detected_fire = False
    fire_boxes = []
    if results.boxes is not None:
        for box in results.boxes:
            cls = int(box.cls[0])
            conf = float(box.conf[0])
            if cls == 0 and conf >= conf_threshold:  # 0: fire
                detected_fire = True
                fire_boxes.append(box)
    
    # 5. 业务规则：安全判定
    if detected_fire:
        verdict = "违规：检测到明火"
        print(f"[违规] 发现 {len(fire_boxes)} 处明火，置信度均≥{conf_threshold}")
    else:
        verdict = "安全：未检测到明火"
        print("[安全] 未检测到明火")
    
    # 6. 可视化（可选）
    if save_result:
        img_drawn = draw_boxes(img.copy(), results, model.names)
        out_path = "result_" + image_path.split("/")[-1]
        cv2.imwrite(out_path, img_drawn)
        print(f"结果图像已保存: {out_path}")
    
    return verdict, fire_boxes

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("image", help="输入图像路径")
    parser.add_argument("--model", default="runs/detect/fire_detect/weights/best.pt", help="模型权重路径")
    parser.add_argument("--conf", type=float, default=0.5, help="置信度阈值")
    parser.add_argument("--no-save", action="store_true", help="不保存结果图片")
    args = parser.parse_args()
    
    inference(args.image, args.model, args.conf, not args.no_save)