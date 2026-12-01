# Vision-Based Navigation: Object Detection, Distance Estimation & Optimization

A computer vision pipeline for navigation-oriented perception, combining object detection, monocular distance estimation, and inference optimization experiments.

## Overview

This project explores a vision-based perception pipeline for navigation scenarios. It focuses on detecting road-related objects, estimating their approximate distance using a monocular camera model, and benchmarking inference performance.

The project consists of three components:

- **Object Detection:** Fine-tuning YOLO11n to detect cones, barriers, and stop signs.
- **Distance Estimation:** Estimating object distance using bounding-box height and the pinhole camera model.
- **Model Optimization & Benchmarking:** Exploring ONNX export and benchmarking inference performance.

## Project Pipeline

1. Dataset preparation and consolidation.
2. Fine-tuning YOLO11n.
3. Evaluating object detection performance.
4. Estimating object distance from bounding boxes.
5. Exploring ONNX export and benchmarking.

## Object Detection

### Classes

| Class ID | Object |
|---|---|
| 0 | Cone |
| 1 | Barrier |
| 2 | Stop Sign |

### Dataset

| Split | Images |
|---|---:|
| Train | 2,155 |
| Validation | 272 |
| Test | 266 |
| **Total** | **2,693** |

### Model Configuration

- Model: YOLO11n
- Pretrained weights: YOLO11n
- Framework: Ultralytics
- Training epochs: 50
- Image size: 640
- Batch size: 16
- Training environment: Tesla T4 GPU

### Recorded Test Performance

| Metric | Value |
|---|---:|
| Precision | 0.706 |
| Recall | 0.653 |
| mAP@50 | 0.648 |
| mAP@50–95 | 0.470 |

### Class-wise Test Performance

| Class | Precision | Recall | mAP@50 | mAP@50–95 |
|---|---:|---:|---:|---:|
| Cone | 0.677 | 0.790 | 0.781 | 0.451 |
| Barrier | 0.460 | 0.180 | 0.164 | 0.0752 |
| Stop Sign | 0.982 | 0.990 | 0.999 | 0.884 |

Detection plots, training curves, confusion matrices, validation visualizations and sample predictions are available in `results/detection/`.

## Distance Estimation

Object distance is estimated using the pinhole camera model:

**D = (fy × H) / h**

Where:

- D: Estimated distance
- fy: Vertical focal length in pixels
- H: Assumed physical object height
- h: Bounding-box height in pixels

### Assumptions

- Image resolution: 640 × 480
- Vertical focal length: 800 pixels
- Principal point: (320, 240)
- Zero lens distortion
- Assumed cone height: 0.50 m
- Assumed barrier height: 0.60 m
- Assumed stop sign height: 0.60 m

Distance estimation experiments include a simulation using hypothetical distances and Gaussian bounding-box measurement noise.

### Simulation Evaluation

The simulation used:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Percentage Error (MAPE)

Existing visualizations extracted from the original notebook:

- `results/distance_estimation/detection_with_distance.png`
- `results/distance_estimation/actual_vs_estimated_distance.png`

**Note:** Distance estimation was based on assumed camera parameters and simulation. It was not validated using a physically calibrated camera or real-world measurements.

## Model Optimization & Benchmarking

The project explored ONNX export and benchmarked inference performance.

### Benchmark Results

| Configuration | Latency | FPS |
|---|---:|---:|
| PyTorch CPU | 141.58 ms | 7.06 |
| PyTorch GPU (Tesla T4) | 17.46 ms | 57.28 |
| ONNX Runtime CPU | 101.55 ms | 9.85 |

### Model Size

| Model | Size |
|---|---:|
| PyTorch | 5.25 MB |
| ONNX | 5.14 MB |

Reported model size reduction: approximately 2.18%.

Benchmark artifacts:

- `results/optimization/benchmark_results.csv`
- `results/optimization/benchmark_plot.png`

**Benchmarking caveat:** The PyTorch benchmark included Ultralytics preprocessing and postprocessing, whereas the ONNX benchmark used manually prepared tensor inputs for graph execution. The comparison is not strictly apples-to-apples. ONNX GPU benchmarking was not performed.

## Repository Structure

- `notebooks/` — Original experimental notebook
- `src/` — Detector, distance estimation, visualization and benchmark utilities
- `config/` — Configuration files
- `models/` — Model weights and ONNX model
- `results/` — Detection, distance estimation and benchmarking artifacts
- `docs/` — Technical documentation
- `requirements.txt` — Dependencies

## Technologies

- Python
- PyTorch
- Ultralytics YOLO
- OpenCV
- NumPy
- Pandas
- Matplotlib
- ONNX
- ONNX Runtime

## Limitations

- Detection performance varies across classes.
- Barrier detection showed relatively low recall in the recorded evaluation.
- Distance estimation relies on assumed object dimensions and camera parameters.
- Distance estimation was simulation-based and not physically validated.
- Benchmark measurements used different execution pipelines and are not a strictly controlled comparison.
- ONNX GPU inference was not benchmarked.

## Future Scope

- Improve detection performance for underrepresented classes.
- Explore dataset balancing and additional data.
- Validate distance estimation using a calibrated physical camera.
- Investigate deployment-oriented inference optimization.
- Explore integration with a navigation or robotics platform.

## Project Artifacts

This repository includes the original experimental notebook, model weights, source code, configuration files, recorded results, plots, benchmark artifacts and technical documentation.
