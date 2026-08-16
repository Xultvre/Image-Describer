from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="image-describer",
    version="1.0.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="AI-powered image captioning and classification application",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/image-describer",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
    ],
    python_requires=">=3.8",
    install_requires=[
        "gradio>=4.0.0",
        "transformers>=4.30.0",
        "Pillow>=10.0.0",
        "torch>=2.0.0",
        "torchvision>=0.15.0",
        "requests>=2.31.0",
        "numpy>=1.24.0",
    ],
)
