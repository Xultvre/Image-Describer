# Image Describer

An AI-powered image captioning and classification application built with BLIP (Bootstrapping Language-Image Pre-training) and ResNet-50.

## Features

- **Image Captioning**: Generates descriptive captions for uploaded images using the BLIP model
- **Image Classification**: Classifies images using ResNet-50 with confidence scores
- **Interactive UI**: User-friendly Gradio interface for easy interaction
- **Fast Inference**: GPU-accelerated model inference when available

## Tech Stack

- **Python 3.8+**
- **Gradio**: Interactive web interface
- **Transformers**: BLIP model from Hugging Face
- **PyTorch**: Deep learning framework
- **Torchvision**: Computer vision utilities

## Installation

### Prerequisites
- Python 3.8 or higher
- pip or conda

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/image-describer.git
cd image-describer
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

Run the application:
```bash
python -m src.app
```

The application will start a local Gradio server. Open your browser and navigate to the URL shown in the terminal (typically `http://localhost:7860`).

### Using the Application

1. **Name**: Enter your name (optional)
2. **Intensity**: Set the greeting intensity (1-10)
3. **Upload Files**: Upload additional files (optional)
4. **Image**: Upload an image to analyze

The application will return:
- A personalized greeting with file information
- An AI-generated caption describing the image
- Top 3 image classifications with confidence scores

## Project Structure

```
image-describer/
├── src/
│   ├── __init__.py
│   ├── config.py           # Configuration settings
│   ├── models.py           # Model loading and management
│   ├── app.py              # Main Gradio application
│   └── utils.py            # Utility functions
├── tests/
│   ├── __init__.py
│   └── test_app.py
├── .github/
│   └── workflows/
│       └── ci.yml          # CI/CD configuration
├── .gitignore
├── README.md
├── LICENSE
├── requirements.txt
├── setup.py
└── pyproject.toml
```

## Configuration

Edit `src/config.py` to customize:
- Model parameters
- Application settings
- UI customizations

## Development

### Running Tests

```bash
pytest tests/
```

### Code Quality

```bash
# Format code
black src/

# Lint code
flake8 src/

# Type checking
mypy src/
```

## Deployment

### Docker

Build and run with Docker:

```bash
docker build -t image-describer .
docker run -p 7860:7860 image-describer
```

### Cloud Deployment

This application can be deployed to:
- **Hugging Face Spaces**: Free tier available
- **AWS**: Using EC2 or Lambda
- **Google Cloud**: Using Cloud Run
- **Azure**: Using Container Instances

## Environment Variables

- `MODEL_DEVICE`: Set to `cpu` or `cuda` (default: auto-detect)
- `MAX_TOKENS`: Maximum tokens in caption generation (default: 50)
- `GRADIO_SHARE`: Set to `True` to create a public link (default: False)

## Performance

- **Initial load time**: ~30 seconds (model download + loading)
- **Inference time**: ~2-5 seconds per image (depends on image size and device)
- **GPU memory**: ~4GB (with CUDA)
- **CPU memory**: ~8GB

## License

This project is licensed under the MIT License - see [LICENSE](LICENSE) file for details.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Citation

If you use this project in your research, please cite:

```bibtex
@article{li2022blip,
  title={BLIP: Bootstrapping Language-Image Pre-training for Unified Vision-Language Understanding and Generation},
  author={Li, Junnan and Li, Dongxu and Camanho, Silvio and Gupta, Ramprasaad and Misra, Ishan},
  journal={arXiv preprint arXiv:2201.12086},
  year={2022}
}
```

## Support

For issues and questions, please open an issue on GitHub.
