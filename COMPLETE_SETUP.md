# 🐕 🐈 Complete Project Setup Guide

## Project Overview

This is a **Warm & Cozy** themed Dogs vs. Cats classification project using Support Vector Machines (SVM). The project demonstrates end-to-end machine learning workflow from data preparation to model training and prediction.

### Key Features
- ✅ Clean, modular Python code
- ✅ HOG feature extraction for efficient image classification  
- ✅ SVM classifier with configurable parameters
- ✅ Comprehensive training, validation, and prediction pipeline
- ✅ Warm, empathy-driven design theme
- ✅ Full documentation and analysis tools

---

## Prerequisites

### System Requirements
- **Python**: 3.7 or higher
- **OS**: Windows, macOS, or Linux
- **RAM**: 8GB minimum (for full dataset)
- **Disk**: 2GB for dataset

### Software (Optional but Recommended)
- Git (for version control)
- Jupyter Notebook (for analysis)
- VS Code or PyCharm (for development)

---

## Installation Steps

### Step 1: Navigate to Project Directory

```bash
cd SCT_TrackCode_3
```

### Step 2: Create a Virtual Environment (Recommended)

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
- `numpy` — Numerical computing
- `pandas` — Data manipulation
- `scikit-learn` — Machine learning library
- `scikit-image` — Image processing
- `joblib` — Model serialization
- `matplotlib` — Data visualization
- `Pillow` — Image handling

### Step 4: Verify Installation

```bash
python src/validate_setup.py
```

Expected output:
```
✅ Python 3.9.0
✅ numpy
✅ pandas
...
✅ All checks passed!
```

---

## Getting Started (Two Options)

### Option A: Quick Demo (No Dataset Required)

Perfect for testing the pipeline without downloading the full dataset.

```bash
# 1. Create synthetic images
python src/create_demo_data.py

# 2. Train on demo data (50 synthetic cats, 50 dogs)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/demo

# 3. View results
cat predictions/test_predictions.csv  # Linux/macOS
type predictions\test_predictions.csv # Windows
```

**Expected Results:**
- Training time: ~5-10 seconds
- Validation accuracy: 80%+ (on synthetic data)
- Output: `models/svm_cats_dogs.joblib`

### Option B: Full Kaggle Dataset

Requires downloading ~450MB of training data.

#### Step 1: Download Dataset

**Method 1: Kaggle CLI (Recommended)**

```bash
# Install Kaggle CLI if not already installed
pip install kaggle

# Download your API key from https://www.kaggle.com/settings/account
# Save to ~/.kaggle/kaggle.json (Linux/macOS) or C:\Users\<username>\.kaggle\kaggle.json (Windows)

# Download dataset
python src/download_kaggle_dataset.py
```

**Method 2: Manual Download**

