"""
Reusable benchmarking utilities.

These utilities measure the execution time of a callable.
They do not automatically include image preprocessing or postprocessing;
those steps must be included in the callable if required.
"""

import time
import statistics


def benchmark_callable(fn, warmup=10, iterations=100):
    """
    Benchmark a callable using repeated execution.

    Args:
        fn: Callable to benchmark.
        warmup (int): Warm-up executions.
        iterations (int): Number of timed executions.

    Returns:
        dict: Latency statistics in milliseconds and estimated FPS.
    """
    if warmup < 0 or iterations <= 0:
        raise ValueError("Warmup must be non-negative and iterations positive.")

    for _ in range(warmup):
        fn()

    timings_ms = []

    for _ in range(iterations):
        start = time.perf_counter()
        fn()
        end = time.perf_counter()

        timings_ms.append((end - start) * 1000)

    mean_latency = statistics.mean(timings_ms)
    median_latency = statistics.median(timings_ms)

    return {
        "iterations": iterations,
        "mean_latency_ms": mean_latency,
        "median_latency_ms": median_latency,
        "mean_fps": 1000 / mean_latency if mean_latency > 0 else None,
        "min_latency_ms": min(timings_ms),
        "max_latency_ms": max(timings_ms),
    }
