from ultralytics import YOLO

def main():
    # Load the YOLOv11 classification model
    # Using the classification version of the model
    model = YOLO("yolo11m-cls.pt") 

    print("Starting training on GPU (device=0)...")

    # Train the model for classification
    results = model.train(
        data="dataset",             # Path to dataset root folder (containing train/test)
        epochs=75,                  
        imgsz=224,                  # Standard size for classification
        batch=8,                    
        device=0,                   
        patience=100,               
        workers=8,                  
        project="runs/classify",    # Save results in runs/classify/
        name="train_custom_eye",    
        save=True,                  
        save_period=-1,             
        optimizer="auto",
        seed=0,
        verbose=True,
        cos_lr=False,               
        rect=False,                 
        close_mosaic=10             
    )

    print("Training complete.")
    
    # Run validation
    print("Running validation...")
    metrics = model.val()
    print("Validation complete.")

if __name__ == "__main__":
    main()