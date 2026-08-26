# Machine Learning–Data Driven Analysis for Non-Alcoholic Fatty Liver Disease

## 📌 Project Overview

This project presents a machine learning-based, data-driven approach for analysing **Non-Alcoholic Fatty Liver Disease (NAFLD)** and its progressive conditions, particularly **Non-Alcoholic Fatty Liver (NAFL), Non-Alcoholic Steatohepatitis (NASH), and liver fibrosis**.

The study explores clinical, metabolic, and liver-related parameters to identify patterns associated with disease progression. Multiple supervised machine learning algorithms were implemented and compared to evaluate their ability to classify NAFL vs NASH and predict different stages of liver fibrosis.

The overall workflow includes data preprocessing, missing-value handling, outlier treatment, feature transformation, feature engineering, exploratory data analysis, feature selection, model training, and performance evaluation.

---

## 🎯 Objectives

The main objectives of this project are:

* To investigate relationships between liver biomarkers and metabolic parameters associated with NAFLD.
* To preprocess and analyse a publicly available clinical dataset.
* To develop multiple supervised machine learning models for disease classification.
* To identify important clinical and metabolic features associated with disease progression.
* To classify patients into **NAFL and NASH** categories.
* To predict different **stages of liver fibrosis**.
* To compare machine learning models using standard classification metrics.

---

## 📊 Dataset

The dataset used in this study contains:

* **602 patient records**
* **62 features/columns**
* Metabolic parameters
* Liver-related biomarkers
* Clinical characteristics
* NASH/NAFL classification
* Fibrosis-stage information

The dataset was obtained from a publicly available Kaggle source.

### Major feature categories

**Metabolic features**

* BMI
* Waist circumference
* Hip circumference
* Glucose
* Insulin
* HOMA
* Triglycerides
* HDL
* LDL
* Cholesterol
* Diabetes Mellitus
* Hypertension
* Metabolic Syndrome

**Liver-related features**

* ALT
* AST
* GGT
* ALP
* LDH
* Albumin
* Total Bilirubin
* Platelet count

**Derived features**

* AST/ALT ratio
* APRI
* FIB-4
* Metabolic Risk Score

---

## 🔬 Methodology

The project follows the following machine learning workflow:

```text
Dataset Acquisition
        ↓
Data Cleaning
        ↓
Missing Value Handling
        ↓
Outlier Treatment
        ↓
Data Transformation & Scaling
        ↓
Feature Engineering
        ↓
Correlation Analysis
        ↓
Exploratory Data Analysis
        ↓
Feature Selection
        ↓
Label Encoding
        ↓
Train-Test Split
        ↓
Machine Learning Models
        ↓
Performance Evaluation
        ↓
Model Comparison
```

---

## 🧹 Data Preprocessing

Several preprocessing techniques were applied before model development.

### Missing Values

Missing observations were handled using **iterative imputation**.

### Outlier Treatment

The **Interquartile Range (IQR)** method was used to identify and treat extreme observations.

### Data Transformation

For features with skewed distributions, **log1p transformation** was applied where appropriate.

### Feature Scaling

Numerical variables were standardized using **StandardScaler**, bringing features to a comparable scale.

---

## 🧬 Feature Engineering

Feature engineering was performed to derive clinically relevant variables and investigate relationships between metabolic and liver-related characteristics.

The analysis included:

* Spearman correlation analysis
* AST/ALT ratio
* APRI
* FIB-4
* Metabolic Risk Score
* Relationships between metabolic features and fibrosis
* Relationships between metabolic features and NAFL/NASH classification

The analysis indicated associations between several metabolic and liver markers and disease severity.

---

## 🤖 Machine Learning Models

Six supervised machine learning algorithms were implemented and compared:

### 1. Logistic Regression

Used as a baseline classification model for distinguishing between NAFL and NASH and for evaluating relationships between input variables and classification outcomes.

### 2. Random Forest

An ensemble tree-based approach used to model nonlinear relationships between clinical/metabolic variables and disease outcomes.

### 3. Gaussian Naive Bayes

A probabilistic classification method based on Bayes' theorem and Gaussian feature distributions.

### 4. XGBoost

