"""
Vision Model Architecture for Fashion Aesthetic Classification
Supports ResNet and EfficientNet backbones
"""

import torch
import torch.nn as nn
from torchvision import models
from typing import Optional


class FashionAestheticModel(nn.Module):
    """
    Multi-label fashion aesthetic classifier.
    Uses pre-trained ResNet or EfficientNet as backbone.
    """
    
    def __init__(self, num_aesthetics: int = 15, backbone: str = "resnet50", pretrained: bool = True):
        """
        Args:
            num_aesthetics: Number of aesthetic classes (default: 15)
            backbone: Model backbone ("resnet50" or "efficientnet_b3")
            pretrained: Whether to use pre-trained ImageNet weights
        """
        super().__init__()
        self.num_aesthetics = num_aesthetics
        self.backbone_name = backbone
        
        if backbone == "resnet50":
            # Load pre-trained ResNet50
            if pretrained:
                backbone_model = models.resnet50(weights='IMAGENET1K_V2')
            else:
                backbone_model = models.resnet50(weights=None)
            
            # Remove final FC layer
            self.backbone = nn.Sequential(*list(backbone_model.children())[:-1])
            feature_dim = 2048
        
        elif backbone == "efficientnet_b3":
            try:
                import timm
                self.backbone = timm.create_model(
                    'efficientnet_b3',
                    pretrained=pretrained,
                    num_classes=0,  # Remove classifier
                    global_pool=''
                )
                feature_dim = 1536
            except ImportError:
                raise ImportError("timm package required for EfficientNet. Install with: pip install timm")
        
        else:
            raise ValueError(f"Unsupported backbone: {backbone}. Choose 'resnet50' or 'efficientnet_b3'")
        
        # Multi-label classification head
        self.classifier = nn.Sequential(
            nn.AdaptiveAvgPool2d((1, 1)),
            nn.Flatten(),
            nn.Linear(feature_dim, 512),
            nn.ReLU(),
            nn.Dropout(0.5),
            nn.Linear(512, 256),
            nn.ReLU(),
            nn.Dropout(0.3),
            nn.Linear(256, num_aesthetics)
        )
    
    def forward(self, x: torch.Tensor) -> torch.Tensor:
        """
        Forward pass.
        
        Args:
            x: Input tensor of shape (batch_size, 3, 224, 224)
            
        Returns:
            Logits tensor of shape (batch_size, num_aesthetics)
        """
        features = self.backbone(x)
        # Handle different backbone output shapes
        if len(features.shape) > 2:
            features = self.classifier[0](features)  # AdaptiveAvgPool2d
            features = self.classifier[1](features)  # Flatten
        else:
            features = self.classifier[1](features)  # Skip pooling if already flat
        
        # Pass through remaining classifier layers
        for layer in self.classifier[2:]:
            features = layer(features)
        
        return features
    
    def predict_proba(self, x: torch.Tensor) -> torch.Tensor:
        """
        Get probability predictions (sigmoid for multi-label).
        
        Args:
            x: Input tensor
            
        Returns:
            Probability tensor of shape (batch_size, num_aesthetics)
        """
        logits = self.forward(x)
        return torch.sigmoid(logits)


def create_model(num_aesthetics: int = 15, backbone: str = "resnet50", 
                 pretrained: bool = True, checkpoint_path: Optional[str] = None) -> FashionAestheticModel:
    """
    Factory function to create and optionally load a trained model.
    
    Args:
        num_aesthetics: Number of aesthetic classes
        backbone: Model backbone name
        pretrained: Use pre-trained weights
        checkpoint_path: Path to model checkpoint
        
    Returns:
        Initialized model
    """
    model = FashionAestheticModel(num_aesthetics=num_aesthetics, 
                                 backbone=backbone, 
                                 pretrained=pretrained)
    
    if checkpoint_path:
        print(f"Loading model checkpoint from {checkpoint_path}")
        checkpoint = torch.load(checkpoint_path, map_location='cpu')
        
        # Handle different checkpoint formats
        if isinstance(checkpoint, dict):
            if 'model_state_dict' in checkpoint:
                model.load_state_dict(checkpoint['model_state_dict'])
            elif 'state_dict' in checkpoint:
                model.load_state_dict(checkpoint['state_dict'])
            else:
                model.load_state_dict(checkpoint)
        else:
            model.load_state_dict(checkpoint)
        
        print("Model checkpoint loaded successfully")
    
    return model

