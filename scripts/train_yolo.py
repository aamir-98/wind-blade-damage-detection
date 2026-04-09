from ultralytics import YOLO
import torch

print("CUDA available:", torch.cuda.is_available())
if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
else:
    print("Training will run on CPU.")

model = YOLO("yolov8n.pt")

model.train(
    data=r"C:\Users\A\Desktop\wind_blade_damage_project\data\yolo_dataset\dataset.yaml",
    epochs=50,
    imgsz=640,
    batch=8,
    project=r"C:\Users\A\Desktop\wind_blade_damage_project\outputs",
    name="yolo_baseline_v1"
)