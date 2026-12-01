"""
Visualization utilities for object detection and distance estimation.
"""

import cv2


def draw_detections(image, detections, distances=None):
    """
    Draw bounding boxes, labels, confidence scores and optional distances.

    Args:
        image: OpenCV image (BGR).
        detections (list): Detection dictionaries from YOLODetector.
        distances (list, optional): Distance estimates in meters,
                                    aligned with detections.

    Returns:
        numpy.ndarray: Annotated image.
    """
    annotated = image.copy()

    for i, detection in enumerate(detections):
        x1, y1, x2, y2 = map(int, detection["bbox_xyxy"])
        class_name = detection["class_name"]
        confidence = detection["confidence"]

        label = f"{class_name}: {confidence:.2f}"

        if distances is not None and i < len(distances):
            if distances[i] is not None:
                label += f" | {distances[i]:.2f} m"

        # Draw bounding box
        cv2.rectangle(
            annotated,
            (x1, y1),
            (x2, y2),
            (0, 255, 0),
            2
        )

        # Label background
        (text_width, text_height), baseline = cv2.getTextSize(
            label,
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            1
        )

        label_y = max(y1, text_height + 10)

        cv2.rectangle(
            annotated,
            (x1, label_y - text_height - 5),
            (x1 + text_width + 5, label_y + baseline),
            (0, 255, 0),
            -1
        )

        cv2.putText(
            annotated,
            label,
            (x1 + 2, label_y - 2),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (0, 0, 0),
            1,
            cv2.LINE_AA
        )

    return annotated
