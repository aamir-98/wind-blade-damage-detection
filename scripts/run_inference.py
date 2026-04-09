from ultralytics import YOLO

model = YOLO(
    r"C:\Users\A\Desktop\wind_blade_damage_project\outputs\yolo_baseline_v1\weights\best.pt"
)

model.predict(
    source=r"C:\Users\A\Desktop\wind_blade_damage_project\data\raw\inspection_45_T6_65d76edc-252a-4298-9e0d-a6260c2740c7\Blade_1",
    imgsz=640,
    conf=0.25,
    save=True,
    project=r"C:\Users\A\Desktop\wind_blade_damage_project\outputs",
    name="inference_blade1_inspection45"
)

print("Inference completed.")