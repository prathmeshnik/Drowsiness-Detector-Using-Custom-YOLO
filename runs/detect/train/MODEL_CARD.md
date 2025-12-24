# Model Card: YOLOv11m

## Model Details

- **Model:** YOLOv11m
- **Task:** Object Detection
- **Framework:** PyTorch

## Use Case: Driver Drowsiness Detection

This model can be used to build a driver drowsiness detection system. The system would use a camera to monitor the driver's face and detect signs of fatigue, such as closed eyes or yawning. When drowsiness is detected, the system can trigger an alert to wake up the driver and prevent accidents.

### Scenario

A camera mounted on the dashboard of a vehicle continuously captures the driver's face. The video stream is fed into the YOLOv11m model, which analyzes each frame to detect the state of the driver's eyes and mouth.

### Implementation

1.  **Input:** A video stream from a camera pointed at the driver.
2.  **Processing:** The model processes each frame of the video to identify and classify the driver's eyes (as open or closed) and mouth (to detect yawning).
3.  **Output:** If the model detects that the driver's eyes have been closed for an extended period or if the driver is yawning frequently, it triggers an alarm. The alarm could be a loud sound, a vibration in the driver's seat, or a visual warning on the dashboard.

### Benefits

-   **Increased Safety:** Helps prevent accidents caused by driver fatigue.
-   **Real-time Alerts:** Provides immediate feedback to the driver, allowing them to take corrective action.

### Limitations

-   **Lighting Conditions:** The model's performance may be affected by poor lighting conditions, such as at night or in tunnels.
-   **Occlusions:** The model may not be able to accurately detect the driver's eyes if they are wearing sunglasses or if their face is partially obscured.

## Dataset

- **Dataset:** [Link to the dataset](https://www.kaggle.com/datasets/aryansharma8911/open-closed-eyes-and-yawning-labelled)

## Training Configuration

The model was trained for 75 epochs with a batch size of 8 and an image size of 512. The optimizer used was 'auto'.

## Performance Metrics

The model achieved the following metrics on the validation set:

| Metric | Value |
|---|---|
| Precision(B) | 0.91554 |
| Recall(B) | 0.93 |
| mAP50(B) | 0.96366 |
| mAP50-95(B) | 0.66398 |

![Results](results.png)

## Visualizations

### Confusion Matrix

![Confusion Matrix](confusion_matrix.png)

## Benchmarking

*Add your benchmarking results here. For example:*

| Hardware | Inference Time (ms) | Throughput (FPS) |
|---|---|---|
| CPU (Intel Core i9) | 100 | 10 |
| GPU (NVIDIA RTX 3090) | 10 | 100 |

## Model Weights

- **Best performing model:** `weights/best.pt`
- **Last trained model:** `weights/last.pt`