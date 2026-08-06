# HPLC QC System - AI-Powered Anomaly Detection

## Overview
ML pipeline for detecting equipment faults in HPLC chromatography using global normalization + isolation forest + rule-based diagnosis.

## Key Challenge
Initial model failed due to per-run StandardScaler normalization masking anomalies. Fixed by fitting scaler on normal runs only.

## Performance
- **Validation F1:** 0.87 (Precision: 0.84, Recall: 0.90)
- **Baseline:** Gaussian threshold (F1: 0.61), Isolation Forest (F1: 0.71)

## Try It
https://shreejan-v.github.io/HPLC-qc-system/ — Upload your HPLC data for instant analysis.

## Technical Stack
- Python (scikit-learn, pandas, numpy)
- Jupyter Notebooks for development
- HTML/JS for web deployment
