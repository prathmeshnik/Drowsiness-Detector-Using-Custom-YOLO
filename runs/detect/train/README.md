# YOLOv11 Object Detection Training Results

This repository contains the results from training a YOLOv11 object detection model for eye detection.

## Overview

This project trained a YOLO11m model to detect eyes using a custom dataset. The model was trained for 75 epochs with an image size of 512x512 pixels and a batch size of 8.

## Training Configuration

- **Model**: YOLO11m (pre-trained weights)
- **Dataset**: eye_detection_dataset.yaml
- **Epochs**: 75
- **Image Size**: 512x512
- **Batch Size**: 8
- **Optimizer**: Auto
- **Learning Rate**: 0.01 (initial), 0.01 (final)
- **Augmentation**: Various augmentations applied (Mosaic, RandAugment, HSV, Flip, etc.)

## Training Metrics

Key performance metrics after 75 epochs:

- **mAP50**: ~96.37%
- **mAP50-95**: ~66.40%
- **Precision**: ~91.55%
- **Recall**: ~93.00%

## Results Visualization

The following visualizations are included in this repository:

- `results.png`: Training and validation metrics plotted over epochs, showing loss values and performance metrics throughout training
- `BoxP_curve.png`: Precision vs Confidence curve showing how precision changes with different confidence thresholds
- `BoxR_curve.png`: Recall vs Confidence curve showing how recall changes with different confidence thresholds  
- `BoxF1_curve.png`: F1 Score vs Confidence curve showing the F1 score at different confidence thresholds, helping to select the optimal threshold
- `BoxPR_curve.png`: Precision-Recall curve showing the trade-off between precision and recall across different confidence thresholds
- `confusion_matrix.png`: Confusion matrix showing the number of true positives, false positives, false negatives, and true negatives for each class
- `confusion_matrix_normalized.png`: Normalized confusion matrix showing the same data as percentages rather than raw counts
- `labels.jpg`: Visualized ground truth labels from the dataset, showing the annotated bounding boxes used for training
- `train_batch*.jpg`: Sample training batch images with annotations, showing the input data format during training
- `val_batch*_pred.jpg`: Validation batch predictions, showing model predictions on validation data
- `val_batch*_labels.jpg`: Validation batch ground truth labels, showing the true annotations for comparison with predictions

## Training Performance

- **Training Time**: ~67,620 seconds (18.8 hours)
- **Final Training Loss**: 
  - Box Loss: 0.935
  - Classification Loss: 0.467
  - DFL Loss: 1.189
- **Final Validation Loss**: 
  - Box Loss: 1.077
  - Classification Loss: 0.572
  - DFL Loss: 1.190

## Dataset

The model was trained on a custom eye detection dataset with the following characteristics:

- Task: Object detection (detect)
- Single or multi-class detection as configured in `eye_detection_dataset.yaml`

## Usage

To replicate these results or use this trained model:

1. Ensure your environment has the necessary YOLO dependencies
2. Adjust the dataset configuration file to match your data format
3. Use the training parameters from `args.yaml` as a starting point

## Model Architecture

Based on YOLOv11m architecture with the following training settings:
- Image augmentation with Mosaic, Random Augmentation
- Auto optimizer with initial learning rate of 0.01
- Cosine learning rate scheduler
- Early stopping with patience of 100 epochs

## Notes

- The model shows excellent performance with mAP50 reaching over 96% after 75 epochs
- The training curves indicate the model did not overfit with validation loss remaining stable
- The F1 score curve demonstrates optimal confidence threshold selection
- Confusion matrix shows accurate classification performance

## File Structure

```
├── args.yaml          # Training configuration
├── results.csv        # Detailed training metrics per epoch
├── results.png        # Training/validation curve visualization
├── *.png              # Various metric curves and evaluation plots
├── *.jpg              # Sample training and validation batches with annotations
```