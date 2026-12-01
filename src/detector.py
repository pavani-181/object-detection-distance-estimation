"""
YOLO-based object detection module.

Provides a reusable wrapper around the Ultralytics YOLO model.
"""

from ultralytics import YOLO


class YOLODetector:
    """Load and run a trained YOLO object detection model."""

    def __init__(self, model_path, conf_threshold=0.25):
        """
        Initialize the detector.

        Args:
            model_path (str): Path to the trained YOLO weights.
            conf_threshold (float): Confidence threshold for detections.
        """
        self.model = YOLO(model_path)
        self.conf_threshold = conf_threshold

    def detect(self, image, conf=None, device=None):
        """
        Run object detection on an image.

        Args:
            image: Image path, NumPy image, or supported Ultralytics input.
            conf (float, optional): Override confidence threshold.
            device (str, optional): Device such as 'cpu' or '0'.

        Returns:
            list: Ultralytics prediction results.
        """
        confidence = conf if conf is not None else self.conf_threshold

        kwargs = {"conf": confidence, "verbose": False}
        if device is not None:
            kwargs["device"] = device

        return self.model.predict(source=image, **kwargs)

    def get_detections(self, image, conf=None, device=None):
        """
        Return detections as a list of dictionaries.

        Each detection contains class ID, class name, confidence,
        and bounding-box coordinates.
        """
        results = self.detect(image, conf=conf, device=device)
        detections = []

        for result in results:
            boxes = result.boxes
            if boxes is None:
                continue

            for box in boxes:
                class_id = int(box.cls.item())
                confidence = float(box.conf.item())
                coordinates = box.xyxy[0].tolist()

                detections.append({
                    "class_id": class_id,
                    "class_name": self.model.names[class_id],
                    "confidence": confidence,
                    "bbox_xyxy": coordinates
                })

        return detections
