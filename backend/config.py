"""
Configuration for Aesthetica Decoder models
"""

# Model selection: "clip" or "finetuned" or "heuristic" (fallback)
MODEL_TYPE = "clip"

# CLIP Configuration
CLIP_MODEL_NAME = "openai/clip-vit-base-patch32"  # Options: clip-vit-base-patch32, clip-vit-large-patch14

# Fine-tuned Model Configuration
FINETUNED_MODEL_PATH = "models/checkpoints/best_model.pth"
FINETUNED_MODEL_ARCHITECTURE = "resnet50"  # Options: resnet50, efficientnet_b3

# Model Settings
DEVICE = "cuda"  # Will auto-detect if CUDA available
NUM_AESTHETICS = 15

