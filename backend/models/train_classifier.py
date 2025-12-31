"""
Training script for fashion aesthetic classifier
Fine-tunes a pre-trained vision model on aesthetic-labeled fashion images
"""

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset, DataLoader
from torchvision import transforms
from PIL import Image
import os
from pathlib import Path
from typing import List, Tuple
import json
from tqdm import tqdm

from models.vision_model import create_model
from models.aesthetic_classifier import AestheticClassifier


class FashionAestheticDataset(Dataset):
    """
    Dataset for fashion aesthetic classification.
    Expects directory structure:
        data/
        ├── train/
        │   ├── y2k_revival/
        │   ├── gorpcore/
        │   └── ...
        ├── val/
        └── test/
    """
    
    def __init__(self, data_dir: str, split: str = "train", transform=None):
        """
        Args:
            data_dir: Root directory containing train/val/test folders
            split: Dataset split ("train", "val", or "test")
            transform: Image transforms
        """
        self.data_dir = Path(data_dir)
        self.split = split
        self.split_dir = self.data_dir / split
        self.transform = transform
        
        # Get all aesthetic class names
        self.aesthetics = sorted([d.name for d in self.split_dir.iterdir() if d.is_dir()])
        self.num_classes = len(self.aesthetics)
        
        # Create label mapping
        self.label_to_idx = {aesthetic: idx for idx, aesthetic in enumerate(self.aesthetics)}
        self.idx_to_label = {idx: aesthetic for aesthetic, idx in self.label_to_idx.items()}
        
        # Load all image paths with labels
        self.samples = []
        for aesthetic in self.aesthetics:
            aesthetic_dir = self.split_dir / aesthetic
            for img_path in aesthetic_dir.glob("*.jpg"):
                self.samples.append((str(img_path), self.label_to_idx[aesthetic]))
            for img_path in aesthetic_dir.glob("*.png"):
                self.samples.append((str(img_path), self.label_to_idx[aesthetic]))
        
        print(f"Loaded {len(self.samples)} images from {split} split")
        print(f"Aesthetics: {self.aesthetics}")
    
    def __len__(self):
        return len(self.samples)
    
    def __getitem__(self, idx):
        img_path, label_idx = self.samples[idx]
        
        # Load image
        image = Image.open(img_path).convert('RGB')
        
        if self.transform:
            image = self.transform(image)
        
        # Create multi-label target (one-hot for single label, but supports multi-label)
        target = torch.zeros(self.num_classes)
        target[label_idx] = 1.0
        
        return image, target


def get_data_transforms(split: str = "train"):
    """
    Get data augmentation transforms.
    
    Args:
        split: "train" for training (with augmentation) or "val"/"test" (no augmentation)
    """
    if split == "train":
        return transforms.Compose([
            transforms.Resize((256, 256)),
            transforms.RandomCrop(224),
            transforms.RandomHorizontalFlip(p=0.5),
            transforms.ColorJitter(brightness=0.2, contrast=0.2, saturation=0.2, hue=0.1),
            transforms.RandomRotation(degrees=10),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                               std=[0.229, 0.224, 0.225])
        ])
    else:
        return transforms.Compose([
            transforms.Resize((256, 256)),
            transforms.CenterCrop(224),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                               std=[0.229, 0.224, 0.225])
        ])


def train_epoch(model, dataloader, criterion, optimizer, device):
    """Train for one epoch"""
    model.train()
    running_loss = 0.0
    num_batches = 0
    
    pbar = tqdm(dataloader, desc="Training")
    for images, targets in pbar:
        images = images.to(device)
        targets = targets.to(device)
        
        # Forward pass
        optimizer.zero_grad()
        outputs = model(images)
        loss = criterion(outputs, targets)
        
        # Backward pass
        loss.backward()
        optimizer.step()
        
        running_loss += loss.item()
        num_batches += 1
        pbar.set_postfix({'loss': f'{loss.item():.4f}'})
    
    return running_loss / num_batches


def validate(model, dataloader, criterion, device):
    """Validate model"""
    model.eval()
    running_loss = 0.0
    num_batches = 0
    
    with torch.no_grad():
        for images, targets in tqdm(dataloader, desc="Validating"):
            images = images.to(device)
            targets = targets.to(device)
            
            outputs = model(images)
            loss = criterion(outputs, targets)
            
            running_loss += loss.item()
            num_batches += 1
    
    return running_loss / num_batches


