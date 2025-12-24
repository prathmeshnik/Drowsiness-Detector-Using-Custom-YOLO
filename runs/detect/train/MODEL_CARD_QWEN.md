# YOLOv11m Eye Detection Model

## Model Details

- **Model Name**: YOLOv11m Eye Detection Model
- **Architecture**: YOLOv11m (You Only Look Once version 11 medium)
- **Task**: Object Detection
- **Domain**: Computer Vision
- **Model Type**: Pre-trained model, fine-tuned for eye detection

## Model Description

This is a specialized object detection model trained using the YOLOv11m architecture specifically for detecting eyes in images. The model was trained with high precision and recall metrics, demonstrating excellent performance for eye detection tasks. It is ideal for applications requiring accurate eye localization such as facial recognition systems, eye tracking applications, medical diagnostics, and human-computer interaction systems.

## Intended Use

- Eye detection in facial recognition systems
- Computer vision applications requiring eye localization
- Eye tracking and gaze estimation applications
- Medical imaging applications (with appropriate validation)
- Human-computer interaction systems
- Augmented reality applications

## Training Data

- **Dataset**: Custom eye detection dataset (eye_detection_dataset.yaml)
- **Task Type**: Object detection (detect)
- **Number of Classes**: Single or multi-class as configured in dataset

## Training Configuration

- **Model**: YOLO11m (pre-trained weights)
- **Epochs**: 75
- **Image Size**: 512x512 pixels
- **Batch Size**: 8
- **Optimizer**: Auto
- **Initial Learning Rate**: 0.01
- **Final Learning Rate**: 0.000232
- **Warmup Epochs**: 3
- **Patience**: 100
- **Augmentation**: Mosaic, RandAugment, HSV, Flip, translation, scaling, etc.

## Performance Metrics

Based on the final epoch (75), the model achieved the following performance metrics:

- **mAP50**: 96.37% (mean Average Precision at IoU threshold of 0.50)
- **mAP50-95**: 66.40% (mean Average Precision across multiple IoU thresholds from 0.50 to 0.95)
- **Precision**: 91.55%
- **Recall**: 93.00%
- **Final Box Loss**: 1.077 (validation)
- **Final Classification Loss**: 0.572 (validation)
- **Final DFL Loss**: 1.190 (validation)

## Training Results Summary

The model was trained for 75 epochs over approximately 18.8 hours (67,620 seconds). The model showed consistent improvement throughout training without signs of overfitting, as evidenced by stable validation loss values. Performance metrics plateaued in the higher epochs, indicating the model has converged well.

## Validation and Evaluation

The model was thoroughly validated using standard object detection metrics and visualized with various plots:

- Precision-Recall (PR) curve
- F1 Score vs Confidence curve
- Precision vs Confidence curve
- Recall vs Confidence curve
- Confusion matrix (normalized and raw)

## Model Artifacts

This repository contains the following artifacts from training:

- `results.png`: Training and validation metrics plotted over epochs
- `results.csv`: Detailed training metrics per epoch
- `BoxP_curve.png`: Precision vs Confidence curve
- `BoxR_curve.png`: Recall vs Confidence curve
- `BoxF1_curve.png`: F1 Score vs Confidence curve
- `BoxPR_curve.png`: Precision-Recall curve
- `confusion_matrix.png`: Confusion matrix showing classification performance
- `confusion_matrix_normalized.png`: Normalized confusion matrix
- `labels.jpg`: Visualized ground truth labels
- `train_batch*.jpg`: Sample training batch images with annotations
- `val_batch*_pred.jpg`: Validation batch predictions
- `val_batch*_labels.jpg`: Validation batch ground truth labels
- `args.yaml`: Complete training configuration file

## Technical Specifications

- **Input Format**: Images of size 512x512 pixels
- **Output Format**: Bounding boxes with confidence scores and class predictions
- **Framework**: PyTorch (exported in TorchScript format)
- **Preprocessing**: Standard normalization and augmentation techniques
- **Postprocessing**: Non-maximum suppression with default IoU threshold of 0.7

## Limitations

- Performance may vary on images significantly different from the training dataset
- Performance might be affected on very small or occluded eyes
- The model may not generalize to all demographic groups or image conditions if not adequately represented in training data
- Performance may degrade on images with poor lighting conditions or low resolution

## Ethical Considerations

- This model should be used in compliance with privacy laws and regulations
- Consider potential bias in facial recognition applications
- Use responsibly in applications that might affect individuals' rights or opportunities

## How to Use

To use the model:

1. Load the trained model weights using the YOLOv11 framework
2. Preprocess input images to 512x512 pixels
3. Run inference to obtain bounding box predictions
4. Post-process outputs with appropriate confidence threshold (suggested: 0.25-0.50 based on F1 curve)

## Training Environment

- **YOLO Framework**: YOLOv11
- **Hardware**: NVIDIA GPU (device 0)
- **Batch Size**: 8
- **Workers**: 8 for data loading

## Version

- **Model Version**: 1.0
- **Training Date**: [Training date based on creation of this model]

## Authors

Custom model trained for eye detection task.