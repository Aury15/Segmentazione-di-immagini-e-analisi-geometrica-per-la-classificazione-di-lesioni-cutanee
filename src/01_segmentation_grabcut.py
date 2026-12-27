"""
01_segmentation_grabcut.py
--------------------------
Automatic skin lesion segmentation using GrabCut (Rother, Kolmogorov, Blake, 2004)
initialized with a 10% margin bounding box, plus Dice Similarity Coefficient (DSC)
evaluation against ISIC 2017 Ground Truth masks.
"""

import argparse
import os
import cv2
import numpy as np
import pandas as pd


def segment_grabcut(image_path: str, num_iter: int = 5, margin_ratio: float = 0.10):
    """Run GrabCut initialized with a rectangular bounding box and extract the largest contour."""
    img = cv2.imread(image_path)
    if img is None:
        return None, None, None

    h, w = img.shape[:2]
    margin_w = int(w * margin_ratio)
    margin_h = int(h * margin_ratio)
    rect = (margin_w, margin_h, w - 2 * margin_w, h - 2 * margin_h)

    bgd_model = np.zeros((1, 65), np.float64)
    fgd_model = np.zeros((1, 65), np.float64)
    gc_mask = np.zeros((h, w), np.uint8)

    try:
        cv2.grabCut(img, gc_mask, rect, bgd_model, fgd_model, num_iter, cv2.GC_INIT_WITH_RECT)
        mask_binary = np.where(
            (gc_mask == cv2.GC_FGD) | (gc_mask == cv2.GC_PR_FGD), 255, 0
        ).astype(np.uint8)
    except cv2.error:
        mask_binary = np.zeros((h, w), dtype=np.uint8)

    contours, _ = cv2.findContours(mask_binary, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    mask_final = np.zeros_like(mask_binary)
    cnt_max = None

    if contours:
        cnt_max = max(contours, key=cv2.contourArea)
        cv2.drawContours(mask_final, [cnt_max], -1, 255, -1)

    return img, mask_final, cnt_max


def compute_dice(mask_pred: np.ndarray, mask_gt_path: str):
    """Compute Dice Similarity Coefficient (DSC) between predicted and Ground Truth binary masks."""
    if not os.path.exists(mask_gt_path):
        return None

    gt = cv2.imread(mask_gt_path, cv2.IMREAD_GRAYSCALE)
    if gt is None:
        return None

    gt_resized = cv2.resize(gt, (mask_pred.shape[1], mask_pred.shape[0]))
    _, gt_bin = cv2.threshold(gt_resized, 127, 1, cv2.THRESH_BINARY)
    _, pred_bin = cv2.threshold(mask_pred, 127, 1, cv2.THRESH_BINARY)

    intersection = np.logical_and(gt_bin, pred_bin).sum()
    denom = gt_bin.sum() + pred_bin.sum()
    return 1.0 if denom == 0 else (2.0 * intersection) / denom


def process_folder(img_dir, gt_dir, out_mask_dir, out_contour_dir, out_csv, max_images=None):
    os.makedirs(out_mask_dir, exist_ok=True)
    os.makedirs(out_contour_dir, exist_ok=True)

    files = [
        f for f in os.listdir(img_dir)
        if f.lower().endswith((".jpg", ".png", ".jpeg")) and "superpixel" not in f.lower()
    ]
    if max_images:
        files = files[:max_images]

    results = []
    for i, fname in enumerate(files, 1):
        base = os.path.splitext(fname)[0]
        img_path = os.path.join(img_dir, fname)
        gt_path = os.path.join(gt_dir, f"{base}_segmentation.png")

        orig_img, mask_final, cnt_max = segment_grabcut(img_path)
        if mask_final is None:
            continue

        cv2.imwrite(os.path.join(out_mask_dir, f"{base}_segmentation_grabcut.png"), mask_final)

        contour_img = orig_img.copy()
        if cnt_max is not None:
            cv2.drawContours(contour_img, [cnt_max], -1, (0, 255, 0), 2)
        cv2.imwrite(os.path.join(out_contour_dir, f"{base}_contour_grabcut.png"), contour_img)

        dice = compute_dice(mask_final, gt_path)
        results.append({"image_id": base, "dice_score_grabcut": dice})
        if i % 100 == 0 or i == len(files):
            print(f"[{i}/{len(files)}] Processed {fname}")

    df = pd.DataFrame(results)
    df.to_csv(out_csv, index=False)
    if "dice_score_grabcut" in df.columns and df["dice_score_grabcut"].notna().any():
        print(f"Mean GrabCut Dice Score: {df['dice_score_grabcut'].mean():.4f}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="GrabCut skin lesion segmentation on ISIC 2017.")
    parser.add_argument("--img-dir", required=True, help="Directory with dermoscopic RGB images")
    parser.add_argument("--gt-dir", required=True, help="Directory with ISIC 2017 GT masks")
    parser.add_argument("--out-masks", default="results/grabcut_masks", help="Output binary masks dir")
    parser.add_argument("--out-contours", default="results/grabcut_contours", help="Output contours dir")
    parser.add_argument("--out-csv", default="results/grabcut_metrics.csv", help="Output CSV path")
    parser.add_argument("--limit", type=int, default=None, help="Optional max images to process")
    args = parser.parse_args()

    process_folder(
        args.img_dir, args.gt_dir, args.out_masks, args.out_contours, args.out_csv, args.limit
    )
