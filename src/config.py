"""Configuration settings for the Image Describer application."""

import os
from typing import Literal

# Model Configuration
CAPTION_MODEL = "Salesforce/blip-image-captioning-large"
CLASSIFICATION_MODEL = "resnet50"
IMAGENET_WEIGHTS = "IMAGENET1K_V1"

# Device Configuration
DEVICE = os.getenv("MODEL_DEVICE", "auto")  # 'auto', 'cuda', or 'cpu'

# Generation Configuration
MAX_TOKENS = int(os.getenv("MAX_TOKENS", "50"))
MIN_TOKENS = 10

# UI Configuration
TITLE = "Image Describer"
DESCRIPTION = "Upload an image to generate a caption and get classification predictions."
GRADIO_SHARE = os.getenv("GRADIO_SHARE", "False").lower() == "true"
GRADIO_DEBUG = os.getenv("GRADIO_DEBUG", "False").lower() == "true"
SERVER_NAME = os.getenv("SERVER_NAME", "0.0.0.0")
SERVER_PORT = int(os.getenv("SERVER_PORT", "7860"))

# Number of top classes to show in classification
NUM_TOP_CLASSES = 3

# ImageNet labels URL
IMAGENET_LABELS_URL = "https://git.io/JJkYN"

# Cache Configuration
CACHE_DIR = os.path.join(os.path.expanduser("~"), ".cache", "image-describer")
os.makedirs(CACHE_DIR, exist_ok=True)

# Logging
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
