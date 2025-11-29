"""
ScrollFunnel Core - Setup Configuration

Installation:
    pip install -e .

Or for development:
    pip install -e .[dev]
"""

from setuptools import setup, find_packages
from pathlib import Path

# Read README for long description
readme_file = Path(__file__).parent / "README.md"
long_description = readme_file.read_text(encoding="utf-8") if readme_file.exists() else ""

setup(
    name="scrollfunnel-core",
    version="1.0.0",
    author="Divine Supreme",
    author_email="",
    description="Transform Pain into Power - Systematic transmutation engine for sovereign architects",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/divine51353-ops/scrollfunnel-core",
    packages=find_packages(exclude=["tests", "docs", "examples"]),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "Topic :: Scientific/Engineering :: Human Machine Interfaces",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Operating System :: OS Independent",
    ],
    keywords="transmutation alchemy sovereignty griot personal-development transformation",
    python_requires=">=3.9",
    install_requires=[
        # Core has no external dependencies - pure Python
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=22.0.0",
            "mypy>=0.950",
        ],
    },
    entry_points={
        "console_scripts": [
            "scrollfunnel=cli.architect:main",
        ],
    },
    include_package_data=True,
    package_data={
        "schemas": ["*.json"],
    },
    project_urls={
        "Bug Reports": "https://github.com/divine51353-ops/scrollfunnel-core/issues",
        "Source": "https://github.com/divine51353-ops/scrollfunnel-core",
        "Documentation": "https://github.com/divine51353-ops/scrollfunnel-core/blob/main/docs/GETTING_STARTED.md",
    },
)
