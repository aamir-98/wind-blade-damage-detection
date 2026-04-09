from pathlib import Path
import shutil
import random

random.seed(42)

EXPORT_ROOT = Path(r"C:\Users\A\Desktop\wind_blade_damage_project\data\labels\inspection_34_blade1_export")
IMAGES_DIR = EXPORT_ROOT / "images"
LABELS_DIR = EXPORT_ROOT / "labels"

YOLO_ROOT = Path(r"C:\Users\A\Desktop\wind_blade_damage_project\data\yolo_dataset")
TRAIN_RATIO = 0.8

image_exts = {".jpg", ".jpeg", ".png"}

image_files = sorted([
    p for p in IMAGES_DIR.iterdir()
    if p.is_file() and p.suffix.lower() in image_exts
])

paired_files = []
missing_labels = []

for img_path in image_files:
    label_path = LABELS_DIR / f"{img_path.stem}.txt"
    if label_path.exists():
        paired_files.append((img_path, label_path))
    else:
        missing_labels.append(img_path.name)

print(f"Total exported images: {len(image_files)}")
print(f"Paired image-label files: {len(paired_files)}")
print(f"Images missing labels: {len(missing_labels)}")

random.shuffle(paired_files)

train_count = int(len(paired_files) * TRAIN_RATIO)
train_pairs = paired_files[:train_count]
val_pairs = paired_files[train_count:]

splits = {
    "train": train_pairs,
    "val": val_pairs,
}

for split_name, pairs in splits.items():
    image_target = YOLO_ROOT / "images" / split_name
    label_target = YOLO_ROOT / "labels" / split_name

    image_target.mkdir(parents=True, exist_ok=True)
    label_target.mkdir(parents=True, exist_ok=True)

    for img_path, label_path in pairs:
        shutil.copy2(img_path, image_target / img_path.name)
        shutil.copy2(label_path, label_target / label_path.name)

print("\nDataset preparation complete.")
print(f"Train samples: {len(train_pairs)}")
print(f"Val samples: {len(val_pairs)}")