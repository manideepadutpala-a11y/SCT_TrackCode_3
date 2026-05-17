import argparse
import os
import re
from typing import List, Tuple

import joblib
import numpy as np
import pandas as pd
from skimage import color, feature, io, transform
from sklearn import svm
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


def parse_label(filename: str) -> int:
    filename = filename.lower()
    if "dog" in filename:
        return 1
    if "cat" in filename:
        return 0
    raise ValueError(f"Unable to infer label from filename: {filename}")


def load_images_from_folder(
    folder: str,
    image_size: Tuple[int, int] = (128, 128),
    limit: int = None,
) -> Tuple[np.ndarray, np.ndarray, List[str]]:
    images = []
    labels = []
    filepaths = []

    for root, _, files in os.walk(folder):
        for filename in sorted(files):
            if limit is not None and len(images) >= limit:
                break
            if not filename.lower().endswith((".jpg", ".jpeg", ".png")):
                continue

            path = os.path.join(root, filename)
            try:
                image = io.imread(path)
            except Exception:
                continue

            if image is None:
                continue

            if image.ndim == 3:
                image = color.rgb2gray(image)

            image = transform.resize(
                image,
                image_size,
                anti_aliasing=True,
                mode="reflect",
            )

            images.append(image.astype(np.float32))
            labels.append(parse_label(filename))
            filepaths.append(path)

        if limit is not None and len(images) >= limit:
            break

    return np.array(images), np.array(labels), filepaths


def extract_hog_features(images: np.ndarray) -> np.ndarray:
    features = []
    for img in images:
        hog_vector = feature.hog(
            img,
            orientations=9,
            pixels_per_cell=(16, 16),
            cells_per_block=(2, 2),
            block_norm="L2-Hys",
            feature_vector=True,
        )
        features.append(hog_vector)
    return np.array(features)


def build_dataset(
    train_folder: str,
    image_size: Tuple[int, int] = (128, 128),
    limit: int = None,
) -> Tuple[np.ndarray, np.ndarray]:
    images, labels, _ = load_images_from_folder(train_folder, image_size, limit)
    X = extract_hog_features(images)
    return X, labels


def train_svm(
    X: np.ndarray,
    y: np.ndarray,
    kernel: str = "linear",
    C: float = 1.0,
    gamma: str = "scale",
    test_size: float = 0.2,
    random_state: int = 42,
) -> Tuple[svm.SVC, StandardScaler, float, str]:
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    X_train, X_val, y_train, y_val = train_test_split(
        X_scaled,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )

    model = svm.SVC(
        kernel=kernel,
        C=C,
        gamma=gamma,
        probability=True,
        random_state=random_state,
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_val)
    accuracy = accuracy_score(y_val, y_pred)
    report = classification_report(y_val, y_pred, target_names=["cat", "dog"])

    return model, scaler, accuracy, report


def save_model(model: svm.SVC, scaler: StandardScaler, output_path: str) -> None:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    joblib.dump({"model": model, "scaler": scaler}, output_path)


def load_model(model_path: str) -> Tuple[svm.SVC, StandardScaler]:
    data = joblib.load(model_path)
    return data["model"], data["scaler"]


def predict_folder(
    model: svm.SVC,
    scaler: StandardScaler,
    folder: str,
    image_size: Tuple[int, int] = (128, 128),
    limit: int = None,
) -> pd.DataFrame:
    images, _, filepaths = load_images_from_folder(folder, image_size, limit)
    features = extract_hog_features(images)
    X_scaled = scaler.transform(features)

    probabilities = model.predict_proba(X_scaled)[:, 1]
    predictions = model.predict(X_scaled)

    results = pd.DataFrame(
        {
            "filename": [os.path.basename(path) for path in filepaths],
            "prediction": predictions,
            "probability_dog": probabilities,
        }
    )
    results["label"] = results["prediction"].map({0: "cat", 1: "dog"})
    return results


def save_predictions(results: pd.DataFrame, output_file: str) -> None:
    os.makedirs(os.path.dirname(output_file), exist_ok=True)
    results.to_csv(output_file, index=False)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Train and use an SVM to classify cats vs dogs images.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )

    parser.add_argument("--train-dir", help="Folder with labeled training images.")
    parser.add_argument("--test-dir", help="Folder with images to classify.")
    parser.add_argument("--model-path", default="models/svm_cats_dogs.joblib", help="Path to save or load the trained model.")
    parser.add_argument("--output-csv", default="predictions/test_predictions.csv", help="CSV output path for test predictions.")
    parser.add_argument("--image-size", type=int, nargs=2, default=[128, 128], help="Resize images to this size.")
    parser.add_argument("--limit", type=int, default=None, help="Limit the number of images loaded for quick experiments.")
    parser.add_argument("--kernel", default="linear", choices=["linear", "rbf"], help="SVM kernel.")
    parser.add_argument("--C", type=float, default=1.0, help="SVM regularization parameter.")
    parser.add_argument("--gamma", default="scale", help="Kernel coefficient for rbf.")
    parser.add_argument("--mode", choices=["train", "predict"], default="train", help="Run training or prediction.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()

    if args.mode == "train":
        if args.train_dir is None:
            raise ValueError("--train-dir is required for training.")

        print("Loading training data...")
        X, y = build_dataset(args.train_dir, tuple(args.image_size), args.limit)
        print(f"Training examples: {len(y)}")

        print("Training SVM model...")
        model, scaler, accuracy, report = train_svm(
            X,
            y,
            kernel=args.kernel,
            C=args.C,
            gamma=args.gamma,
        )

        save_model(model, scaler, args.model_path)
        print(f"Model saved to {args.model_path}")

        print(f"Validation accuracy: {accuracy:.4f}")
        print("Classification report:")
        print(report)

    elif args.mode == "predict":
        if args.test_dir is None:
            raise ValueError("--test-dir is required for prediction.")

        print(f"Loading model from {args.model_path}...")
        model, scaler = load_model(args.model_path)
        results = predict_folder(model, scaler, args.test_dir, tuple(args.image_size), args.limit)
        save_predictions(results, args.output_csv)
        print(f"Saved predictions to {args.output_csv}")
        print(results.head(10).to_string(index=False))


if __name__ == "__main__":
    main()
