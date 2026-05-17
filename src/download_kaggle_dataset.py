#!/usr/bin/env python3
"""
Helper script to download and extract the Dogs vs. Cats dataset from Kaggle.

Prerequisites:
  1. Install Kaggle CLI: pip install kaggle
  2. Download your Kaggle API key from https://www.kaggle.com/settings/account
  3. Place it in ~/.kaggle/kaggle.json (Linux/Mac) or C:\\Users\\<username>\\.kaggle\\kaggle.json (Windows)
  4. Set permissions: chmod 600 ~/.kaggle/kaggle.json (Linux/Mac)

Usage:
  python src/download_kaggle_dataset.py
  python src/download_kaggle_dataset.py --output-dir custom_data_dir
"""

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path


def check_kaggle_installed():
    """Check if Kaggle CLI is installed."""
    try:
        subprocess.run(["kaggle", "--version"], capture_output=True, check=True)
        return True
    except (subprocess.CalledProcessError, FileNotFoundError):
        return False


def download_dataset(output_dir: str = "data") -> None:
    """Download Dogs vs. Cats dataset from Kaggle."""
    if not check_kaggle_installed():
        print("❌ Error: Kaggle CLI is not installed.")
        print("\nTo fix this:")
        print("  1. Install: pip install kaggle")
        print("  2. Download API key: https://www.kaggle.com/settings/account")
        print("  3. Save to ~/.kaggle/kaggle.json (or C:\\Users\\<username>\\.kaggle\\kaggle.json on Windows)")
        print("  4. Set permissions: chmod 600 ~/.kaggle/kaggle.json (Linux/Mac)")
        sys.exit(1)

    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    print("🐕 🐈 Downloading Dogs vs. Cats dataset...")
    print(f"    Output directory: {output_path.absolute()}")

    try:
        subprocess.run(
            ["kaggle", "competitions", "download", "-c", "dogs-vs-cats", "-p", str(output_path)],
            check=True,
        )
        print("✅ Download completed!")
    except subprocess.CalledProcessError as e:
        print(f"❌ Download failed: {e}")
        sys.exit(1)

    # Extract files
    print("\n📦 Extracting training images...")
    train_zip = output_path / "train.zip"
    test_zip = output_path / "test1.zip"

    if train_zip.exists():
        shutil.unpack_archive(str(train_zip), str(output_path / "train"))
        print(f"✅ Extracted {train_zip.name}")
    else:
        print(f"⚠️  {train_zip.name} not found")

    if test_zip.exists():
        shutil.unpack_archive(str(test_zip), str(output_path / "test1"))
        print(f"✅ Extracted {test_zip.name}")
    else:
        print(f"⚠️  {test_zip.name} not found")

    # Summary
    train_dir = output_path / "train"
    test_dir = output_path / "test1"

    train_count = len(list(train_dir.glob("*.jpg"))) if train_dir.exists() else 0
    test_count = len(list(test_dir.glob("*.jpg"))) if test_dir.exists() else 0

    print("\n📊 Dataset Summary:")
    print(f"    Training images: {train_count}")
    print(f"    Test images: {test_count}")
    print("\n✨ Ready to train! Run:")
    print(f"    python src/cats_vs_dogs_svm.py --mode train --train-dir {output_path / 'train'}")


def parse_args() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Download and extract the Dogs vs. Cats dataset from Kaggle.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "--output-dir",
        default="data",
        help="Output directory for downloaded dataset.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    download_dataset(args.output_dir)
