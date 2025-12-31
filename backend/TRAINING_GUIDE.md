# Training Guide for Fashion Aesthetic Classifier

## Overview

This guide explains how to train a fine-tuned vision model for fashion aesthetic classification.

## Dataset Preparation

### Option 1: Manual Dataset Structure

Create a directory structure like this:

```
data/
├── train/
│   ├── y2k_revival/
│   │   ├── image1.jpg
│   │   ├── image2.jpg
│   │   └── ...
│   ├── gorpcore/
│   ├── cyber_fairy/
│   └── ... (all 15 aesthetics)
├── val/
│   ├── y2k_revival/
│   └── ... (same structure)
└── test/
    ├── y2k_revival/
    └── ... (same structure)
```

### Option 2: Using Public Datasets

1. **Pinterest Scraping**: Use Pinterest API or web scraping to collect images tagged with aesthetic names
2. **Reddit**: Scrape fashion subreddits (r/streetwear, r/malefashion, etc.)
3. **Kaggle**: Search for "Fashion Images Dataset" or similar

### Dataset Requirements

- Minimum: 50-100 images per aesthetic per split (train/val/test)
- Recommended: 200+ images per aesthetic for training
- Image formats: JPG, PNG
- Image size: Any (will be resized to 224x224 during training)

## Training

### Basic Training Command

```bash
cd backend
source venv/bin/activate

python models/train_classifier.py \
    --data_dir data/ \
    --backbone resnet50 \
    --epochs 20 \
    --batch_size 32 \
    --lr 1e-4 \
    --output_dir models/checkpoints
```

### Parameters

- `--data_dir`: Path to dataset directory (must contain train/val/test folders)
- `--backbone`: Model architecture (`resnet50` or `efficientnet_b3`)
- `--epochs`: Number of training epochs (default: 20)
- `--batch_size`: Batch size (default: 32, adjust based on GPU memory)
- `--lr`: Learning rate (default: 1e-4)
- `--output_dir`: Where to save model checkpoints

### Training Tips

1. **Start Small**: Test with a small subset first to ensure everything works
2. **Monitor Loss**: Watch for overfitting (val loss increasing while train loss decreases)
3. **Adjust Learning Rate**: If loss doesn't decrease, try lower learning rate (1e-5)
4. **GPU Memory**: Reduce batch_size if you run out of GPU memory
5. **Early Stopping**: Manually stop training if validation loss stops improving

## Model Checkpoints

After training, checkpoints are saved in `models/checkpoints/`:

- `best_model.pth`: Best model based on validation loss
- `checkpoint_epoch_N.pth`: Periodic checkpoints every 5 epochs

## Using the Trained Model

1. Update `backend/config.py`:
   ```python
   MODEL_TYPE = "finetuned"
   FINETUNED_MODEL_PATH = "models/checkpoints/best_model.pth"
   FINETUNED_MODEL_ARCHITECTURE = "resnet50"  # or "efficientnet_b3"
   ```

2. Restart the backend server:
   ```bash
   uvicorn main:app --reload
   ```

3. The model will automatically load on first request.

## Troubleshooting

### Out of Memory
- Reduce `--batch_size` (try 16 or 8)
- Use smaller backbone (resnet50 instead of efficientnet_b3)

### Poor Performance
- Collect more training data
- Increase number of epochs
- Try different learning rates
- Use data augmentation (already included)

### Model Not Loading
- Check that checkpoint path in config.py is correct
- Verify checkpoint file exists
- Check that backbone architecture matches training

## Next Steps

1. Collect more diverse training data
2. Experiment with different architectures
3. Try ensemble methods (combine multiple models)
4. Fine-tune on specific aesthetic pairs that are confusing

