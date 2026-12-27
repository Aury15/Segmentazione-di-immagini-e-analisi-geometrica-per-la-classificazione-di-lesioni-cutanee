"""
03_dataset_analysis.py
----------------------
Summarizes the ISIC 2017 Training Set class distribution (Nevus, Melanoma,
Seborrheic Keratosis) and generates the binary Benign vs. Melanoma plots.
"""

import argparse
import os
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def main():
    parser = argparse.ArgumentParser(description="Analyze ISIC 2017 Ground Truth distribution.")
    parser.add_argument(
        "--gt-csv",
        default="data/ISIC-2017_Training_Part3_GroundTruth.csv",
        help="Path to ISIC 2017 Ground Truth CSV",
    )
    parser.add_argument(
        "--out-fig",
        default="results/figures/dataset_distribution.png",
        help="Output figure path",
    )
    args = parser.parse_args()

    df_gt = pd.read_csv(args.gt_csv)

    def classify(row):
        if row["melanoma"] == 1.0:
            return "Melanoma (Maligno)"
        if row["seborrheic_keratosis"] == 1.0:
            return "Cheratosi Seborroica (Benigno)"
        return "Nevo (Benigno)"

    df_gt["Category"] = df_gt.apply(classify, axis=1)
    df_gt["Is_Malignant"] = df_gt["melanoma"].map({1.0: "Maligno", 0.0: "Benigno"})

    counts = df_gt["Category"].value_counts()
    malignant_vs_benign = df_gt["Is_Malignant"].value_counts()

    print(f"Total samples: {len(df_gt)}\n")
    print(counts)
    print("\nBinary split:")
    print(malignant_vs_benign)

    sns.set_theme(style="whitegrid")
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))

    sns.countplot(data=df_gt, x="Category", hue="Category", palette="viridis", legend=False, ax=ax1)
    ax1.set_title("Distribuzione delle Classi Cliniche", fontsize=14, fontweight="bold")
    ax1.set_ylabel("Numero di Immagini")
    ax1.set_xlabel("Diagnosi")

    colors = ["#66b3ff", "#ff9999"]
    ax2.pie(
        malignant_vs_benign.values,
        labels=malignant_vs_benign.index,
        autopct="%1.1f%%",
        startangle=140,
        colors=colors,
        explode=(0, 0.08),
        shadow=True,
    )
    ax2.set_title("Malignità vs Benignità", fontsize=14, fontweight="bold")

    plt.tight_layout()
    os.makedirs(os.path.dirname(args.out_fig) or ".", exist_ok=True)
    plt.savefig(args.out_fig, dpi=300)
    plt.close()
    print(f"Saved distribution plot to {args.out_fig}")


if __name__ == "__main__":
    main()
