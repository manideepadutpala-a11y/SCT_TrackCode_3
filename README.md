# Warm & Cozy Cats vs Dogs SVM

Welcome to the internship project for the Kaggle Dogs vs. Cats classification challenge. This repository contains a complete support vector machine (SVM) solution with image preprocessing, training, validation, and prediction steps.

## Project Concept

The project is designed around a warm, empathetic theme: a gentle adoption-style classifier for dogs and cats. The visual document and instructions use a calm ivory and soft brown palette inspired by the “Warm & Cozy Cozy” concept.

## What is included

- `src/cats_vs_dogs_svm.py` — Python script for training and predicting with an SVM.
- `requirements.txt` — required Python packages.
- `docs/index.html` — a warm, cozy project summary page.
- `models/` — output folder for the saved SVM model.
- `predictions/` — output folder for prediction CSV files.

## Problem Description

The training set contains 25,000 images of cats and dogs. The goal is to train an algorithm that predicts whether a new image contains a dog (`1`) or a cat (`0`). This project uses a classical computer vision pipeline:

1. Resize images to a fixed shape.
2. Convert images to grayscale.
3. Extract HOG (Histogram of Oriented Gradients) features.
4. Train an SVM classifier.
5. Predict unlabeled test images and save results.

## Setup

1. Create a Python environment.
2. Install dependencies:

```bash
pip install -r requirements.txt
```

## Dataset Instructions

Download the Kaggle Dogs vs. Cats dataset and place the files into the workspace as follows:

- `data/train/` — training images named like `cat.1234.jpg` and `dog.5678.jpg`
- `data/test1/` — unlabeled test images

If you want to use Kaggle API directly, set up your Kaggle credentials and use the Kaggle CLI.

## Training

Run training with:

```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train
```

This command builds the dataset, trains the SVM, evaluates model performance on a validation split, and saves the trained model to `models/svm_cats_dogs.joblib`.

## Prediction

Once training is complete, predict the test folder with:

```bash
python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1 --model-path models/svm_cats_dogs.joblib
```

The script writes `predictions/test_predictions.csv` with `filename`, `prediction`, `probability_dog`, and `label`.

## Directory Structure

Once set up, your workspace should look like:

```
SCT_TrackCode_3/
├── README.md
├── requirements.txt
├── src/
│   ├── cats_vs_dogs_svm.py          # Main SVM classifier
│   └── download_kaggle_dataset.py    # Helper to download data
├── docs/
│   └── index.html                    # Warm-themed project summary
├── data/
│   ├── train/                        # Training images (25,000)
│   └── test1/                        # Test images to predict
├── models/
│   └── svm_cats_dogs.joblib          # Saved trained model
└── predictions/
    └── test_predictions.csv          # Prediction output
```

## Advanced Usage

### Model Tuning

Try different kernels and regularization parameters:

```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --kernel rbf --C 10.0
```

### Quick Testing

Test with a subset of images:

```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --limit 1000
```

### Custom Image Size

Adjust the image processing:

```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --image-size 96 96
```

## Notes for a Polished Submission

- **Clean Architecture**: The model is intentionally simple and suitable for a clean internship task.
- **Extensibility**: You can extend it later with deeper neural features, data augmentation, or CNN-based approaches.
- **Documentation**: The warm-themed summary page in `docs/index.html` is meant for presentation.
- **Reproducibility**: All operations use fixed random seeds for consistent results.
- **Logging**: The script provides detailed feedback on training progress and validation metrics.

## Performance Tips

1. **Image Preprocessing**: The HOG feature extraction is fast and provides good discriminative power.
2. **SVM Parameters**: Linear kernel is faster for most cases; RBF is more flexible but slower.
3. **Feature Scaling**: StandardScaler is applied to ensure numerical stability.
4. **Data Balance**: The code handles imbalanced classes with stratified train-test splits.

## Helpful Commands Cheat Sheet

```bash
# Setup
pip install -r requirements.txt

# Training (basic)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train

# Training (with parameters)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --kernel linear --C 1.0

# Training (quick test with 1000 images)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --limit 1000

# Prediction
python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1 --model-path models/svm_cats_dogs.joblib

# Custom output location
python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1 --output-csv predictions/my_predictions.csv
```

## Visual Theme (Warm & Cozy)

The project uses a soft, empathy-driven color palette inspired by adoption and rescue sites:

- **Primary**: `#E3B04B` (Warm Cream/Beige)
- **Text**: `#5D4037` (Dark Chocolate Brown)
- **Accent**: `#8D6E63` (Warm Brown)
- **Background**: `#FAF3E0` (Ivory)

## Submission Checklist

- [ ] Download Kaggle Dogs vs. Cats dataset
- [ ] Extract images to `data/train/` and `data/test1/`
- [ ] Install dependencies: `pip install -r requirements.txt`
- [ ] Train model: `python src/cats_vs_dogs_svm.py --mode train --train-dir data/train`
- [ ] Verify validation accuracy and classification report
- [ ] Generate predictions: `python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1`
- [ ] Review `predictions/test_predictions.csv` output
- [ ] Submit your code and model for review

---

**Good luck with your internship task!** This project demonstrates core ML concepts: data loading, feature engineering, model training, validation, and prediction. Feel free to extend it with data augmentation, ensemble methods, or deep learning approaches.