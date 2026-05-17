#!/usr/bin/env python3
"""
Demo script to test the SVM classifier with sample or generated images.

This creates a minimal test dataset to verify the pipeline works before
downloading the full Kaggle dataset.
"""

import os
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw


def create_synthetic_dataset(output_dir: str = "data/demo", num_samples: int = 50) -> None:
    """Create synthetic cat and dog images for testing."""
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)

    print(f"📸 Generating {num_samples * 2} synthetic images in {output_dir}...")

    # Create dog images (mostly vertical patterns)
    for i in range(num_samples):
        img = Image.new("RGB", (128, 128), color=(200, 180, 160))
        draw = ImageDraw.Draw(img)

        # Draw vertical stripes (dog-like pattern)
        for x in range(0, 128, 10):
            draw.line([(x, 0), (x, 128)], fill=(100, 100, 100), width=3)

        # Add some random circles (eyes, spots)
        for _ in range(3):
            y = np.random.randint(20, 100)
            x = np.random.randint(20, 100)
            draw.ellipse([x, y, x + 20, y + 20], fill=(50, 50, 50))

        img.save(output_path / f"dog.{i:04d}.jpg")

    # Create cat images (mostly horizontal patterns)
    for i in range(num_samples):
        img = Image.new("RGB", (128, 128), color=(220, 200, 180))
        draw = ImageDraw.Draw(img)

        # Draw horizontal stripes (cat-like pattern)
        for y in range(0, 128, 10):
            draw.line([(0, y), (128, y)], fill=(150, 120, 100), width=3)

        # Add some random circles (eyes, spots)
        for _ in range(2):
            y = np.random.randint(30, 90)
            x = np.random.randint(30, 90)
            draw.ellipse([x, y, x + 15, y + 15], fill=(80, 60, 40))

        img.save(output_path / f"cat.{i:04d}.jpg")

    print(f"✅ Created {num_samples} dog and {num_samples} cat images")
    print(f"   Location: {output_path.absolute()}")
    print(f"\n🚀 Next: Train with these samples:")
    print(f"   python src/cats_vs_dogs_svm.py --mode train --train-dir {output_dir}")


def verify_demo_images(demo_dir: str = "data/demo") -> bool:
    """Verify demo images exist."""
    demo_path = Path(demo_dir)
    if not demo_path.exists():
        return False

    dog_count = len(list(demo_path.glob("dog.*.jpg")))
    cat_count = len(list(demo_path.glob("cat.*.jpg")))

    if dog_count > 0 and cat_count > 0:
        print(f"✅ Demo dataset found: {dog_count} dogs, {cat_count} cats")
        return True
    return False


def main():
    print("=" * 60)
    print("🐕 🐈 Dogs vs. Cats SVM - Demo Setup")
    print("=" * 60)

    # Check if demo images already exist
    if verify_demo_images("data/demo"):
        print("\nDemo images already exist! You can train with:")
        print("   python src/cats_vs_dogs_svm.py --mode train --train-dir data/demo")
        return

    # Create new demo dataset
    create_synthetic_dataset("data/demo", num_samples=50)

    print("\n" + "=" * 60)
    print("✨ Setup complete! Try these commands:")
    print("=" * 60)
    print("\n1. Train on synthetic images:")
    print("   python src/cats_vs_dogs_svm.py --mode train --train-dir data/demo")
    print("\n2. Then validate the setup:")
    print("   python src/validate_setup.py")
    print("\n3. Download real dataset when ready:")
    print("   python src/download_kaggle_dataset.py")


if __name__ == "__main__":
    main()
