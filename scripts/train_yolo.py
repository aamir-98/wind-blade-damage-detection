from ultralytics import YOLO

def train_yolo_model(dataset_dir: str, epochs: int = 50, batch_size: int = 16, img_size: int = 640):
    """
    Function to train a YOLOv8 model on the prepared dataset.

    Args:
        dataset_dir (str): The directory containing the dataset in YOLO format.
        epochs (int): Number of training epochs (default 50).
        batch_size (int): Batch size for training (default 16).
        img_size (int): Image size used for training (default 640).

    Returns:
        None
    """
    try:
        # Load the YOLO model
        model = YOLO("yolov8n.yaml")  # You can load a custom model if needed
        
        # Train the model
        print(f"Training YOLO model on dataset: {dataset_dir}")
        model.train(data=dataset_dir, epochs=epochs, batch_size=batch_size, imgsz=img_size)
        print("Training complete.")
        
        # Save the trained model
        model.save("yolov8_trained.pt")
        print("Model saved to 'yolov8_trained.pt'")
    
    except Exception as e:
        print(f"Error during training: {e}")
        raise

if __name__ == "__main__":
    train_yolo_model("path/to/yolo_dataset")