A gradient boosting-based ensemble method used to model complex nonlinear relationships and improve predictive performance.

### 5. K-Nearest Neighbours (KNN)

A distance-based classification method that predicts class membership using neighbouring observations.

### 6. Support Vector Machine (SVM)

A supervised learning method that identifies a decision boundary capable of separating different classes in the feature space.

---

## 🧪 Prediction Tasks

Two major prediction/classification tasks were investigated:

### NAFL vs NASH

The models were used to differentiate patients classified as:

* NAFL
* NASH

### Fibrosis Classification

Machine learning models were also evaluated for classification of different fibrosis stages.

---

## 📈 Model Evaluation

The performance of the machine learning models was evaluated using:

* **Accuracy**
* **Precision**
* **Recall**
* **F1-score**

The models were compared to determine their relative effectiveness for NAFL/NASH classification and fibrosis-stage prediction.

---

## 📊 Exploratory Data Analysis

Exploratory analysis was performed to investigate:

* Distribution of liver biomarkers
* Distribution of metabolic features
* Relationships between metabolic and liver markers
* Correlation with fibrosis stages
* Relationship between metabolic risk score and disease severity
* Differences between NAFL and NASH groups

Particular attention was given to variables such as **AST, ALT, GGT, HOMA, insulin, C-peptide, platelet count, albumin, FIB-4, and APRI**.

---

## 🛠️ Technologies Used

* **Python**
* **Pandas**
* **NumPy**
* **Scikit-learn**
* **XGBoost**
* **Matplotlib**
* **Seaborn**
* **Jupyter Notebook**

---

## 📁 Project Structure

```text
NAFLD-ML-Analysis/
│
├── README.md
│
├── data/
│   └── dataset.csv
│
├── notebooks/
│   └── NAFLD_ML_Analysis.ipynb
│
├── src/
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── modelling.py
│   └── evaluation.py
│
├── figures/
│   ├── correlation_analysis.png
│   ├── liver_marker_distribution.png
│   ├── metabolic_feature_distribution.png
│   └── model_comparison.png
│
└── report/
    └── project_report.pdf
```

---

## 🚀 How to Run

### 1. Clone the repository

```bash
git clone https://github.com/your-username/NAFLD-ML-Analysis.git
cd NAFLD-ML-Analysis
```

### 2. Install the required libraries

```bash
pip install pandas numpy scikit-learn xgboost matplotlib seaborn jupyter
```

### 3. Launch Jupyter Notebook

```bash
jupyter notebook
```

Open the project notebook and execute the cells sequentially.

---

## 🔍 Key Findings

The analysis demonstrated that machine learning can be used to investigate relationships between clinical, metabolic, and liver-related variables in NAFLD.

Important variables investigated in relation to disease progression included:

* AST
* ALT
* GGT
* HOMA
* Insulin
* C-peptide
* Platelet count
* Albumin
* AST/ALT ratio
* APRI
* FIB-4
* Metabolic Risk Score

Ensemble-based models, particularly **Random Forest and XGBoost**, were investigated for their ability to capture nonlinear relationships within the clinical dataset.

---

## ⚠️ Limitations

* The dataset contains a relatively limited number of patient records.
* The analysis is based on a publicly available dataset.
* Model performance depends on the quality and representativeness of the available clinical data.
* The developed models are intended for research and analytical purposes and should not be considered a substitute for clinical diagnosis.
* External validation using independent clinical cohorts would be required before clinical application.

---

## 🔮 Future Scope

Future work could include:

* Validation using larger and independent clinical datasets.
* Integration of additional clinical and molecular features.
* Application of advanced ensemble and deep learning approaches.
* Hyperparameter optimization.
* External validation of the developed models.
* Development of an interpretable clinical decision-support system.
* Integration of non-invasive biomarkers for improved fibrosis assessment.

---

## 👩‍🔬 Author

**Jitika Gupta**
M.Tech – Industrial Biotechnology
Delhi Technological University (DTU)

### Supervisor

**Prof. Yasha Hasija**
Department of Biotechnology
Delhi Technological University

---

## 📜 Disclaimer

This project is intended for **academic and research purposes**. The machine learning models presented in this repository are not intended to replace professional medical diagnosis or clinical decision-making.
