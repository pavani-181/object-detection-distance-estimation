"""
Monocular distance estimation module.

Estimates distance using object bounding-box height and an assumed
physical object height with a pinhole camera model.
"""


class DistanceEstimator:
    """Estimate object distance from bounding-box height."""

    def __init__(self, focal_length_y, object_heights):
        """
        Args:
            focal_length_y (float): Vertical focal length in pixels.
            object_heights (dict): Assumed physical heights in meters.
                                  Keys are class names.
        """
        self.fy = float(focal_length_y)
        self.object_heights = object_heights

    def estimate(self, class_name, bbox_height_px):
        """
        Estimate distance using D = fy * H / h.

        Args:
            class_name (str): Detected object's class name.
            bbox_height_px (float): Bounding-box height in pixels.

        Returns:
            float: Estimated distance in meters.
        """
        if class_name not in self.object_heights:
            raise ValueError(f"Unknown object class: {class_name}")

        if bbox_height_px <= 0:
            raise ValueError("Bounding-box height must be positive.")

        physical_height = self.object_heights[class_name]
        return (self.fy * physical_height) / bbox_height_px

    def estimate_from_bbox(self, class_name, bbox_xyxy):
        """
        Estimate distance from [x1, y1, x2, y2] bounding-box coordinates.
        """
        x1, y1, x2, y2 = bbox_xyxy
        bbox_height = abs(y2 - y1)

        return self.estimate(class_name, bbox_height)
