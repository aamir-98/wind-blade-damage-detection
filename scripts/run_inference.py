from ultralytics import YOLO
import cv2

def run_inference(model_path: str, image_path: str):
    """
    Function to run inference on a new image using the trained YOLO model.

    Args:
        model_path (str): Path to the trained YOLO model file.
        image_path (str): Path to the image on which inference is to be performed.

    Returns:
        None
    """
    try:
        # Load the trained model
        model = YOLO(model_path)
        print(f"Loaded model from {model_path}")

        # Load image for inference
        img = cv2.imread(image_path)
        if img is None:
            raise FileNotFoundError(f"Image {image_path} not found.")
        print(f"Running inference on image: {image_path}")
        
        # Perform inference
        results = model(img)

        # Print results
        print(f"Inference complete. {results.pandas().xywh}")

        # Display image with bounding boxes
        results.show()

    except Exception as e:
        print(f"Error during inference: {e}")
        raise

if __name__ == "__main__":
    run_inference("yolov8_trained.pt", "path/to/test_image.jpg")