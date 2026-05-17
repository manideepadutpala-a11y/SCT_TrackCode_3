# Quick Start Guide: Dogs vs. Cats SVM Classifier

## 🚀 5-Minute Setup

Follow these steps to get your project running immediately.

### Step 1: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 2: Download the Dataset

**Option A: Using Kaggle CLI (Recommended)**

```bash
# Setup Kaggle API key first
# Download from: https://www.kaggle.com/settings/account
# Save to ~/.kaggle/kaggle.json (or C:\Users\<username>\.kaggle\kaggle.json on Windows)

python src/download_kaggle_dataset.py
```

**Option B: Manual Download**

1. Go to [Kaggle Dogs vs. Cats Competition](https://www.kaggle.com/c/dogs-vs-cats/data)
2. Download `train.zip` and `test1.zip`
3. Extract them:
   ```bash
   mkdir -p data
   unzip train.zip -d data/train
   unzip test1.zip -d data/test1
   ```

### Step 3: Train the Model

```bash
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

### Step 4: Make Predictions

```bash
python src/cats_vs_dogs_svm.py --mode predict --test-dir data/test1
```

This creates `predictions/test_predictions.csv` with results.

---

## 🧪 Quick Test (1000 Images)

To test without the full dataset:

```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --limit 1000
```

---

## 📊 Key Parameters

### Training Parameters

| Parameter | Default | Example | Description |
|-----------|---------|---------|-------------|
| `--kernel` | linear | `rbf` | SVM kernel type |
| `--C` | 1.0 | 10.0 | Regularization strength |
| `--image-size` | 128 128 | 96 96 | Image dimensions (px) |
| `--limit` | None | 5000 | Load only N images |
| `--gamma` | scale | 0.001 | RBF kernel coefficient |

### Common Combinations

**Fast Baseline:**
```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --kernel linear --C 1.0
```

**Accurate (Slower):**
```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --kernel rbf --C 10.0
```

**High-Resolution:**
```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --image-size 256 256
```

---

## 🎨 Project Structure

```
SCT_TrackCode_3/
├── README.md                          # Full documentation
├── QUICK_START.md                     # This file
├── requirements.txt                   # Python dependencies
├── src/
│   ├── cats_vs_dogs_svm.py            # Main classifier
│   ├── download_kaggle_dataset.py     # Dataset downloader
│   └── validate_setup.py              # Setup validator
├── docs/
│   └── index.html                     # Warm-themed project summary
├── data/
│   ├── train/                         # Training images (25,000)
│   └── test1/                         # Test images to predict
├── models/
│   └── svm_cats_dogs.joblib           # Saved trained model
└── predictions/
    └── test_predictions.csv           # Output predictions
```

---

## 🔍 Understanding the Output

### Validation Output (Training)

```
Validation accuracy: 0.8234
Classification report:
              precision    recall  f1-score   support
         cat       0.81      0.82      0.81      2500
         dog       0.84      0.83      0.84      2500
```

- **Precision**: Of all predicted dogs, how many were correct?
- **Recall**: Of all actual dogs, how many did we find?
- **F1-Score**: Harmonic mean of precision and recall

### Prediction Output (test_predictions.csv)

```
filename,prediction,probability_dog,label
dog.1.jpg,1,0.92,dog
cat.2.jpg,0,0.15,cat
dog.3.jpg,1,0.87,dog
```

- **prediction**: 0 = cat, 1 = dog
- **probability_dog**: Confidence the image is a dog
- **label**: Human-readable label

---

## ⚠️ Troubleshooting

### Issue: `FileNotFoundError: data/train not found`

**Solution**: Download the dataset first:
```bash
python src/download_kaggle_dataset.py
```

### Issue: `ModuleNotFoundError: No module named 'sklearn'`

**Solution**: Install dependencies:
```bash
pip install -r requirements.txt
```

### Issue: Out of Memory Error

**Solution**: Test with fewer images:
```bash
python src/cats_vs_dogs_svm.py --mode train --train-dir data/train --limit 5000
```

### Issue: Kaggle API Error

**Solution**: Verify API key setup:
```bash
kaggle competitions list  # Should show competitions
```

---

## 🎯 Project Objectives

✅ Load and preprocess cat/dog images  
✅ Extract HOG features for efficient classification  
✅ Train an SVM classifier  
✅ Validate performance on held-out data  
✅ Make predictions on new images  
✅ Save results in CSV format  

---

## 💡 Next Steps

1. **Baseline Run**: Get the model training and see default accuracy.
2. **Tune Parameters**: Try different kernels and C values.
3. **Analyze Results**: Review the classification report and confusion matrix.
4. **Submit**: Prepare your predictions and code for review.

---

## 📚 Additional Resources

- [HOG Feature Extraction](https://scikit-image.org/docs/stable/api/skimage.feature.html#skimage.feature.hog)
- [SVM Documentation](https://scikit-learn.org/stable/modules/svm.html)
- [Kaggle Dataset](https://www.kaggle.com/c/dogs-vs-cats/data)

---

**Ready to go! Happy classifying!** 🐕 🐈