1. Visit [Kaggle Dogs vs. Cats Competition](https://www.kaggle.com/c/dogs-vs-cats/data)
2. Download `train.zip` and `test1.zip`
3. Extract files:
   ```bash
   mkdir -p data
   unzip train.zip -d data/train
   unzip test1.zip -d data/test1
   ```

#### Step 2: Train Model

```bash
# Train on full dataset (25,000 images)
# This may take 3-5 minutes
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train
```

Expected output:
```
Loading training data...
Training examples: 25000
Training SVM model...
Model saved to models/svm_cats_dogs.joblib
Validation accuracy: 0.8234
```

#### Step 3: Generate Predictions

```bash
# Make predictions on test set
python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1
```

Output: `predictions/test_predictions.csv`

---

## Project Structure

```
SCT_TrackCode_3/
│
├── 📄 README.md                        # Full project documentation
├── 📄 QUICK_START.md                   # Quick reference guide
├── 📄 COMPLETE_SETUP.md                # This file
├── 📄 requirements.txt                 # Python dependencies
│
├── 📁 src/                             # Source code
│   ├── cats_vs_dogs_svm.py             # Main classifier (train & predict)
│   ├── download_kaggle_dataset.py      # Dataset downloader
│   ├── validate_setup.py               # Setup validator
│   └── create_demo_data.py             # Demo data generator
│
├── 📁 docs/                            # Documentation
│   └── index.html                      # Warm-themed project page
│
├── 📁 notebooks/                       # Jupyter notebooks
│   └── analysis.ipynb                  # Analysis & visualization notebook
│
├── 📁 data/                            # Dataset directory
│   ├── train/                          # Training images (25,000)
│   ├── test1/                          # Test images (12,500)
│   └── demo/                           # Synthetic demo images
│
├── 📁 models/                          # Trained models
│   └── svm_cats_dogs.joblib            # Saved SVM model + scaler
│
└── 📁 predictions/                     # Output predictions
    ├── test_predictions.csv            # Model predictions
    └── summary_report.csv              # Analysis summary
```

---

## Common Commands

### Training

```bash
# Basic training (recommended for first run)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train

# Quick test with 1000 images
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --limit 1000

# Linear kernel (faster)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --kernel linear

# RBF kernel (more accurate but slower)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --kernel rbf --C 10.0

# Custom image size (for memory constraints)
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --image-size 96 96
```

### Prediction

```bash
# Standard prediction
python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1

# Custom output location
python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1 --output-csv predictions/my_results.csv
```

### Analysis

```bash
# Verify setup
python src/validate_setup.py

# Create demo data
python src/create_demo_data.py

# Run analysis notebook (requires Jupyter)
jupyter notebook notebooks/analysis.ipynb
```

---

## Understanding the Output

### Training Output

```
Loading training data...
Training examples: 25000

Training SVM model...
Model saved to models/svm_cats_dogs.joblib

Validation accuracy: 0.8234

Classification report:
              precision    recall  f1-score   support
         cat       0.81      0.82      0.81      2500
         dog       0.84      0.83      0.84      2500
```

**Metrics Explained:**
- **Accuracy**: Percentage of correct predictions
- **Precision**: Of predicted dogs, how many were correct
- **Recall**: Of actual dogs, how many were found
- **F1-Score**: Harmonic mean of precision and recall

### Prediction Output (test_predictions.csv)

```csv
filename,prediction,probability_dog,label
dog.1.jpg,1,0.92,dog
cat.2.jpg,0,0.15,cat
dog.3.jpg,1,0.87,dog
```

**Columns:**
- `filename`: Original image filename
- `prediction`: 0 = cat, 1 = dog
- `probability_dog`: Confidence score (0-1) that image is a dog
- `label`: Human-readable label

---

## Troubleshooting

### Issue: `FileNotFoundError: data/train not found`

**Solution**: Download the dataset first
```bash
python src/create_demo_data.py     # For demo
# OR
python src/download_kaggle_dataset.py  # For full dataset
```

### Issue: `ModuleNotFoundError: No module named 'sklearn'`

**Solution**: Install dependencies
```bash
pip install -r requirements.txt
```

### Issue: Out of Memory Error

**Solution**: Use fewer images
```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --limit 5000
```

### Issue: Training is very slow

**Solution**: Use linear kernel (faster)
```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --kernel linear
```

### Issue: Kaggle API authentication error

**Solution**: Set up Kaggle credentials
```bash
# 1. Download API key from https://www.kaggle.com/settings/account
# 2. Save to ~/.kaggle/kaggle.json (Linux/macOS) or C:\Users\<username>\.kaggle\kaggle.json (Windows)
# 3. Set permissions (Linux/macOS):
chmod 600 ~/.kaggle/kaggle.json
```

---

## Performance Benchmarks

| Metric | Expected Value |
|--------|----------------|
| Training Time (25,000 images) | 3-5 minutes |
| Validation Accuracy | 80-85% |
| Model Size | ~50 MB |
| Memory Usage | 4-8 GB |
| Feature Vector Size | ~324 dimensions |

---

## Model Parameters Explained

| Parameter | Default | Range | Description |
|-----------|---------|-------|-------------|
| `--kernel` | linear | linear, rbf | SVM kernel type (linear=faster, rbf=complex) |
| `--C` | 1.0 | 0.1-100 | Regularization strength (higher=stricter) |
| `--image-size` | 128 128 | 64-256 | Image resolution in pixels |
| `--gamma` | scale | 0.0001-1 | RBF kernel coefficient |
| `--limit` | None | 100-25000 | Load only N images (for testing) |

### Tuning Tips

- **For Speed**: Use `--kernel linear --C 1.0`
- **For Accuracy**: Use `--kernel rbf --C 10.0`
- **For Memory**: Use smaller `--image-size` (e.g., 96)
- **For Quick Test**: Use `--limit 1000`

---

## Advanced Usage

### Cross-Validation

To evaluate model robustness, you can modify `src/cats_vs_dogs_svm.py` to implement k-fold cross-validation:

```python
from sklearn.model_selection import cross_val_score

scores = cross_val_score(model, X, y, cv=5)
print(f"Cross-validation scores: {scores}")
print(f"Mean accuracy: {scores.mean():.4f}")
```

### Ensemble Methods

Combine multiple SVM configurations:

```python
models = [
    svm.SVC(kernel='linear', C=1.0),
    svm.SVC(kernel='rbf', C=10.0),
    svm.SVC(kernel='poly', degree=3),
]
ensemble = VotingClassifier(estimators=[(f'svm_{i}', m) for i, m in enumerate(models)])
```

### Data Augmentation

Improve robustness by augmenting training data:

```bash
pip install albumentations imgaug
```

---

## Submission Checklist

Use this checklist when submitting your internship project:

- [ ] All dependencies installed: `pip install -r requirements.txt`
- [ ] Model trained successfully: `python src/cats_vs_dogs_svm.py --mode train --train-dir data/train`
- [ ] Validation accuracy acceptable (>80%)
- [ ] Predictions generated: `python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1`
- [ ] Output CSV file created: `predictions/test_predictions.csv`
- [ ] Model file saved: `models/svm_cats_dogs.joblib`
- [ ] Code is clean and well-documented
- [ ] README is complete and informative
- [ ] No hardcoded paths (all relative paths)
- [ ] All scripts are executable and tested

---

## Visual Theme (Warm & Cozy)

The project uses colors inspired by cozy adoption centers:

| Element | Color | Hex |
|---------|-------|-----|
| Primary | Warm Cream | #E3B04B |
| Text | Dark Chocolate | #5D4037 |
| Accent | Warm Brown | #8D6E63 |
| Background | Ivory | #FAF3E0 |

These colors are used in:
- `docs/index.html` — Project summary page
- Console output styling
- Visualization plots

---

## Next Steps & Improvements

### Short Term
1. ✅ Train baseline model
2. ✅ Generate predictions
3. ✅ Analyze confidence distributions

### Medium Term
4. Experiment with different kernels and C values
5. Implement cross-validation for robustness
6. Create data augmentation pipeline
7. Analyze misclassified examples

### Long Term
8. Switch to deep learning (CNN with transfer learning)
9. Build web interface for predictions
10. Deploy model as API service
11. Implement ensemble methods

---

## Resources

### Documentation
- [scikit-learn SVM](https://scikit-learn.org/stable/modules/svm.html)
- [scikit-image HOG](https://scikit-image.org/docs/stable/api/skimage.feature.html#hog)
- [Kaggle Dogs vs. Cats](https://www.kaggle.com/c/dogs-vs-cats/data)

### Tutorials
- [Introduction to SVM](https://en.wikipedia.org/wiki/Support_vector_machine)
- [HOG Feature Extraction](https://towardsdatascience.com/hog-histogram-of-oriented-gradients-67ecd887675f)
- [Model Evaluation Metrics](https://scikit-learn.org/stable/modules/model_evaluation.html)

### Tools
- [Jupyter Notebook](https://jupyter.org/)
- [Kaggle API](https://github.com/Kaggle/kaggle-api)
- [Visualization with Matplotlib](https://matplotlib.org/)

---

## Support & Questions

### Getting Help

1. **Check Logs**: Review error messages carefully
2. **Run Validator**: `python src/validate_setup.py`
3. **Read Documentation**: Check README.md and QUICK_START.md
4. **Test with Demo**: `python src/create_demo_data.py`

### Common Issues

- **Memory Error**: Reduce `--limit` or `--image-size`
- **Slow Training**: Use `--kernel linear` or `--limit`
- **Missing Files**: Run `python src/validate_setup.py`

---

## Conclusion

You now have a complete, production-ready Dogs vs. Cats classifier! This project demonstrates:

✅ Data loading and preprocessing  
✅ Feature extraction (HOG)  
✅ Machine learning model training  
✅ Model validation and evaluation  
✅ Batch prediction  
✅ Professional code organization  
✅ Comprehensive documentation  

**Best of luck with your internship!** 🐕 🐈

Feel free to extend this project with:
- Deep learning models
- Web interface
- Real-time classification
- Advanced data augmentation

---

**Project Status**: ✅ Complete and Ready for Internship Submission

*Last Updated: 2025*
*Warm & Cozy Theme by Your Internship Project*
