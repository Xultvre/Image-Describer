"""Main Gradio application for Image Describer."""

import logging
from typing import Optional, Tuple, Dict, List
from PIL import Image

import gradio as gr

from .models import get_models
from .utils import format_greeting, format_files_info, format_result, get_top_predictions
from .config import (
    TITLE,
    DESCRIPTION,
    NUM_TOP_CLASSES,
    GRADIO_SHARE,
    SERVER_NAME,
    SERVER_PORT,
    LOG_LEVEL,
)

# Setup logging
logging.basicConfig(level=LOG_LEVEL)
logger = logging.getLogger(__name__)


def process_image(
    name: str,
    intensity: int,
    files: Optional[List] = None,
    image: Optional[Image.Image] = None,
) -> Tuple[str, Dict]:
    """Process image for captioning and classification.

    Args:
        name: User's name
        intensity: Greeting intensity (1-10)
        files: List of uploaded files
        image: PIL Image object

    Returns:
        Tuple of (result_text, confidence_dict)
    """
    if image is None:
        return "Please upload an image.", {}

    models = get_models()
    logger.info(f"Processing image with device: {models.device}")

    try:
        # Generate caption
        logger.info("Generating caption...")
        caption = models.generate_caption(image)
        logger.info(f"Caption generated: {caption}")

        # Classify image
        logger.info("Classifying image...")
        confidences = models.classify_image(image)
        top_predictions = get_top_predictions(confidences, NUM_TOP_CLASSES)
        logger.info(f"Classification complete. Top prediction: {list(top_predictions.keys())[0]}")

        # Format output
        greeting = format_greeting(name, intensity)
        files_info = format_files_info(len(files) if files else 0)
        result_text = format_result(greeting, files_info, caption)

        return result_text, top_predictions

    except Exception as e:
        error_msg = f"Error processing image: {str(e)}"
        logger.error(error_msg, exc_info=True)
        return error_msg, {}


def create_interface() -> gr.Interface:
    """Create and configure the Gradio interface.

    Returns:
        Configured Gradio Interface object
    """
    interface = gr.Interface(
        fn=process_image,
        inputs=[
            gr.Textbox(
                label="Your Name",
                placeholder="Enter your name (optional)",
                value=""
            ),
            gr.Slider(
                minimum=1,
                maximum=10,
                value=1,
                step=1,
                label="Greeting Intensity",
                info="How many times to repeat the greeting"
            ),
            gr.File(
                file_count="multiple",
                type="filepath",
                label="Upload Additional Files",
                value=None
            ),
            gr.Image(
                type="pil",
                label="Upload Image",
                sources=["upload", "clipboard"],
            ),
        ],
        outputs=[
            gr.Textbox(
                label="Result",
                lines=5,
            ),
            gr.Label(
                num_top_classes=NUM_TOP_CLASSES,
                label="Image Classification"
            ),
        ],
        title=TITLE,
        description=DESCRIPTION,
        examples=None,  # Add example images here if desired
        allow_flagging="never",
        theme=gr.themes.Soft(),
    )
    return interface


def launch_app(
    share: Optional[bool] = None,
    debug: Optional[bool] = None,
    server_name: Optional[str] = None,
    server_port: Optional[int] = None,
) -> None:
    """Launch the Gradio application.

    Args:
        share: Whether to create a public link
        debug: Whether to run in debug mode
        server_name: Server hostname
        server_port: Server port
    """
    # Use provided arguments or fall back to config
    share = share if share is not None else GRADIO_SHARE
    debug = debug if debug is not None else False
    server_name = server_name or SERVER_NAME
    server_port = server_port or SERVER_PORT

    logger.info(f"Launching Image Describer application...")
    logger.info(f"Server: {server_name}:{server_port}")
    logger.info(f"Share: {share}, Debug: {debug}")

    interface = create_interface()
    interface.launch(
        share=share,
        debug=debug,
        server_name=server_name,
        server_port=server_port,
    )


if __name__ == "__main__":
    launch_app()
