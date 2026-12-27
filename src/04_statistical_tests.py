"""
04_statistical_tests.py
-----------------------
Performs the non-parametric two-sided Mann-Whitney U test (SciPy) across all
six geometric indices (m, I_a, I_b, I_c, I_d, Asymmetry_index) comparing
Benign vs. Melanoma lesions, and generates boxplots and distribution histograms.
"""

import argparse
import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from scipy.stats import mannwhitneyu


FEATURES = ["m", "I_a", "I_b", "I_c", "I_d", "Asymmetry_index"]
FEATURE_LABELS = {
    "m": "Discostamento Ellittico (m)",
    "I_a": "Irregolarità A (I_a)",
    "I_b": "Irregolarità B (I_b)",
    "I_c": "Irregolarità C (I_c)",
    "I_d": "Irregolarità D (I_d)",
    "Asymmetry_index": "Indice di Asimmetria (%)",
}


def load_merged_dataset(features_csv: str, gt_csv: str) -> pd.DataFrame:
    df_feat = pd.read_csv(features_csv)
    df_gt = pd.read_csv(gt_csv)

    df_feat["image_id"] = (
        df_feat["Filename"]
        .str.replace("_segmentation.png", "", regex=False)
        .str.replace(".png", "", regex=False)
    )
    df = pd.merge(df_feat, df_gt, on="image_id", how="inner")
    df["Classe"] = df["melanoma"].map({1.0: "Melanoma", 0.0: "Benigno"})
    return df


def run_mann_whitney(df: pd.DataFrame, out_csv: str) -> pd.DataFrame:
    rows = []
    for feat in FEATURES:
        benign = df.loc[df["Classe"] == "Benigno", feat].dropna()
        melanoma = df.loc[df["Classe"] == "Melanoma", feat].dropna()
        u_stat, p_val = mannwhitneyu(benign, melanoma, alternative="two-sided")
        rows.append({"Indice": feat, "U_statistic": u_stat, "p_value": p_val})

    res = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(out_csv) or ".", exist_ok=True)
    res.to_csv(out_csv, index=False)
    print("\nMann-Whitney U Test Results (Benigno vs Melanoma):")
    print(res.to_string(index=False))
    return res


def plot_boxplots(df: pd.DataFrame, out_path: str):
    fig, axes = plt.subplots(2, 3, figsize=(15, 9))
    for ax, feat in zip(axes.flatten(), FEATURES):
        benign = df.loc[df["Classe"] == "Benigno", feat].dropna()
        melanoma = df.loc[df["Classe"] == "Melanoma", feat].dropna()
        box = ax.boxplot([benign, melanoma], tick_labels=["Benigno", "Melanoma"], patch_artist=True)
        box["boxes"][0].set_facecolor("#8fd694")
        box["boxes"][1].set_facecolor("#f08080")
        box["medians"][0].set(color="#1b5e20", linewidth=2)
        box["medians"][1].set(color="#8b0000", linewidth=2)
        ax.set_title(FEATURE_LABELS[feat], fontsize=12, fontweight="bold")
        ax.grid(True, linestyle="--", alpha=0.4)

    plt.suptitle("Confronto degli indici geometrici tra lesioni benigne e melanoma", fontsize=15, fontweight="bold")
    plt.tight_layout()
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    plt.savefig(out_path, dpi=300)
    plt.close()
    print(f"Saved boxplots to {out_path}")


def main():
    parser = argparse.ArgumentParser(description="Mann-Whitney U test and boxplots on ISIC 2017 features.")
    parser.add_argument("--features-csv", default="data/metriche_lesioni_isic2017.csv")
    parser.add_argument("--gt-csv", default="data/ISIC-2017_Training_Part3_GroundTruth.csv")
    parser.add_argument("--out-csv", default="data/mann_whitney_benigno_vs_melanoma.csv")
    parser.add_argument("--out-boxplots", default="results/figures/feature_boxplots.png")
    args = parser.parse_args()

    df = load_merged_dataset(args.features_csv, args.gt_csv)
    run_mann_whitney(df, args.out_csv)
    plot_boxplots(df, args.out_boxplots)


if __name__ == "__main__":
    main()
