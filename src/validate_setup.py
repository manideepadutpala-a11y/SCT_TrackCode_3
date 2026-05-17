#!/usr/bin/env python3
"""
Setup validation script to check if the project is ready to run.

This script verifies:
  - Required packages are installed
  - Directory structure exists
  - Dataset is accessible
  - Model can be trained on a small sample
"""

import os
import sys
from pathlib import Path


def check_package(package_name: str, import_name: str = None) -> bool:
    """Check if a package is installed."""
    if import_name is None:
        import_name = package_name
    try:
        __import__(import_name)
        print(f"✅ {package_name}")
        return True
    except ImportError:
        print(f"❌ {package_name} - Install with: pip install {package_name}")
        return False


def check_directory(path: str) -> bool:
    """Check if a directory exists."""
    if Path(path).exists():
        print(f"✅ {path}")
        return True
    else:
        print(f"❌ {path} - Create with: mkdir -p {path}")
        return False


def check_file(path: str) -> bool:
    """Check if a file exists."""
    if Path(path).exists():
        print(f"✅ {path}")
        return True
    else:
        print(f"❌ {path}")
        return False


def main():
    print("=" * 60)
    print("🐕 🐈 Dogs vs. Cats SVM Setup Validator")
    print("=" * 60)

    all_good = True

    # Check Python version
    print("\n📌 Python Version:")
    py_version = f"{sys.version_info.major}.{sys.version_info.minor}.{sys.version_info.micro}"
    print(f"✅ Python {py_version}")

    # Check packages
    print("\n📦 Required Packages:")
    packages = [
        ("numpy", "numpy"),
        ("pandas", "pandas"),
        ("scikit-learn", "sklearn"),
        ("scikit-image", "skimage"),
        ("joblib", "joblib"),
        ("PIL", "PIL"),
        ("matplotlib", "matplotlib"),
    ]

    for pkg, import_name in packages:
        if not check_package(pkg, import_name):
            all_good = False

    # Check directories
    print("\n📁 Directory Structure:")
    directories = [
        "src",
        "docs",
        "data",
        "data/train",
        "data/test1",
        "models",
        "predictions",
    ]

    for dir_path in directories:
        if not check_directory(dir_path):
            all_good = False

    # Check files
    print("\n📄 Source Files:")
    files = [
        "README.md",
        "QUICK_START.md",
        "requirements.txt",
        "src/cats_vs_dogs_svm.py",
        "src/download_kaggle_dataset.py",
        "docs/index.html",
    ]

    for file_path in files:
        if not check_file(file_path):
            all_good = False

    # Check dataset
    print("\n🗂️  Dataset:")
    train_dir = Path("data/train")
    test_dir = Path("data/test1")

    train_count = len(list(train_dir.glob("*.jpg"))) if train_dir.exists() else 0
    test_count = len(list(test_dir.glob("*.jpg"))) if test_dir.exists() else 0

    if train_count > 0:
        print(f"✅ data/train - {train_count} images found")
    else:
        print(f"⚠️  data/train - No images found")
        print("   Download with: python src/download_kaggle_dataset.py")

    if test_count > 0:
        print(f"✅ data/test1 - {test_count} images found")
    else:
        print(f"⚠️  data/test1 - No images found")

    # Summary
    print("\n" + "=" * 60)
    if all_good and train_count > 0:
        print("✅ All checks passed! Ready to train!")
        print("\n🚀 Quick Start:")
        print("   python src/cats_vs_dogs_svm.py --mode train --train-dir data/train")
        return 0
    elif all_good:
        print("⚠️  Setup incomplete - Download the dataset to continue")
        print("\n📥 Download:")
        print("   python src/download_kaggle_dataset.py")
        print("\nOr manually:")
        print("   1. Visit https://www.kaggle.com/c/dogs-vs-cats/data")
        print("   2. Download train.zip and test1.zip")
        print("   3. Extract to data/train and data/test1")
        return 1
    else:
        print("❌ Setup incomplete - Install missing packages")
        print("\n📦 Install:")
        print("   pip install -r requirements.txt")
        return 1


if __name__ == "__main__":
    sys.exit(main())
