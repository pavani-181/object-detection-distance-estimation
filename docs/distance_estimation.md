# Monocular Distance Estimation

## Objective
Estimate the approximate distance of detected objects using bounding-box height and an assumed camera focal length.

## Method
The pinhole camera model is used for approximate distance estimation:

D = (fy * H) / h

Where:
- D = estimated distance to the object (meters)
- fy = vertical focal length (pixels)
- H = assumed physical height of the object (meters)
- h = detected bounding-box height (pixels)

## Assumed Camera Parameters
- Resolution: 640 x 480
- fx: 800 pixels
- fy: 800 pixels
- cx: 320 pixels
- cy: 240 pixels
- Distortion coefficients: assumed zero

## Assumed Object Heights
- Cone: 0.50 m
- Barrier: 0.60 m
- Stop sign: 0.60 m

## Evaluation
Distance estimation was explored through software simulation. Bounding-box height perturbations were simulated using Gaussian noise to examine sensitivity to measurement variation.

## Limitations
- Camera parameters were assumed rather than physically calibrated.
- Object heights were representative assumptions rather than measurements of every object.
- No physical camera or real-world distance validation was conducted.
- Bounding-box height errors directly affect distance estimates.
- The method assumes the object height used in the calculation is representative of the detected object.

## Future Work
- Perform physical camera calibration.
- Collect images at measured distances.
- Evaluate distance estimation against ground-truth measurements.
- Investigate improved depth estimation approaches.
