# Planetary Defense Analytics
![Planetary Defense Analytics Homepage](assets/homepage.png)
## Project Overview

Planetary Defense Analytics is a Machine Learning project focused on analysing asteroid characteristics and predicting two important attributes:

1. **Potentially Hazardous Asteroid (PHA) Classification:** Predict whether an asteroid is potentially hazardous (Yes/No).
2. **Asteroid Diameter Prediction:** Estimate the diameter of an asteroid in kilometres using its physical and orbital characteristics.

The project uses NASA's Small-Body Database dataset and follows a complete Machine Learning workflow, including data cleaning, exploratory data analysis, feature engineering, model development, hyperparameter tuning, evaluation, and deployment through Streamlit.

## Project Objectives

- Explore and understand asteroid physical and orbital characteristics.
- Identify patterns associated with potentially hazardous asteroids.
- Develop classification models to predict PHA status.
- Develop regression models to estimate asteroid diameter.
- Compare multiple Machine Learning algorithms.
- Apply SMOTE to address class imbalance in classification.
- Use GridSearchCV for hyperparameter tuning.
- Deploy the trained models through an interactive Streamlit application.

## Dataset

**Dataset:** `pha_dataset.csv`  
**Source:** NASA Small-Body Database

The original dataset contains approximately 958,524 asteroid records and 45 columns.

Important attributes include:

- Absolute Magnitude (H)
- Albedo
- Orbital Eccentricity
- Semi-major Axis
- Perihelion Distance
- Orbital Inclination
- Orbital Period
- Minimum Orbit Intersection Distance (MOID)
- Asteroid Diameter
- Potentially Hazardous Asteroid (PHA) status

Data preparation involved:
- Handling missing values.
- Identifying duplicate records.
- Examining outliers and unusual astronomical observations.
- Removing identifiers and redundant features.
- Engineering sine and cosine transformations for circular orbital angles.

## Machine Learning Tasks

### 1. PHA Classification

**Target variable:** `pha`

The classification model predicts whether an asteroid is potentially hazardous.

**Algorithms evaluated:**
- Logistic Regression
- Random Forest Classifier
- HistGradientBoosting Classifier

**Techniques used:**
- Stratified train-test split
- Median imputation
- Feature scaling
- SMOTE for handling class imbalance
- GridSearchCV for hyperparameter tuning
- Average Precision for model comparison

**Selected Model: HistGradientBoosting Classifier**

| Evaluation Metric | Test Result |
|---|---:|
| Accuracy | 99.76% |
| Precision | 47.66% |
| Recall | 88.62% |
| F1-score | 61.98% |
| ROC-AUC | 99.91% |
| Average Precision | 70.31% |

Recall was given particular importance because failing to identify a potentially hazardous asteroid is a significant classification error.

### 2. Asteroid Diameter Regression

**Target variable:** `diameter`

The regression model estimates asteroid diameter in kilometres.

**Algorithms evaluated:**
- Linear Regression
- Random Forest Regressor
- HistGradientBoosting Regressor

**Techniques used:**
- Train-test split
- Median imputation
- Feature scaling
- GridSearchCV for hyperparameter tuning
- Evaluation using MAE, RMSE, and R²

**Selected Model: Random Forest Regressor**

| Evaluation Metric | Result |
|---|---:|
| Train R² | 98.45% |
| Test R² | 93.00% |
| Test MAE | 0.434 km |
| Test RMSE | 2.657 km |

The Random Forest Regressor achieved the best overall regression performance among the evaluated models.

## Streamlit Application

The project includes an interactive Streamlit application that allows users to perform two types of predictions:

- **PHA Classification:** Predicts whether an asteroid is potentially hazardous.
- **Diameter Prediction:** Estimates asteroid diameter in kilometres.

Users can enter asteroid physical and orbital characteristics and obtain predictions using the trained Machine Learning models.

## Project Structure

```text
Project_2 - Planetary Defense Analytics/
│
├── Code/
│   ├── Notebook.ipynb
│   ├── planet_app.py
│   └── models/
│       ├── best_pha_classifier.joblib
│       └── best_diameter_regressor.joblib
│
├── Data/
│   └── pha_dataset.csv
│
├── assets/
│   ├── homepage
│   └── img2
│
├── .streamlit/
│   └── config.toml
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation and Execution

### 1. Clone the repository

```bash
git clone <https://github.com/ShubhSaini/AI_ML-Projects/tree/main>
cd "Project_2 - Planetary Defense Analytics"
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the Streamlit application

From the main project directory:

```bash
streamlit run Code/planet_app.py
```

## Model Limitations

- The PHA dataset is highly imbalanced, with potentially hazardous asteroids representing a very small proportion of the observations.
- Absolute Magnitude (H) is included as a classification feature, although it is also involved in the criteria used to determine PHA status. This creates a potential target-leakage limitation.
- The PHA classifier is an educational Machine Learning model and is not an operational asteroid-impact warning system.
- Diameter predictions are estimates and depend on the quality and availability of input features.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Imbalanced-learn
- Joblib
- Streamlit

## Disclaimer

This project is developed for educational and Machine Learning practice purposes. Its predictions should not be used for operational asteroid hazard assessment or scientific decision-making.
