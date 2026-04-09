from ultralytics import YOLO
import torch
from PIL import Image
import numpy as np

def run_inference_with_postprocessing(model, img_path, confidence_threshold=0.5, iou_threshold=0.5):
    # Load image
    img = Image.open(img_path)
    
    # Run inference
    results = model(img)  # Run inference
    
    # Apply confidence thresholding and NMS
    pred = results.pred[0]  # predictions for the first image
    pred = pred[pred[:, 4] > confidence_threshold]  # filter out predictions with low confidence
    pred = non_max_suppression(pred, conf_thres=confidence_threshold, iou_thres=iou_threshold)
    
    # Process NMS results (bounding boxes)
    boxes = pred[0][:, :4]  # Get the bounding box coordinates
    scores = pred[0][:, 4]  # Get the confidence scores
    class_ids = pred[0][:, 5]  # Get the class IDs
    
    return boxes, scores, class_ids

def non_max_suppression(prediction, conf_thres=0.5, iou_thres=0.5):
    """
    NMS function (can be modified or used from YOLOv5 implementation).
    Removes duplicate bounding boxes based on Intersection over Union (IoU).
    """
    return torch.ops.torchvision.nms(prediction[:, :4], prediction[:, 4], iou_thres)

if __name__ == '__main__':
    # Load YOLOv8 model (pre-trained)
    model = YOLO('yolov8n.pt')
    
    # Specify image path for inference
    img_path = 'data/images/sample_image.jpg'
    
    # Run inference and post-processing
    boxes, scores, class_ids = run_inference_with_postprocessing(model, img_path)
    
    print(f"Bounding boxes: {boxes}")
    print(f"Scores: {scores}")
    print(f"Class IDs: {class_ids}")