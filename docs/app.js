const TRANSLATIONS = {
  it: {
    "nav.brandSub": "Tesi Triennale",
    "nav.overview": "Sommario",
    "nav.segmentation": "Segmentazione",
    "nav.features": "Analisi Geometrica",
    "nav.classification": "Classificazione",
    "nav.code": "Codice",
    "hero.degree": "Scienze Matematiche per l'Intelligenza Artificiale · 2023–2026",
    "hero.title": "Segmentazione di immagini e analisi geometrica per la classificazione di lesioni cutanee",
    "hero.subtitle": "Una pipeline computazionale trasparente e interpretabile che traduce i criteri morfologici della regola clinica ABCD in descrittori matematici invarianti per il supporto alla diagnosi del melanoma.",
    "hero.authorLabel": "Autrice",
    "hero.supervisorLabel": "Relatrice",
    "hero.facultyLabel": "Facoltà",
    "hero.facultyVal": "Facoltà di Matematica",
    "hero.yearLabel": "Anno Accademico",
    "hero.ctaPdf": "Scarica la Tesi (PDF)",
    "hero.ctaDiscussione": "Slide Discussione",
    "hero.ctaProclamazione": "Slide Proclamazione",
    "hero.ctaGithub": "Repository GitHub",
    "hero.ctaResults": "Esplora i Risultati ↓",
    "kpi.images": "Immagini ISIC 2017 (1.626 Benigne · 374 Melanomi)",
    "kpi.auc": "Miglior ROC-AUC (Regressione Logistica)",
    "kpi.recall": "Massima Recall Melanoma (Decision Tree)",
    "kpi.pvalue": "Significatività Mann–Whitney (m, Ia, Asimmetria)",
    "overview.kicker": "01 · Sommario e Architettura",
    "overview.title": "Pipeline CAD Interpretabile",
    "overview.lead": "Dall'immagine dermoscopica alla decisione clinica spiegabile attraverso quattro stadi matematici verificabili.",
    "pipe.s1Title": "Segmentazione",
    "pipe.s1Desc": "Confronto tra SkinMamba (CNN + State Space Models) e GrabCut (GMM + Graph Cut) rispetto alle maschere Ground Truth ISIC 2017.",
    "pipe.s2Title": "Feature ABCD",
    "pipe.s2Desc": "Estrazione di 6 indici morfologici: discostamento ellittico (m), irregolarità del bordo (Ia–Id) e asimmetria XOR rotocompensata.",
    "pipe.s3Title": "Validazione Statistica",
    "pipe.s3Desc": "Test non parametrico di Mann–Whitney U bilaterale (α = 0.05) per selezionare le sole feature con reale potere discriminante.",
    "pipe.s4Title": "Classificazione",
    "pipe.s4Desc": "5 modelli supervisionati valutati in 5-Fold Stratified CV con StandardScaler in Pipeline e Class Weight 4:1 contro i falsi negativi.",
    "overview.abstractTitle": "Contesto Clinico e Obiettivo",
    "overview.abstractBody": "Il melanoma cutaneo è la forma più aggressiva di neoplasia della pelle, ma se diagnosticato precocemente risulta altamente curabile. Questa tesi traduce i criteri morfologici della regola clinica ABCD in descrittori geometrici compatti, invarianti per rototraslazione e calcolabili in pochi millisecondi. L'approccio supera l'opacità delle reti neurali black-box, rendendo ogni predizione riconducibile a proprietà misurabili del contorno e dell'asimmetria lesionale.",
    "seg.kicker": "02 · Segmentazione delle Lesioni",
    "seg.title": "SkinMamba vs GrabCut su ISIC 2017",
    "seg.lead": "Analisi quantitativa (Dice Similarity Coefficient) e qualitativa in presenza di artefatti dermoscopici quali peli e vignettatura circolare.",
    "seg.skinmambaDesc": "Architettura ibrida encoder–decoder a 5 livelli basata su convoluzioni locali, blocchi Visual State Space (VSSB) a complessità lineare O(N) per le dipendenze a lungo raggio, Scale-Mixed Feed-Forward Layer (SMFFL) e Frequency Boundary Guided Module (FBGM) nel dominio della frequenza.",
    "seg.smP1": "Elevata robustezza rispetto a peli sovrapposti e vignettatura circolare.",
    "seg.smP2": "Non richiede bounding box manuale: elabora l'intero contesto globale.",
    "seg.smP3": "Benchmark ufficiale ISIC 2017: DSC 87,83%, IoU 80,25% (Zou et al., 2024).",
    "seg.grabcutDesc": "Algoritmo iterativo basato su teoria dei grafi (Min-Cut/Max-Flow) e modelli probabilistici del colore GMM a 5 componenti (65 parametri float64 per sfondo e primo piano), inizializzato automaticamente con bounding box al 10% di margine.",
    "seg.gcP1": "Ottime prestazioni su lesioni ben contrastate e prive di artefatti.",
    "seg.gcP2": "Sensibile a peli scuri (interpretati come barriere di contorno) e cornici nere del dermatoscopio.",
    "seg.gcP3": "Conferma l'importanza delle maschere Ground Truth validate per isolare la fase geometrica.",
    "seg.sampleOrig": "Immagine dermoscopica originale RGB (ISIC_0000004)",
    "seg.sampleMask": "Maschera binaria estratta tramite GrabCut automatico",
    "feat.kicker": "03 · Analisi Geometrica e Statistica",
    "feat.title": "Descrittori Morfologici e Test di Mann–Whitney U",
    "feat.lead": "Sei metriche estratte dalle 2.000 maschere di riferimento ISIC 2017 e sottoposte a verifica statistica non parametrica (Benigno vs Melanoma).",
    "feat.f1Name": "Discostamento Ellittico (m)",
    "feat.f1Desc": "RMSRE in coordinate polari tra il contorno reale allineato e l'ellisse fittata ai minimi quadrati.",
    "feat.f2Name": "Indici di Irregolarità (Ia–Id)",
    "feat.f2Desc": "Indici di compattezza e frastagliatura del contorno basati su perimetro P, area A e diametri GD, SD (Garnavi et al.).",
    "feat.f3Name": "Asimmetria XOR (%)",
    "feat.f3Desc": "Rotocompensazione lungo l'asse principale d'inerzia (momenti centrali μ20, μ02, μ11) e differenza logica XOR.",
    "feat.tableCaption": "Sintesi statistica globale (Tab. 3.3) e risultati del test di Mann–Whitney U bilaterale (Tab. 3.4, α = 0.05)",
    "tbl.feature": "Feature Geometrica",
    "tbl.mean": "Media",
    "tbl.ustat": "Statistica U",
    "tbl.status": "Esito",
    "tbl.selected": "Selezionata",
    "tbl.discarded": "Non signif.",
    "tbl.model": "Modello",
    "tbl.class": "Classe",
    "tbl.benign": "Benigno",
    "tbl.avgType": "Tipo Media",
    "tbl.weighted": "Ponderata",
    "fig.dataset": "Distribuzione delle classi cliniche (Nevi 1.372, Melanomi 374, Cheratosi 254) e suddivisione binaria 81,3% vs 18,7%.",
    "fig.hist": "Istogrammi di distribuzione delle 6 feature geometriche condizionati alla diagnosi clinica.",
    "fig.box": "Diagrammi scatola e baffi (boxplot) degli indici geometrici tra lesioni benigne e melanomi.",
    "clf.kicker": "04 · Classificazione Supervisionata",
    "clf.title": "Confronto dei 5 Modelli di Machine Learning",
    "clf.lead": "Validazione in 5-Fold Stratified Cross-Validation sulle 3 feature selezionate (m, Ia, Asymmetry Index) con StandardScaler in Pipeline e Class Weight {0: 1, 1: 4}.",
    "clf.tab1": "Metriche per Classe (Tab. 4.1)",
    "clf.tab2": "Medie Weighted vs Macro (Tab. 4.2)",
    "clf.tab3": "Matrici di Confusione (Fig. 4.1–4.5)",
    "fig.cm": "Matrici di confusione aggregate sulla 5-Fold Stratified Cross-Validation (2.000 campioni): Decision Tree riduce al minimo i falsi negativi (112 FN), mentre Logistic Regression offre il miglior compromesso complessivo (206 TP, 168 FN, 452 FP).",
    "clf.take1Title": "Miglior Compromesso Globale: Regressione Logistica",
    "clf.take1Desc": "Con sole tre feature geometriche (m, Ia, Asymmetry Index), la curvatura liscia della funzione sigmoide con Weighted Binary Cross-Entropy evita l'overfitting dei modelli ad albero, ottenendo il miglior ROC-AUC (0.7088) e il miglior Macro F1 (0.5953).",
    "clf.take2Title": "Massima Sensibilità di Screening: Decision Tree",
    "clf.take2Desc": "L'Albero Decisionale raggiunge una Recall del 70,03% sui melanomi (solo 112 falsi negativi su 374), risultando il modello più prudente in uno scenario clinico di screening preliminare.",
    "code.kicker": "05 · Codice e Riproducibilità",
    "code.title": "Struttura del Repository & Citazione",
    "code.techTitle": "Librerie e Tecnologie Utilizzate",
    "code.modulesTitle": "Moduli Python Organizzati",
    "code.m1": "Segmentazione GrabCut automatica e calcolo Dice Score",
    "code.m2": "Estrazione m, Ia–Id e Asimmetria XOR",
    "code.m3": "Analisi distributiva ISIC 2017 e grafici",
    "code.m4": "Test Mann–Whitney U e boxplot",
    "code.m5": "Pipeline 5-Fold Stratified CV su 5 modelli",
    "code.citeTitle": "Cita questo lavoro (BibTeX)",
    "code.copyBtn": "Copia BibTeX",
    "code.copied": "Copiato!"
  },
  en: {
    "nav.brandSub": "B.Sc. Thesis",
    "nav.overview": "Overview",
    "nav.segmentation": "Segmentation",
    "nav.features": "Geometric Analysis",
    "nav.classification": "Classification",
    "nav.code": "Code",
    "hero.degree": "Mathematical Sciences for Artificial Intelligence · 2023–2026",
    "hero.title": "Image Segmentation and Geometric Analysis for Skin Lesion Classification",
    "hero.subtitle": "A transparent, interpretable Computer-Aided Diagnosis (CAD) pipeline translating the morphological criteria of the clinical ABCD rule into rotation-invariant mathematical descriptors for melanoma screening.",
    "hero.authorLabel": "Author",
    "hero.supervisorLabel": "Supervisor",
    "hero.facultyLabel": "Faculty",
    "hero.facultyVal": "Faculty of Mathematics",
    "hero.yearLabel": "Academic Year",
    "hero.ctaPdf": "Download Thesis (PDF)",
    "hero.ctaDiscussione": "Defense Slides",
    "hero.ctaProclamazione": "Graduation Slides",
    "hero.ctaGithub": "GitHub Repository",
    "hero.ctaResults": "Explore Results ↓",
    "kpi.images": "ISIC 2017 Images (1,626 Benign · 374 Melanoma)",
    "kpi.auc": "Best ROC-AUC (Logistic Regression)",
    "kpi.recall": "Highest Melanoma Recall (Decision Tree)",
    "kpi.pvalue": "Mann–Whitney Significance (m, Ia, Asymmetry)",
    "overview.kicker": "01 · Abstract & Architecture",
    "overview.title": "Interpretable CAD Pipeline",
    "overview.lead": "From dermoscopic RGB image to explainable clinical decision support through four verifiable mathematical stages.",
    "pipe.s1Title": "Segmentation",
    "pipe.s1Desc": "Comparison between SkinMamba (CNN + State Space Models) and GrabCut (GMM + Graph Cut) against ISIC 2017 Ground Truth masks.",
    "pipe.s2Title": "ABCD Features",
    "pipe.s2Desc": "Extraction of 6 morphological indices: elliptic deviation (m), border irregularity (Ia–Id), and rotation-invariant XOR asymmetry.",
    "pipe.s3Title": "Statistical Validation",
    "pipe.s3Desc": "Two-sided non-parametric Mann–Whitney U test (α = 0.05) to retain only statistically discriminative descriptors.",
    "pipe.s4Title": "Classification",
    "pipe.s4Desc": "5 supervised models evaluated via 5-Fold Stratified CV with StandardScaler inside Pipeline and 4:1 Class Weighting.",
    "overview.abstractTitle": "Clinical Motivation & Objective",
    "overview.abstractBody": "Cutaneous melanoma is the deadliest form of skin cancer, yet highly curable when detected early. This thesis formalizes the morphological criteria of the clinical ABCD rule into compact, rotation- and translation-invariant geometric descriptors computable in milliseconds. The approach overcomes the opacity of black-box deep networks, tying every prediction to verifiable properties of lesion border and asymmetry.",
    "seg.kicker": "02 · Skin Lesion Segmentation",
    "seg.title": "SkinMamba vs GrabCut on ISIC 2017",
    "seg.lead": "Quantitative (Dice Similarity Coefficient) and qualitative evaluation under dermoscopic artifacts such as hair and circular vignetting.",
    "seg.skinmambaDesc": "Five-level hybrid encoder–decoder combining local convolutions, linear-complexity O(N) Visual State Space Blocks (VSSB) for long-range dependencies, Scale-Mixed Feed-Forward Layers (SMFFL), and a Frequency Boundary Guided Module (FBGM).",
    "seg.smP1": "Strong robustness to overlying hair and circular dermatoscope vignetting.",
    "seg.smP2": "No bounding box required: processes global semantic context across the whole image.",
    "seg.smP3": "Official ISIC 2017 benchmark: DSC 87.83%, IoU 80.25% (Zou et al., 2024).",
    "seg.grabcutDesc": "Iterative graph-based segmentation (Min-Cut/Max-Flow) with 5-component RGB Gaussian Mixture Models (65 float64 parameters per foreground/background model), initialized automatically via a 10%-margin bounding box.",
    "seg.gcP1": "Solid performance on well-contrasted, artifact-free lesions.",
    "seg.gcP2": "Sensitive to dark hair (mistaken for border barriers) and dark circular vignetting frames.",
    "seg.gcP3": "Confirms the value of dermatologist-validated Ground Truth masks to isolate geometric feature analysis.",
    "seg.sampleOrig": "Original RGB dermoscopic image (ISIC_0000004)",
    "seg.sampleMask": "Binary lesion mask extracted via automatic GrabCut",
    "feat.kicker": "03 · Geometric & Statistical Analysis",
    "feat.title": "Morphological Descriptors & Mann–Whitney U Test",
    "feat.lead": "Six metrics extracted from the 2,000 ISIC 2017 reference masks and validated via non-parametric hypothesis testing (Benign vs. Melanoma).",
    "feat.f1Name": "Elliptic Deviation (m)",
    "feat.f1Desc": "Polar-coordinate RMSRE between the aligned lesion contour and the least-squares fitted ellipse.",
    "feat.f2Name": "Border Irregularity Indices (Ia–Id)",
    "feat.f2Desc": "Compactness and border jaggedness ratios computed from perimeter P, area A, and principal diameters GD, SD (Garnavi et al.).",
    "feat.f3Name": "XOR Asymmetry Index (%)",
    "feat.f3Desc": "Principal inertia axis alignment via 2nd-order central moments (μ20, μ02, μ11) followed by horizontal reflection and XOR difference.",
    "feat.tableCaption": "Global descriptive statistics (Table 3.3) and two-sided Mann–Whitney U test results (Table 3.4, α = 0.05)",
    "tbl.feature": "Geometric Feature",
    "tbl.mean": "Mean",
    "tbl.ustat": "U Statistic",
    "tbl.status": "Status",
    "tbl.selected": "Selected",
    "tbl.discarded": "Not signif.",
    "tbl.model": "Model",
    "tbl.class": "Class",
    "tbl.benign": "Benign",
    "tbl.avgType": "Average",
    "tbl.weighted": "Weighted",
    "fig.dataset": "Clinical class distribution (Nevus 1,372, Melanoma 374, Seborrheic Keratosis 254) and binary split (81.3% vs 18.7%).",
    "fig.hist": "Class-conditioned distribution histograms across all 6 geometric features.",
    "fig.box": "Box-and-whisker plots comparing geometric indices between benign lesions and melanomas.",
    "clf.kicker": "04 · Supervised Classification",
    "clf.title": "Comparison of 5 Machine Learning Classifiers",
    "clf.lead": "Evaluated with 5-Fold Stratified Cross-Validation on the 3 selected features (m, Ia, Asymmetry Index), leakage-free Pipeline scaling, and 4:1 Class Weighting.",
    "clf.tab1": "Per-Class Metrics (Table 4.1)",
    "clf.tab2": "Weighted vs Macro (Table 4.2)",
    "clf.tab3": "Confusion Matrices (Fig. 4.1–4.5)",
    "fig.cm": "Aggregated confusion matrices across 5-Fold Stratified CV (2,000 samples): Decision Tree minimizes false negatives (112 FN), while Logistic Regression delivers the best overall balance (206 TP, 168 FN, 452 FP).",
    "clf.take1Title": "Best Overall Trade-Off: Logistic Regression",
    "clf.take1Desc": "With three compact geometric features (m, Ia, Asymmetry Index), the smooth sigmoid boundary trained with Weighted Binary Cross-Entropy avoids tree-model overfitting, achieving the best ROC-AUC (0.7088) and Macro F1 (0.5953).",
    "clf.take2Title": "Highest Screening Sensitivity: Decision Tree",
    "clf.take2Desc": "The Decision Tree reaches 70.03% recall on melanoma (only 112 false negatives out of 374), making it the most conservative option for preliminary clinical screening.",
    "code.kicker": "05 · Code & Reproducibility",
    "code.title": "Repository Structure & Citation",
    "code.techTitle": "Libraries & Tech Stack",
    "code.modulesTitle": "Clean Python Modules",
    "code.m1": "Automatic GrabCut segmentation & Dice evaluation",
    "code.m2": "Extraction of m, Ia–Id, and XOR Asymmetry",
    "code.m3": "ISIC 2017 class distribution & charts",
    "code.m4": "Mann–Whitney U statistical test & boxplots",
    "code.m5": "Leakage-free 5-Fold Stratified CV across 5 classifiers",
    "code.citeTitle": "Cite this work (BibTeX)",
    "code.copyBtn": "Copy BibTeX",
    "code.copied": "Copied!"
  }
};