def train_model(
    data_dir: str,
    backbone: str = "resnet50",
    num_epochs: int = 20,
    batch_size: int = 32,
    learning_rate: float = 1e-4,
    output_dir: str = "models/checkpoints",
    device: str = None
):
    """
    Train the fashion aesthetic classifier.
    
    Args:
        data_dir: Directory containing train/val/test splits
        backbone: Model backbone ("resnet50" or "efficientnet_b3")
        num_epochs: Number of training epochs
        batch_size: Batch size
        learning_rate: Initial learning rate
        output_dir: Directory to save checkpoints
        device: Device to train on (auto-detect if None)
    """
    if device is None:
        device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")
    
    # Create output directory
    os.makedirs(output_dir, exist_ok=True)
    
    # Load datasets
    train_dataset = FashionAestheticDataset(
        data_dir, 
        split="train", 
        transform=get_data_transforms("train")
    )
    val_dataset = FashionAestheticDataset(
        data_dir, 
        split="val", 
        transform=get_data_transforms("val")
    )
    
    # Create data loaders
    train_loader = DataLoader(
        train_dataset, 
        batch_size=batch_size, 
        shuffle=True, 
        num_workers=4,
        pin_memory=True if device.type == 'cuda' else False
    )
    val_loader = DataLoader(
        val_dataset, 
        batch_size=batch_size, 
        shuffle=False, 
        num_workers=4,
        pin_memory=True if device.type == 'cuda' else False
    )
    
    num_aesthetics = train_dataset.num_classes
    print(f"Number of aesthetics: {num_aesthetics}")
    
    # Create model
    model = create_model(
        num_aesthetics=num_aesthetics,
        backbone=backbone,
        pretrained=True  # Start with ImageNet weights
    )
    model.to(device)
    
    # Freeze early layers, fine-tune last few
    if backbone == "resnet50":
        # Freeze all but last 2 blocks
        for param in list(model.backbone.children())[:-2]:
            param.requires_grad = False
    
    # Loss and optimizer
    criterion = nn.BCEWithLogitsLoss()  # Multi-label binary cross-entropy
    optimizer = optim.AdamW(
        filter(lambda p: p.requires_grad, model.parameters()),
        lr=learning_rate,
        weight_decay=1e-4
    )
    
    # Learning rate scheduler
    scheduler = optim.lr_scheduler.ReduceLROnPlateau(
        optimizer, mode='min', factor=0.5, patience=3, verbose=True
    )
    
    # Training loop
    best_val_loss = float('inf')
    
    for epoch in range(num_epochs):
        print(f"\nEpoch {epoch+1}/{num_epochs}")
        print("-" * 50)
        
        # Train
        train_loss = train_epoch(model, train_loader, criterion, optimizer, device)
        
        # Validate
        val_loss = validate(model, val_loader, criterion, device)
        
        # Update learning rate
        scheduler.step(val_loss)
        
        print(f"Train Loss: {train_loss:.4f}, Val Loss: {val_loss:.4f}")
        
        # Save best model
        if val_loss < best_val_loss:
            best_val_loss = val_loss
            checkpoint_path = os.path.join(output_dir, "best_model.pth")
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'val_loss': val_loss,
                'num_aesthetics': num_aesthetics,
                'backbone': backbone,
                'aesthetics': train_dataset.aesthetics
            }, checkpoint_path)
            print(f"Saved best model to {checkpoint_path}")
        
        # Save periodic checkpoint
        if (epoch + 1) % 5 == 0:
            checkpoint_path = os.path.join(output_dir, f"checkpoint_epoch_{epoch+1}.pth")
            torch.save({
                'epoch': epoch,
                'model_state_dict': model.state_dict(),
                'optimizer_state_dict': optimizer.state_dict(),
                'val_loss': val_loss,
            }, checkpoint_path)
    
    print("\nTraining complete!")
    print(f"Best validation loss: {best_val_loss:.4f}")


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="Train fashion aesthetic classifier")
    parser.add_argument("--data_dir", type=str, required=True,
                       help="Directory containing train/val/test splits")
    parser.add_argument("--backbone", type=str, default="resnet50",
                       choices=["resnet50", "efficientnet_b3"],
                       help="Model backbone")
    parser.add_argument("--epochs", type=int, default=20,
                       help="Number of training epochs")
    parser.add_argument("--batch_size", type=int, default=32,
                       help="Batch size")
    parser.add_argument("--lr", type=float, default=1e-4,
                       help="Learning rate")
    parser.add_argument("--output_dir", type=str, default="models/checkpoints",
                       help="Output directory for checkpoints")
    
    args = parser.parse_args()
    
    train_model(
        data_dir=args.data_dir,
        backbone=args.backbone,
        num_epochs=args.epochs,
        batch_size=args.batch_size,
        learning_rate=args.lr,
        output_dir=args.output_dir
    )

