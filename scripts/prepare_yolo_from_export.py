import os
import shutil
import random
from pathlib import Path

# Set random seed for reproducibility
random.seed(42)

def prepare_yolo_dataset(export_root: str, images_dir: str, labels_dir: str, yolo_dataset_dir: str, train_ratio: float = 0.8):
    """
    Function to preprocess the dataset for YOLO format, organizing images and labels into the proper folders.

    Args:
        export_root (str): The root directory containing images and labels.
        images_dir (str): Directory containing image files.
        labels_dir (str): Directory containing label files.
        yolo_dataset_dir (str): The directory where the YOLO dataset will be created.
        train_ratio (float): The proportion of images used for training (default 80%).

    Returns:
        None
    """
    try:
        # Define image and label file extensions
        image_exts = ['.jpg', '.jpeg', '.png']
        image_files = sorted([f for f in Path(images_dir).iterdir() if f.suffix.lower() in image_exts])
        paired_files = []
        missing_labels = []

        # Iterate over all image files and pair them with their corresponding label files
        for img_path in image_files:
            label_path = Path(labels_dir) / f"{img_path.stem}.txt"
            if label_path.exists():
                paired_files.append((img_path, label_path))
            else:
                missing_labels.append(img_path.name)

        # Log the number of images and labels
        print(f"Total exported images: {len(image_files)}")
        print(f"Paired image-label files: {len(paired_files)}")
        print(f"Images missing labels: {len(missing_labels)}")

        # Shuffle files for randomization
        random.shuffle(paired_files)

        # Split files into training and validation sets
        train_count = int(len(paired_files) * train_ratio)
        train_files = paired_files[:train_count]
        val_files = paired_files[train_count:]

        print(f"Train samples: {len(train_files)}")
        print(f"Val samples: {len(val_files)}")

        # Create the YOLO dataset directories
        yolo_train_dir = Path(yolo_dataset_dir) / "train"
        yolo_val_dir = Path(yolo_dataset_dir) / "val"

        yolo_train_dir.mkdir(parents=True, exist_ok=True)
        yolo_val_dir.mkdir(parents=True, exist_ok=True)

        # Copy images and labels to the respective directories
        for img, label in train_files:
            shutil.copy(img, yolo_train_dir / img.name)
            shutil.copy(label, yolo_train_dir / label.name)
        
        for img, label in val_files:
            shutil.copy(img, yolo_val_dir / img.name)
            shutil.copy(label, yolo_val_dir / label.name)

        print(f"Dataset preparation complete. Files organized in {yolo_dataset_dir}")

    except Exception as e:
        print(f"Error occurred while preparing YOLO dataset: {e}")
        raise

if __name__ == "__main__":
    prepare_yolo_dataset(
        export_root="C:/path/to/export",
        images_dir="C:/path/to/images",
        labels_dir="C:/path/to/labels",
        yolo_dataset_dir="C:/path/to/yolo_dataset"
    )