let currentLang = "it";

function setLanguage(lang) {
  currentLang = lang;
  document.documentElement.lang = lang;
  document.querySelectorAll("[data-i18n]").forEach((el) => {
    const key = el.getAttribute("data-i18n");
    if (TRANSLATIONS[lang] && TRANSLATIONS[lang][key]) {
      el.textContent = TRANSLATIONS[lang][key];
    }
  });
  document.querySelectorAll(".lang-btn").forEach((btn) => {
    btn.classList.toggle("active", btn.getAttribute("data-lang") === lang);
  });
}

document.querySelectorAll(".lang-btn").forEach((btn) => {
  btn.addEventListener("click", () => setLanguage(btn.getAttribute("data-lang")));
});

// Tabs
document.querySelectorAll(".tab-btn").forEach((btn) => {
  btn.addEventListener("click", () => {
    const target = btn.getAttribute("data-tab");
    document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("active"));
    document.querySelectorAll(".tab-panel").forEach((p) => p.classList.remove("active"));
    btn.classList.add("active");
    document.getElementById(target).classList.add("active");
  });
});

// Lightbox
const lightbox = document.getElementById("lightbox");
const lightboxImg = document.getElementById("lightbox-img");
document.querySelectorAll(".zoomable").forEach((img) => {
  img.addEventListener("click", () => {
    lightboxImg.src = img.src;
    lightboxImg.alt = img.alt;
    lightbox.classList.add("open");
    lightbox.setAttribute("aria-hidden", "false");
  });
});
function closeLightbox() {
  lightbox.classList.remove("open");
  lightbox.setAttribute("aria-hidden", "true");
}
document.getElementById("lightbox-close").addEventListener("click", closeLightbox);
lightbox.addEventListener("click", (e) => { if (e.target === lightbox) closeLightbox(); });
document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeLightbox(); });

// Copy BibTeX
const copyBtn = document.getElementById("copy-bib");
copyBtn.addEventListener("click", async () => {
  const bib = document.getElementById("bibtex-block").textContent;
  try {
    await navigator.clipboard.writeText(bib);
    copyBtn.textContent = TRANSLATIONS[currentLang]["code.copied"];
    setTimeout(() => {
      copyBtn.textContent = TRANSLATIONS[currentLang]["code.copyBtn"];
    }, 1800);
  } catch (_) {}
});
