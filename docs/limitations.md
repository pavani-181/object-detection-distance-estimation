# Project Limitations

## 1. Dataset Limitations
- The dataset contains an imbalance among object classes.
- Barrier instances are significantly underrepresented compared with cones and stop signs.
- Barrier detection consequently exhibited weaker performance during evaluation.
- Performance may vary across lighting conditions, backgrounds, viewpoints and environments not adequately represented in the dataset.

## 2. Object Detection Limitations
- The model was trained using a finite dataset of annotated images.
- The model may not generalize equally well to unseen environments.
- Detection confidence does not guarantee the correctness of a prediction.
- The trained model has not been extensively validated in a real autonomous navigation environment.

## 3. Distance Estimation Limitations
- Camera intrinsics were assumed rather than physically calibrated.
- Representative physical object heights were assumed.
- Distance estimation was explored through software simulation.
- No real-world camera-based distance validation was performed.
- Bounding-box height variations can significantly affect estimated distance.

## 4. Optimization and Benchmarking Limitations
- PyTorch and ONNX measurements used different inference pipelines.
- The benchmark is exploratory and is not a controlled runtime comparison.
- ONNX GPU inference was not evaluated because CUDA Execution Provider was unavailable.
- No embedded hardware benchmarking was performed.
- The observed ONNX model size reduction was modest.

## 5. Future Improvements
- Collect a more balanced dataset, especially for barriers.
- Perform physical camera calibration.
- Validate distance estimates against measured ground-truth distances.
- Perform controlled benchmarking using equivalent preprocessing and postprocessing pipelines.
- Evaluate deployment on embedded or edge computing platforms.
- Explore additional model optimization and deployment approaches.
