"""
Aesthetic Classification Engine
Multi-label classifier that assigns weighted aesthetic tags
"""

import torch
import torch.nn as nn
from PIL import Image
import numpy as np
from typing import List, Tuple, Optional
import torchvision.transforms as transforms
import os

# Try to import CLIP, fallback to heuristic if not available
try:
    from transformers import CLIPProcessor, CLIPModel
    CLIP_AVAILABLE = True
except ImportError:
    CLIP_AVAILABLE = False
    print("Warning: transformers not available, falling back to heuristic classification")

# Try to import fine-tuned model
try:
    from models.vision_model import create_model
    VISION_MODEL_AVAILABLE = True
except ImportError:
    VISION_MODEL_AVAILABLE = False

# Import config
try:
    from config import MODEL_TYPE, CLIP_MODEL_NAME, FINETUNED_MODEL_PATH, FINETUNED_MODEL_ARCHITECTURE
except ImportError:
    # Default config if config.py doesn't exist
    MODEL_TYPE = "clip"
    CLIP_MODEL_NAME = "openai/clip-vit-base-patch32"
    FINETUNED_MODEL_PATH = "models/checkpoints/best_model.pth"
    FINETUNED_MODEL_ARCHITECTURE = "resnet50"


class AestheticClassifier:
    """
    Multi-label aesthetic classifier.
    Outputs weighted aesthetic tags with confidence scores.
    """
    
    # Core aesthetics taxonomy (expandable)
    AESTHETICS = [
        "Y2K Revival",
        "Gorpcore",
        "Cyber-Fairy",
        "Dark Academia",
        "Cottagecore",
        "Minimalist",
        "Streetwear",
        "Vintage",
        "Techwear",
        "Normcore",
        "Grunge",
        "Preppy",
        "Bohemian",
        "Athleisure",
        "Goth"
    ]
    
    def __init__(self):
        """Initialize aesthetic classifier"""
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        self.model = None
        self.processor = None
        self.model_type = MODEL_TYPE
        self.use_heuristic = False
        self._load_model()
        
        # Image preprocessing (for fine-tuned models)
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
            transforms.Normalize(mean=[0.485, 0.456, 0.406], 
                               std=[0.229, 0.224, 0.225])
        ])
    
    def _load_model(self):
        """
        Load aesthetic classification model.
        Supports CLIP (zero-shot), fine-tuned models, or heuristic fallback.
        """
        if self.model_type == "clip" and CLIP_AVAILABLE:
            try:
                print(f"Loading CLIP model: {CLIP_MODEL_NAME}")
                self.model = CLIPModel.from_pretrained(CLIP_MODEL_NAME)
                self.processor = CLIPProcessor.from_pretrained(CLIP_MODEL_NAME)
                self.model.to(self.device)
                self.model.eval()
                
                # Create text prompts for each aesthetic
                self.text_prompts = [
                    f"a photo of a {aesthetic.lower()} fashion outfit" 
                    for aesthetic in self.AESTHETICS
                ]
                print(f"CLIP model loaded successfully. Ready to classify {len(self.AESTHETICS)} aesthetics.")
                return
            except Exception as e:
                print(f"Failed to load CLIP model: {e}. Falling back to heuristic.")
                self.use_heuristic = True
        
        elif self.model_type == "finetuned":
            try:
                if VISION_MODEL_AVAILABLE and os.path.exists(FINETUNED_MODEL_PATH):
                    print(f"Loading fine-tuned model from {FINETUNED_MODEL_PATH}")
                    self.model = create_model(
                        num_aesthetics=len(self.AESTHETICS),
                        backbone=FINETUNED_MODEL_ARCHITECTURE,
                        pretrained=False,  # Using fine-tuned weights
                        checkpoint_path=FINETUNED_MODEL_PATH
                    )
                    self.model.to(self.device)
                    self.model.eval()
                    print("Fine-tuned model loaded successfully.")
                    return
                else:
                    if not os.path.exists(FINETUNED_MODEL_PATH):
                        print(f"Fine-tuned model not found at {FINETUNED_MODEL_PATH}. Using heuristic.")
                    else:
                        print("Vision model module not available. Using heuristic.")
                    self.use_heuristic = True
            except Exception as e:
                print(f"Failed to load fine-tuned model: {e}. Using heuristic.")
                self.use_heuristic = True
        
        # Fallback to heuristic
        if self.model_type == "heuristic" or self.use_heuristic:
            print(f"Aesthetic classifier initialized with heuristic approach ({len(self.AESTHETICS)} aesthetics)")
            self.use_heuristic = True
    
    def classify(self, image: Image.Image, segmentation_mask: np.ndarray = None) -> List[Tuple[str, float]]:
        """
        Classify outfit by aesthetic influences.
        
        Args:
            image: PIL Image of outfit
            segmentation_mask: Optional segmentation mask for focused analysis
            
        Returns:
            List of (aesthetic_name, confidence) tuples, sorted by confidence
            Percentages sum to 100%
        """
        # Use CLIP if available and model is loaded
        if self.model_type == "clip" and self.model is not None and not self.use_heuristic:
            return self._classify_with_clip(image)
        
        # Use fine-tuned model if available
        elif self.model_type == "finetuned" and self.model is not None and not self.use_heuristic:
            return self._classify_with_finetuned(image)
        
        # Fallback to heuristic
        else:
            return self._classify_with_heuristic(image, segmentation_mask)
    
    def _classify_with_clip(self, image: Image.Image) -> List[Tuple[str, float]]:
        """Classify using CLIP zero-shot model"""
        try:
            with torch.no_grad():
                # Process image and text prompts
                inputs = self.processor(
                    images=image, 
                    text=self.text_prompts, 
                    return_tensors="pt", 
                    padding=True
                ).to(self.device)
                
                # Get image and text features
                outputs = self.model(**inputs)
                image_features = outputs.image_embeds
                text_features = outputs.text_embeds
                
                # Normalize features
                image_features = image_features / image_features.norm(dim=-1, keepdim=True)
                text_features = text_features / text_features.norm(dim=-1, keepdim=True)
                
                # Compute cosine similarity
                similarities = (image_features @ text_features.T) * 100  # Scale to 0-100 range
                
                # Apply softmax to get probabilities
                probs = torch.softmax(similarities, dim=-1)
                
                # Convert to confidence scores
                scores = [(name, float(prob.item() * 100)) 
                         for name, prob in zip(self.AESTHETICS, probs[0])]
                
                # Sort and return top 5
                scores.sort(key=lambda x: x[1], reverse=True)
                return scores[:5]
        
        except Exception as e:
            print(f"CLIP classification error: {e}. Falling back to heuristic.")
            return self._classify_with_heuristic(image, None)
    
    def _classify_with_finetuned(self, image: Image.Image) -> List[Tuple[str, float]]:
        """Classify using fine-tuned model"""
        try:
            with torch.no_grad():
                # Preprocess image
                if image.mode != 'RGB':
                    image = image.convert('RGB')
                
                # Apply transforms
                input_tensor = self.transform(image).unsqueeze(0).to(self.device)
                
                # Get predictions
                logits = self.model(input_tensor)
                probs = torch.sigmoid(logits)  # Multi-label sigmoid
                
                # Convert to confidence scores
                scores = [(name, float(prob.item() * 100)) 
                         for name, prob in zip(self.AESTHETICS, probs[0])]
                
                # Filter out very low confidence and normalize top scores
                scores = [(name, score) for name, score in scores if score > 1.0]
                
                if not scores:
                    # Fallback if all scores too low
                    return self._classify_with_heuristic(image, None)
                
                # Normalize to sum to 100%
                total = sum(score for _, score in scores)
                if total > 0:
                    scores = [(name, (score / total) * 100) for name, score in scores]
                
                # Sort and return top 5
                scores.sort(key=lambda x: x[1], reverse=True)
                return scores[:5]
        
        except Exception as e:
            print(f"Fine-tuned model classification error: {e}. Falling back to heuristic.")
            return self._classify_with_heuristic(image, None)
    
    def _classify_with_heuristic(self, image: Image.Image, segmentation_mask: Optional[np.ndarray] = None) -> List[Tuple[str, float]]:
        """Fallback heuristic classification"""
        # Extract visual features
        features = self._extract_features(image, segmentation_mask)
        
        # Heuristic scoring
        scores = self._heuristic_classify(features)
        
        # Normalize to sum to 100%
        total = sum(score for _, score in scores)
        if total > 0:
            scores = [(name, (score / total) * 100) for name, score in scores]
        
        # Return top 5, sorted by confidence
        scores.sort(key=lambda x: x[1], reverse=True)
        return scores[:5]
    
    def _extract_features(self, image: Image.Image, mask: np.ndarray = None) -> dict:
        """Extract visual features for classification"""
        img_array = np.array(image)
        
        # Color analysis
        dominant_colors = self._get_dominant_colors(img_array, mask)
        
        # Texture/silhouette analysis
        gray = np.array(image.convert("L"))
        texture_score = np.std(gray)  # Rough texture measure
        
        # Shape analysis (simplified)
        edges = self._detect_edges(gray)
        edge_density = np.sum(edges > 0) / edges.size
        
        return {
            "colors": dominant_colors,
            "texture": texture_score,
            "edge_density": edge_density,
            "brightness": np.mean(gray) / 255.0
        }
    
    def _get_dominant_colors(self, img_array: np.ndarray, mask: np.ndarray = None) -> List[Tuple[int, int, int]]:
        """Extract dominant colors from image"""
        if mask is not None:
            # Mask out background
            masked = img_array.copy()
            mask_bool = mask < 128  # Assuming mask is inverted
            masked[mask_bool] = [0, 0, 0]
            pixels = masked.reshape(-1, 3)
        else:
            pixels = img_array.reshape(-1, 3)
        
        # Simple k-means would be better, but for MVP use histogram
        # Get top 3 colors
        colors = []
        for channel in range(3):
            hist, bins = np.histogram(pixels[:, channel], bins=10)
            top_bin = bins[np.argmax(hist)]
            colors.append(int(top_bin))
        
        return [tuple(colors)]  # Simplified
    
    def _detect_edges(self, gray: np.ndarray) -> np.ndarray:
        """Detect edges in grayscale image"""
        import cv2
        edges = cv2.Canny(gray, 50, 150)
        return edges
    
    def _heuristic_classify(self, features: dict) -> List[Tuple[str, float]]:
        """
        Heuristic classification based on visual features.
        This is a placeholder - replace with actual model inference.
        """
        scores = {}
        
        # Simple heuristics (these would be learned by a model)
        brightness = features["brightness"]
        texture = features["texture"]
        edge_density = features["edge_density"]
        
        # Dark aesthetics
        if brightness < 0.4:
            scores["Dark Academia"] = (0.4 - brightness) * 2.5
            scores["Goth"] = (0.4 - brightness) * 2.0
        
        # High texture = more detailed styles
        if texture > 30:
            scores["Y2K Revival"] = min(texture / 50, 1.0) * 0.8
            scores["Cyber-Fairy"] = min(texture / 50, 1.0) * 0.6
        
        # Low edge density = minimalist
        if edge_density < 0.1:
            scores["Minimalist"] = (0.1 - edge_density) * 10
            scores["Normcore"] = (0.1 - edge_density) * 8
        
        # Outdoor/utilitarian
        if brightness > 0.6 and texture > 20:
            scores["Gorpcore"] = min((brightness - 0.5) * 2, 1.0) * 0.7
            scores["Athleisure"] = min((brightness - 0.5) * 2, 1.0) * 0.5
        
        # Default fallback
        if not scores:
            scores["Streetwear"] = 0.5
            scores["Vintage"] = 0.3
        
        # Ensure all aesthetics have a score
        for aesthetic in self.AESTHETICS:
            if aesthetic not in scores:
                scores[aesthetic] = 0.1
        
        return list(scores.items())

