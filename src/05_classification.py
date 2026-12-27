"""
05_classification.py
--------------------
Reproducible 5-Fold Stratified Cross-Validation pipeline comparing five supervised
machine learning classifiers on the three statistically significant geometric
features (m, I_a, Asymmetry_index) with:
  - StandardScaler encapsulated inside sklearn.pipeline.Pipeline (prevents data leakage)
  - Asymmetric class weighting {0: 1, 1: 4} to penalize false negatives on melanoma
  - Per-class, weighted, macro metrics, ROC-AUC, and confusion matrix visualization
"""

import argparse
import os
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
from sklearn.ensemble import BaggingClassifier, GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import StratifiedKFold, cross_val_predict
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier


SELECTED_FEATURES = ["m", "I_a", "Asymmetry_index"]
CLASS_WEIGHT = {0: 1, 1: 4}


def load_data(features_csv: str, gt_csv: str):
    df_feat = pd.read_csv(features_csv)
    df_gt = pd.read_csv(gt_csv)
    df_feat["image_id"] = (
        df_feat["Filename"]
        .str.replace("_segmentation.png", "", regex=False)
        .str.replace(".png", "", regex=False)
    )
    df = pd.merge(df_feat, df_gt, on="image_id", how="inner")
    df = df.dropna(subset=SELECTED_FEATURES + ["melanoma"])
    X = df[SELECTED_FEATURES].values
    y = df["melanoma"].astype(int).values
    return X, y


def get_models():
    return {
        "Decision Tree": DecisionTreeClassifier(class_weight=CLASS_WEIGHT, max_depth=5, random_state=42),
        "Logistic Regression": LogisticRegression(class_weight=CLASS_WEIGHT, max_iter=1000, random_state=42),
        "Gradient Boosting": GradientBoostingClassifier(random_state=42),
        "Bagging Classifier": BaggingClassifier(
            estimator=DecisionTreeClassifier(class_weight=CLASS_WEIGHT, random_state=42),
            n_estimators=50,
            random_state=42,
        ),
        "Random Forest": RandomForestClassifier(
            n_estimators=100, class_weight=CLASS_WEIGHT, random_state=42
        ),
    }


def evaluate_models(X: np.ndarray, y: np.ndarray):
    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)
    sample_weights = np.where(y == 1, CLASS_WEIGHT[1], CLASS_WEIGHT[0])

    summary_rows = []
    cms = {}

    for name, clf in get_models().items():
        pipe = Pipeline([("scaler", StandardScaler()), ("clf", clf)])
        fit_params = {"clf__sample_weight": sample_weights} if name == "Gradient Boosting" else {}

        y_pred = cross_val_predict(pipe, X, y, cv=cv, params=fit_params)
        y_prob = cross_val_predict(pipe, X, y, cv=cv, method="predict_proba", params=fit_params)[:, 1]

        cm = confusion_matrix(y, y_pred)
        cms[name] = cm

        summary_rows.append(
            {
                "Model": name,
                "Precision_Melanoma": precision_score(y, y_pred, pos_label=1),
                "Recall_Melanoma": recall_score(y, y_pred, pos_label=1),
                "F1_Melanoma": f1_score(y, y_pred, pos_label=1),
                "Accuracy": accuracy_score(y, y_pred),
                "Macro_F1": f1_score(y, y_pred, average="macro"),
                "Weighted_F1": f1_score(y, y_pred, average="weighted"),
                "ROC_AUC": roc_auc_score(y, y_prob),
            }
        )

    return pd.DataFrame(summary_rows), cms


def plot_confusion_matrices(cms: dict, out_path: str):
    fig, axes = plt.subplots(2, 3, figsize=(15, 9))
    axes = axes.flatten()
    for ax, (name, cm) in zip(axes, cms.items()):
        sns.heatmap(
            cm,
            annot=True,
            fmt="d",
            cmap="Blues",
            cbar=False,
            xticklabels=["Benigno", "Melanoma"],
            yticklabels=["Benigno", "Melanoma"],
            annot_kws={"size": 13, "weight": "bold"},
            ax=ax,
        )
        ax.set_title(name, fontsize=13, fontweight="bold")
        ax.set_xlabel("Classe Predetta")
        ax.set_ylabel("Classe Reale")

    for ax in axes[len(cms):]:
        ax.axis("off")

    plt.suptitle("Matrici di Confusione — 5-Fold Stratified Cross-Validation", fontsize=15, fontweight="bold")
    plt.tight_layout()
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"Saved confusion matrices to {out_path}")


def main():
    parser = argparse.ArgumentParser(description="5-Fold Stratified CV classification on ISIC 2017.")
    parser.add_argument("--features-csv", default="data/metriche_lesioni_isic2017.csv")
    parser.add_argument("--gt-csv", default="data/ISIC-2017_Training_Part3_GroundTruth.csv")
    parser.add_argument("--out-csv", default="results/classification_results.csv")
    parser.add_argument("--out-cm", default="results/figures/confusion_matrices.png")
    args = parser.parse_args()

    X, y = load_data(args.features_csv, args.gt_csv)
    print(f"Loaded {len(y)} samples (Benign={np.sum(y == 0)}, Melanoma={np.sum(y == 1)})")

    df_res, cms = evaluate_models(X, y)
    print("\n5-Fold Stratified Cross-Validation Results:")
    print(df_res.to_string(index=False))

    os.makedirs(os.path.dirname(args.out_csv) or ".", exist_ok=True)
    df_res.to_csv(args.out_csv, index=False)
    plot_confusion_matrices(cms, args.out_cm)


if __name__ == "__main__":
    main()
