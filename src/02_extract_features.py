"""
02_extract_features.py
----------------------
Extracts geometric and morphological descriptors inspired by the clinical ABCD rule
from binary lesion segmentation masks:
  - m: Elliptic deviation metric (RMSRE between real contour radius and fitted ellipse)
  - I_a, I_b, I_c, I_d: Border irregularity indices (Garnavi et al., 2012)
  - Asymmetry_index (%): Rotation-invariant XOR asymmetry via 2nd-order central moments
"""

import argparse
import glob
import math
import os
import cv2
import numpy as np
import pandas as pd


def calculate_metrics(mask_path: str):
    """Compute geometric descriptors from a binary segmentation mask."""
    mask = cv2.imread(mask_path, cv2.IMREAD_GRAYSCALE)
    if mask is None:
        return None

    _, mask = cv2.threshold(mask, 127, 255, cv2.THRESH_BINARY)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE)
    if not contours:
        return None

    cnt = max(contours, key=cv2.contourArea)
    if len(cnt) < 5:
        return None

    # 1. Least-squares ellipse fitting
    (xc, yc), (d1, d2), angle_deg = cv2.fitEllipse(cnt)
    sd = min(d1, d2)
    gd = max(d1, d2)
    a = gd / 2.0
    b = sd / 2.0

    perimeter = cv2.arcLength(cnt, True)
    area = cv2.contourArea(cnt)
    if area == 0 or sd == 0 or gd == 0:
        return None

    # 2. Border irregularity indices (Garnavi et al., 2012)
    i_a = perimeter / area
    i_b = perimeter / gd
    i_c = perimeter * ((1.0 / sd) - (1.0 / gd))
    i_d = gd - sd

    # 3. Elliptic deviation metric m (RMSRE in polar coordinates)
    pts = cnt.reshape(-1, 2)
    pts_shifted = pts - np.array([xc, yc])

    theta_cv = np.radians(-angle_deg)
    c_rot, s_rot = np.cos(theta_cv), np.sin(theta_cv)
    rot_mat = np.array([[c_rot, -s_rot], [s_rot, c_rot]])
    pts_rotated = np.dot(pts_shifted, rot_mat.T)

    x, y = pts_rotated[:, 0], pts_rotated[:, 1]
    r_i = np.hypot(x, y)
    alpha_i = np.arctan2(y, x)

    r_ell = (a * b) / np.sqrt((a * np.cos(alpha_i)) ** 2 + (b * np.sin(alpha_i)) ** 2)
    valid = r_ell > 0
    m_val = float(np.sqrt(np.mean(((r_i[valid] - r_ell[valid]) / r_ell[valid]) ** 2)))

    # 4. Rotation-invariant asymmetry index via central moments + XOR
    moments = cv2.moments(cnt)
    if moments["m00"] != 0:
        mu20, mu02, mu11 = moments["mu20"], moments["mu02"], moments["mu11"]
        theta_rad = 0.5 * math.atan2(2 * mu11, mu20 - mu02)
        theta_deg_sym = math.degrees(theta_rad)

        h, w = mask.shape
        m_rot = cv2.getRotationMatrix2D((xc, yc), theta_deg_sym, 1.0)
        rotated_mask = cv2.warpAffine(mask, m_rot, (w, h))

        m_flip = np.float32([[-1, 0, 2 * xc], [0, 1, 0]])
        flipped_mask = cv2.warpAffine(rotated_mask, m_flip, (w, h))

        xor_mask = cv2.bitwise_xor(rotated_mask, flipped_mask)
        area_diff = np.count_nonzero(xor_mask) / 2.0
        area_tot = np.count_nonzero(mask)
        asymmetry = (area_diff / area_tot) * 100.0 if area_tot > 0 else None
    else:
        asymmetry = None

    return {
        "Filename": os.path.basename(mask_path),
        "m": m_val,
        "I_a": i_a,
        "I_b": i_b,
        "I_c": i_c,
        "I_d": i_d,
        "Asymmetry_index": asymmetry,
    }


def main():
    parser = argparse.ArgumentParser(description="Extract ABCD geometric features from binary masks.")
    parser.add_argument("--mask-dir", required=True, help="Folder containing binary PNG masks")
    parser.add_argument("--out-csv", default="data/metriche_lesioni_isic2017.csv", help="Output CSV")
    args = parser.parse_args()

    image_paths = sorted(glob.glob(os.path.join(args.mask_dir, "*.png")))
    print(f"Found {len(image_paths)} masks. Extracting geometric features...")

    results = []
    for idx, path in enumerate(image_paths, 1):
        res = calculate_metrics(path)
        if res:
            results.append(res)
        if idx % 200 == 0 or idx == len(image_paths):
            print(f"Processed {idx}/{len(image_paths)}")

    df = pd.DataFrame(results)
    os.makedirs(os.path.dirname(args.out_csv) or ".", exist_ok=True)
    df.to_csv(args.out_csv, index=False)
    print(f"Saved {len(df)} feature rows to {args.out_csv}")


if __name__ == "__main__":
    main()
