# Model Optimization and Benchmarking

## Objective
Explore the inference performance of the trained YOLO11n model across different execution environments and an ONNX export.

## Benchmark Results

| Model / Format | Device | Latency (ms) | FPS | Size (MB) |
|---|---|---:|---:|---:|
| YOLO11n PyTorch | CPU | 141.58 | 7.06 | 5.25 |
| YOLO11n PyTorch | NVIDIA Tesla T4 GPU | 17.46 | 57.28 | 5.25 |
| YOLO11n ONNX export | CPU | 101.55 | 9.85 | 5.14 |

## ONNX Export
The trained model was exported to ONNX format with a half-precision export attempt.

- PyTorch model size: 5.25 MB
- ONNX model size: 5.14 MB
- Observed size reduction: approximately 2.18%

The ONNX Runtime environment did not have CUDA Execution Provider available. The ONNX CPU benchmark therefore used CPU execution.

## Interpretation
The measured PyTorch GPU execution was substantially faster than the measured PyTorch CPU execution in this experimental setup.

The ONNX CPU measurement also showed a lower measured latency than the PyTorch CPU measurement. However, the two benchmark pipelines were not identical:
- The PyTorch measurement used the Ultralytics prediction pipeline, including preprocessing and postprocessing.
- The ONNX measurement was based on ONNX graph execution with manually prepared input tensors.

Consequently, these values are exploratory measurements and should not be treated as a controlled, directly comparable benchmark of the underlying model runtimes.

## Limitations
- Benchmark measurements depend on hardware, software versions and runtime configuration.
- PyTorch and ONNX measurements did not use identical inference pipelines.
- ONNX GPU inference was not evaluated because CUDA Execution Provider was unavailable.
- No benchmarking was conducted on embedded hardware.
- The ONNX size difference was modest.

## Future Work
- Benchmark using identical preprocessing, inference and postprocessing pipelines.
- Evaluate ONNX Runtime with a compatible GPU execution provider.
- Test inference on edge hardware.
- Investigate additional quantization and deployment formats.
