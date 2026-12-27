# Segmentazione di immagini e analisi geometrica per la classificazione di lesioni cutanee

> **Image Segmentation and Geometric Analysis for Skin Lesion Classification**
>
> **Tesi di Laurea Triennale in Scienze Matematiche per l'Intelligenza Artificiale** (2023–2026)
> **Sapienza Università di Roma** — Facoltà di Matematica
> **Autrice:** Aurora Di Giovanna · **Relatrice:** Dott.ssa Federica Baccini · **A.A.** 2025/2026

[![GitHub Pages](https://img.shields.io/badge/Website-GitHub%20Pages-0f766e?style=for-the-badge&logo=github)](https://aury15.github.io/Segmentazione-di-immagini-e-analisi-geometrica-per-la-classificazione-di-lesioni-cutanee/)
[![Thesis PDF](https://img.shields.io/badge/Thesis-PDF%20ITA-1d4ed8?style=for-the-badge&logo=readthedocs&logoColor=white)](thesis/Tesi_AuroraDiGiovanna.pdf)
[![Slides Discussione](https://img.shields.io/badge/Slides-Discussione-0284c7?style=for-the-badge&logo=googleslides&logoColor=white)](slides/Presentazione_Discussione.pdf)
[![Slides Proclamazione](https://img.shields.io/badge/Slides-Proclamazione-0d9488?style=for-the-badge&logo=googleslides&logoColor=white)](slides/Presentazione_Proclamazione.pdf)
[![Dataset](https://img.shields.io/badge/Dataset-ISIC%202017-0f766e?style=for-the-badge)](https://challenge.isic-archive.com/landing/2017/)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?style=flat-square&logo=opencv&logoColor=white)
![PyTorch](https://img.shields.io/badge/PyTorch-EE4C2C?style=flat-square&logo=pytorch&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=flat-square&logo=scikitlearn&logoColor=white)
![SciPy](https://img.shields.io/badge/SciPy-8CAAE6?style=flat-square&logo=scipy&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat-square&logo=numpy&logoColor=white)
![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat-square&logo=pandas&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat-square)
![Seaborn](https://img.shields.io/badge/Seaborn-4C72B0?style=flat-square)
![LaTeX](https://img.shields.io/badge/LaTeX-Sapthesis-008080?style=flat-square&logo=latex&logoColor=white)

---

[🇮🇹 Italiano](#-italiano) | [🇬🇧 English](#-english)

---

## 🇮🇹 Italiano

### Panoramica

Questo repository contiene il codice, i dati estratti, i grafici e l'elaborato PDF della tesi di laurea triennale dedicata alla progettazione e validazione di una **pipeline computazionale interpretabile (CAD)** per la diagnosi assistita del melanoma cutaneo sul dataset **ISIC 2017** (2.000 immagini della partizione di training: 1.626 benigne e 374 melanomi).

A differenza dei modelli *deep learning* di tipo *black-box*, la pipeline traduce matematicamente i criteri morfologici e geometrici della **regola clinica ABCD** (in particolare **A — Asimmetria** e **B — Irregolarità del bordo**) in descrittori quantitativi invarianti per rototraslazione, validati statisticamente mediante il **test non parametrico di Mann–Whitney $U$** e utilizzati per addestrare cinque classificatori di Machine Learning in **5-Fold Stratified Cross-Validation** con pesatura asimmetrica delle classi (`Class Weight = {0: 1, 1: 4}`).

### Risultati Principali

#### 1. Segmentazione delle Lesioni
- **SkinMamba** (architettura ibrida CNN + State Space Models + Frequency Boundary Guidance): elevata robustezza rispetto a peli e vignettatura circolare del dermatoscopio (**DSC benchmark ISIC 2017: 87,83%** da Zou et al., 2024).
- **GrabCut** (GMM a 5 componenti + Graph Cut iterativo): **DSC medio 78,5%**, sensibile a peli evidenti e cornici circolari scure.

#### 2. Validazione Statistica delle Feature Geometriche (Mann–Whitney $U$)

| Feature Geometrica | Media | Min | Max | Statistica $U$ | $p$-value | Selezione |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Discostamento Ellittico ($m$)** | 0.067 | 0.011 | 0.375 | 210,074.0 | $1.02 \times 10^{-20}$ | ✅ Selezionata |
| **Irregolarità A ($I_a = P/A$)** | 0.009 | 0.0008 | 0.048 | 372,245.0 | $1.28 \times 10^{-11}$ | ✅ Selezionata |
| **Indice di Asimmetria XOR (%)** | 8.20% | 1.43% | 39.84% | 237,851.0 | $4.86 \times 10^{-11}$ | ✅ Selezionata |
| Irregolarità B ($I_b = P/GD$) | 3.554 | 2.126 | 13.446 | 299,119.0 | 0.6236 | ❌ Scartata |
| Irregolarità C ($I_c$) | 1.261 | 0.022 | 13.164 | 287,043.0 | 0.0910 | ❌ Scartata |
| Irregolarità D ($I_d = GD - SD$) | 279.07 | 2.806 | 3013.05 | 288,121.0 | 0.1134 | ❌ Scartata |

#### 3. Classificazione Binaria (5-Fold Stratified CV, Class Weight 4:1)

| Modello | Precision (Mel.) | Recall (Mel.) | F1 (Mel.) | Accuracy | Macro F1 | ROC-AUC |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| **Logistic Regression** | **31.43%** | 55.09% | **0.400** | 69.00% | **0.5953** | **0.7088** |
| **Decision Tree** | 27.70% | **70.03%** | 0.395 | 59.70% | 0.5455 | 0.6663 |
| **Gradient Boosting** | 29.56% | 53.76% | 0.381 | 67.40% | 0.5794 | 0.6802 |
| **Bagging Classifier** | 29.03% | 31.83% | 0.303 | 72.50% | 0.5659 | 0.6318 |
| **Random Forest** | 30.49% | 29.41% | 0.299 | **74.25%** | 0.5708 | 0.6444 |

---

## 🇬🇧 English

### Overview

This repository hosts the code, extracted morphological datasets, visual results, and thesis PDF for the B.Sc. thesis in **Mathematical Sciences for Artificial Intelligence** at **Sapienza University of Rome**.

The work designs and validates an **interpretable Computer-Aided Diagnosis (CAD) pipeline** for cutaneous melanoma screening on the **ISIC 2017** training set (2,000 dermoscopic images: 1,626 benign lesions and 374 melanomas). Rather than relying on opaque end-to-end black-box classifiers, the pipeline translates the morphological criteria of the clinical **ABCD rule** into rotation- and translation-invariant geometric descriptors:
1. **Least-squares ellipse fitting** and **Elliptic Deviation ($m$)** via RMSRE in polar coordinates.
2. **Border irregularity indices** ($I_a, I_b, I_c, I_d$) following Garnavi et al. (2012).
3. **XOR Asymmetry Index (%)** computed after principal-axis alignment via second-order central moments.
4. **Non-parametric statistical selection** using the two-sided **Mann–Whitney $U$ test** (SciPy).
5. **Leakage-free 5-Fold Stratified Cross-Validation** (`sklearn.pipeline.Pipeline` with `StandardScaler` fit strictly on training folds) with asymmetric class weighting (`4:1`) to prioritize melanoma sensitivity.

### Key Findings
- **Logistic Regression** achieves the highest overall discrimination (**ROC-AUC = 0.7088**, **Macro F1 = 0.5953**, **Accuracy = 69.00%**), showing that smooth linear decision boundaries avoid overfitting on compact 3-feature geometric spaces.
- **Decision Tree** maximizes clinical screening sensitivity (**Recall = 70.03%** on melanoma, minimizing false negatives to 112 out of 374).

---

## Librerie e Strumenti Utilizzati / Tech Stack

| Categoria / Category | Librerie & Strumenti / Libraries & Tools | Ruolo nel Progetto / Role |
| :--- | :--- | :--- |
| **Computer Vision & Segmentazione** | `OpenCV` (`cv2`), `PyTorch` (SkinMamba) | GrabCut, estrazione contorni (`findContours`), fitting ellittico (`fitEllipse`), momenti geometrici, trasformazioni affini e segmentazione deep learning |
| **Calcolo Scientifico & Dati** | `NumPy`, `Pandas` | Elaborazione matriciale, coordinate polari, gestione CSV e merge con Ground Truth ISIC 2017 |
| **Analisi Statistica** | `SciPy` (`scipy.stats.mannwhitneyu`) | Test non parametrico bilaterale di Mann–Whitney $U$ e calcolo $p$-value |
| **Machine Learning** | `scikit-learn` | `Pipeline`, `StandardScaler`, `StratifiedKFold`, Decision Tree, Logistic Regression, Gradient Boosting, Bagging, Random Forest, metriche ROC-AUC |
| **Visualizzazione** | `Matplotlib`, `Seaborn` | Grafici distribuzione classi, istogrammi, boxplot e matrici di confusione |
| **Documentazione & Web** | `LaTeX` (`Sapthesis`), `HTML5 / CSS3 / JS` | Stesura tesi in PDF e sito vetrina bilingue su GitHub Pages |

---

## Struttura del Repository / Repository Structure

```text
.
├── docs/                                # Bilingual (IT/EN) GitHub Pages website
│   ├── index.html
│   ├── styles.css
│   ├── app.js
│   └── assets/                          # Figures and segmentation samples
├── src/
│   ├── 01_segmentation_grabcut.py       # GrabCut segmentation & Dice evaluation
│   ├── 02_extract_features.py           # ABCD geometric feature extraction
│   ├── 03_dataset_analysis.py           # ISIC 2017 class distribution & plots
│   ├── 04_statistical_tests.py          # Mann-Whitney U test & boxplots
│   └── 05_classification.py             # 5-Fold Stratified CV (5 ML models)
├── data/
│   ├── ISIC-2017_Training_Part3_GroundTruth.csv
│   ├── metriche_lesioni_isic2017.csv
│   └── mann_whitney_benigno_vs_melanoma.csv
├── results/
│   └── figures/                         # Histograms, boxplots, confusion matrices
├── slides/
│   ├── Presentazione_Discussione.pdf    # Defense presentation slides (16 slides)
│   └── Presentazione_Proclamazione.pdf  # Graduation ceremony slides (6 slides)
├── thesis/
│   └── Tesi_AuroraDiGiovanna.pdf        # Complete thesis PDF
└── requirements.txt
```

## Avvio Rapido / Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run dataset analysis
python src/03_dataset_analysis.py

# 3. Run Mann-Whitney U statistical tests & boxplots
python src/04_statistical_tests.py

# 4. Run 5-Fold Stratified CV classification pipeline
python src/05_classification.py
```

## Citazione / Citation

```bibtex
@thesis{digiovanna2026segmentazione,
  author      = {Di Giovanna, Aurora},
  title       = {Segmentazione di immagini e analisi geometrica per la classificazione di lesioni cutanee},
  school      = {Sapienza Universit\`a di Roma, Facolt\`a di Matematica},
  type        = {Laurea Triennale in Scienze Matematiche per l'Intelligenza Artificiale},
  year        = {2026},
  note        = {Relatrice: Dott.ssa Federica Baccini}
}
```
