# Data Provenance & Storage Policy

## 1. Raw Data Exclusion Policy
Per course repository hygiene and data governance standards, raw CSV datasets are excluded from version control via `.gitignore` (`data/raw/*.csv`). All modeling scripts and the Streamlit application load the pre-trained serialized artifact (`artifacts/model.joblib`) directly so the repository remains lightweight and reproducible without requiring raw CSV uploads.

## 2. Dataset Sources & Licensing
1. **Airline Passenger Satisfaction Survey (`train.csv` / `test.csv`)**
   * **Source:** Kaggle — *Airline Passenger Satisfaction* (CC0: Public Domain)
   * **Records:** 124,685 flight survey observations (103,904 training; 20,781 holdout test) across 22 operational, digital, and cabin touchpoint features plus binary target (`satisfaction`).
   * **Expected Local Path (for retraining):** `data/raw/train.csv` and `data/raw/test.csv`
2. **Unprompted Public Airline Reviews (`Airline_Reviews.csv`)**
   * **Source:** Kaggle — *Airline Reviews* (CC0: Public Domain)
   * **Records:** Public free-text passenger reviews used for independent NLP triangulation (`src/nlp_triangulation.py`).
   * **Expected Local Path (for retraining):** `data/raw/Airline_Reviews.csv`

## 3. Reproducing Training & Drift Checks Locally
To retrain `artifacts/model.joblib` from scratch or run batch drift audits locally:
1. Place the Kaggle CSV files into `data/raw/`.
2. Run `python src/train_pipeline.py` to regenerate `artifacts/model.joblib`.
3. Run `python src/monitor_drift.py` to evaluate Population Stability Index (PSI) feature drift against baseline distributions.
