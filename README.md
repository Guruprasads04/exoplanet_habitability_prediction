# Exoplanet Habitability Prediction – Project Progress (Up to Milestone-2)

## Purpose of This Document
This README explains **the complete process followed so far**, step-by-step, in the same order as executed in the Jupyter notebooks.  
It is written to help mentors and reviewers **quickly understand what was done, why it was done, and what the current project status is**.

---

## Dataset Used
- Source: Exoplanet habitability dataset
- File: `Exopl-habit.csv`
- Data includes:
  - Planetary parameters (mass, radius, density, orbit, temperature)
  - Stellar parameters (temperature, luminosity, mass, radius)
- Objective: Predict whether an exoplanet is potentially habitable

---

# MILESTONE-1: DATA PREPROCESSING & EXPLORATORY ANALYSIS

## Step 1: Data Loading & Initial Inspection
- Loaded raw dataset into Pandas
- Checked:
  - Shape of the dataset
  - Column names
  - Sample rows
- Removed non-informative identifier column:
  - `Planet_name`

Purpose: Ensure clean schema and remove columns not useful for ML.

---

## Step 2: Missing Value Analysis
- Computed:
  - Null count per column
  - Null percentage per column
- Created:
  - Tabular missing value report
  - Bar chart showing missing values across features

Observation:
- Some columns had very high missing percentages:
  - `Eqilibrium_temp`
  - `Eccentricity`

---

## Step 3: Missing Value Handling Strategy
Different strategies were used based on missing severity:

### a) Low-Missing Numerical Columns
- Filled using **median imputation**
- Reason: Median is robust to outliers

### b) Categorical Columns
- Filled using **mode imputation**
- Standard text cleaning applied (lowercase, strip spaces)

### c) High-Missing Columns (>60%)
- Did NOT blindly drop or fully impute
- Created **missing indicator features**:
  - `EqTemp_missing`
  - `Ecc_missing`
- Applied median imputation only to allow ML models to run

Purpose: Preserve information carried by missingness itself.

---

## Step 4: Inconsistency Handling
- Standardized categorical text:
  - Removed extra spaces
  - Converted text to lowercase
- Ensured uniform formatting across columns

Purpose: Avoid duplicate or inconsistent categorical values.

---

## Step 5: Outlier Detection
- Used **boxplots (4×4 grid)** for numerical features
- Visualized extreme values and skewed distributions

Purpose: Understand data spread before removal.

---

## Step 6: Outlier Handling
- Applied **Interquartile Range (IQR) method**
- Removed extreme values column-wise
- Compared:
  - Row count before outlier removal
  - Row count after outlier removal

Purpose: Reduce noise while preserving valid observations.

---

## Step 7: Encoding
- Applied **One-Hot Encoding** to categorical feature:
  - `st_spectype`
- Avoided dummy variable trap using `drop_first=True`

Purpose: Convert categorical data into ML-readable format.

---

## Step 8: Feature Engineering

### a) Habitability Score Index (HSI)
- Engineered using:
  - Planet radius
  - Equilibrium temperature
  - Orbital period
- Applied safe Min-Max normalization
- Combined using weighted formula

Purpose: Quantify planet-level habitability.

---

### b) Stellar Compatibility Index (SCI)
- Engineered using:
  - Stellar effective temperature
  - Stellar radius
  - Stellar luminosity
- Applied safe Min-Max normalization
- Combined using weighted formula

Purpose: Quantify host-star suitability for life.

---

## Step 9: Habitability Label Creation
- Created binary target variable:
  - `habitable_label`
- Condition:
  - Habitability Score > 0.6
  - Stellar Compatibility Index > 0.6

Purpose: Define supervised learning target.

---

## Step 10: Feature Normalization
- Applied **StandardScaler** to numerical features
- Excluded:
  - Target label
  - Missing indicator columns
  - Engineered habitability indices

Purpose: Ensure stable model training and fair feature scaling.

---

## Step 11: Data Validation & Visualization
- Generated:
  - Correlation heatmap
  - Feature relationship scatter plots (4×4 grid)
  - Habitability score distribution
  - Habitable vs Non-habitable class distribution
  - Stellar compatibility vs habitability score plot

Observation:
- Relationships aligned with planetary physics
- No data leakage or anomalies detected

---

## Step 12: Final Output of Milestone-1
- Saved cleaned dataset as:
-milestone1_final_processed.csv


---

# MILESTONE-2: MACHINE LEARNING MODELING

## Step 13: Dataset Preparation
- Loaded processed dataset
- Defined:
- Features (X)
- Target (y)
- Removed leakage features:
- `habitability_score`
- `stellar_compatibility_index`

---

## Step 14: Train-Test Split
- Split data into:
- 80% Training
- 20% Testing
- Used **stratified split** to preserve class balance

---

## Step 15: Baseline Model
- Trained **Logistic Regression**
- Evaluated using:
- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC

Purpose: Establish baseline performance.

---

## Step 16: Primary Model – Random Forest
- Trained **Random Forest Classifier**
- Used class weighting to handle minor imbalance
- Evaluated using:
- Accuracy
- Precision
- Recall
- F1-score
- ROC-AUC
- Confusion matrix
- Classification report

Result:
- Random Forest significantly outperformed baseline.

---

## Step 17: Model Evaluation & Interpretation
- Plotted:
- Confusion matrix
- ROC curve comparison
- Feature importance plot
- Observed:
- Low false positives and false negatives
- Important features aligned with stellar and planetary physics

---

## Step 18: Model Saving
- Saved trained Random Forest model:
