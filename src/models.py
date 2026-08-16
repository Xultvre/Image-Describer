"""Model loading and management utilities."""

import logging
import torch
from typing import Optional, Tuple
from PIL import Image
from transformers import BlipProcessor, BlipForConditionalGeneration
from torchvision import models, transforms

from .config import (
    CAPTION_MODEL,
    CLASSIFICATION_MODEL,
    IMAGENET_WEIGHTS,
    DEVICE,
    IMAGENET_LABELS_URL,
    MAX_TOKENS,
)

logger = logging.getLogger(__name__)


class ImageModels:
    """Container for image models with lazy loading."""

    def __init__(self):
        self._caption_processor: Optional[BlipProcessor] = None
        self._caption_model: Optional[BlipForConditionalGeneration] = None
        self._classification_model: Optional[torch.nn.Module] = None
        self._labels: Optional[list] = None
        self._device = self._get_device()

    @staticmethod
    def _get_device() -> str:
        """Determine the device to use for inference."""
        if DEVICE == "auto":
            return "cuda" if torch.cuda.is_available() else "cpu"
        return DEVICE

    @property
    def device(self) -> str:
        """Get the current device."""
        return self._device

    @property
    def caption_processor(self) -> BlipProcessor:
        """Lazy load caption processor."""
        if self._caption_processor is None:
            logger.info(f"Loading caption processor from {CAPTION_MODEL}")
            self._caption_processor = BlipProcessor.from_pretrained(CAPTION_MODEL)
        return self._caption_processor

    @property
    def caption_model(self) -> BlipForConditionalGeneration:
        """Lazy load caption model."""
        if self._caption_model is None:
            logger.info(f"Loading caption model from {CAPTION_MODEL}")
            self._caption_model = BlipForConditionalGeneration.from_pretrained(
                CAPTION_MODEL
            ).eval()
            self._caption_model = self._caption_model.to(self._device)
        return self._caption_model

    @property
    def classification_model(self) -> torch.nn.Module:
        """Lazy load classification model."""
        if self._classification_model is None:
            logger.info(f"Loading {CLASSIFICATION_MODEL} model")
            weights = getattr(models, f"{CLASSIFICATION_MODEL.upper()}_Weights")
            weights_enum = getattr(weights, IMAGENET_WEIGHTS)
            self._classification_model = getattr(
                models, CLASSIFICATION_MODEL
            )(weights=weights_enum).eval()
            self._classification_model = self._classification_model.to(self._device)
        return self._classification_model

    @property
    def labels(self) -> list:
        """Load ImageNet labels."""
        if self._labels is None:
            logger.info("Downloading ImageNet labels")
            import requests
            response = requests.get(IMAGENET_LABELS_URL)
            self._labels = response.text.split("\n")
        return self._labels

    def generate_caption(self, image: Image.Image) -> str:
        """Generate a caption for the given image."""
        try:
            inputs = self.caption_processor(image, return_tensors="pt").to(self._device)
            with torch.no_grad():
                output = self.caption_model.generate(**inputs, max_new_tokens=MAX_TOKENS)
            caption = self.caption_processor.decode(output[0], skip_special_tokens=True)
            return caption
        except Exception as e:
            logger.error(f"Error generating caption: {str(e)}")
            raise

    def classify_image(self, image: Image.Image) -> dict:
        """Classify an image and return top predictions with confidence scores."""
        try:
            # Preprocess image
            transform = transforms.Compose([
                transforms.Resize((256, 256)),
                transforms.CenterCrop((224, 224)),
                transforms.ToTensor(),
                transforms.Normalize(
                    mean=[0.485, 0.456, 0.406],
                    std=[0.229, 0.224, 0.225]
                )
            ])
            input_tensor = transform(image).unsqueeze(0).to(self._device)

            # Get predictions
            with torch.no_grad():
                output = self.classification_model(input_tensor)
                predictions = torch.nn.functional.softmax(output[0], dim=0)

            # Create confidence dict
            confidences = {
                self.labels[i]: float(predictions[i])
                for i in range(len(self.labels))
            }
            return confidences
        except Exception as e:
            logger.error(f"Error classifying image: {str(e)}")
            raise


# Global instance
_models = ImageModels()


def get_models() -> ImageModels:
    """Get the global models instance."""
    return _models
