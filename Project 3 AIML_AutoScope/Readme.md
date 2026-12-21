# AutoScope: Mapping the UK Used Car Market Using Clustering and Dimensionality Reduction

## Project Overview

AutoScope is a machine learning project that analyses the UK used-car market using regression, clustering, and dimensionality reduction techniques.
## Application Screenshots

### 1. AutoScope Welcome Page

![AutoScope Welcome Page](Assets/screen1.png)

### 2. AutoScope Prediction Dashboard

![AutoScope Prediction Dashboard](Assets/screen2.png)

The project focuses on three main tasks:

- **Price Prediction:** Predicting used-car prices using machine learning regression models.
- **Market Segmentation:** Grouping vehicles with similar characteristics using clustering algorithms.
- **Data Visualisation:** Exploring vehicle market segments using PCA and t-SNE.

An interactive Streamlit application allows users to enter vehicle details, estimate prices, view assigned market segments, and explore clustering visualisations.

## Project Objectives

- Analyse the UK used-car market.
- Perform data cleaning and exploratory data analysis.
- Build and compare regression models for price prediction.
- Explain model predictions using SHAP.
- Reduce feature dimensionality using PCA.
- Implement K-Means, Hierarchical Clustering, and DBSCAN.
- Identify and interpret used-car market segments.
- Build an interactive Streamlit application.

## Dataset

The project combines 11 used-car datasets containing listings from different vehicle brands.

| Description | Records |
|---|---:|
| Original combined dataset | 108,540 |
| Duplicate records removed | 2,273 |
| Final cleaned dataset | 106,264 |

The final dataset contains the following features:

`model`, `year`, `price`, `transmission`, `mileage`, `fuelType`, `tax`, `mpg`, `engineSize`, `brand`.

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- XGBoost
- SHAP
- PCA
- t-SNE
- Plotly
- Streamlit
- Joblib
- Jupyter Notebook

## Project Workflow

### 1. Data Loading and Cleaning

- Combined 11 datasets.
- Removed duplicate records.
- Handled missing values.
- Removed invalid manufacturing years.
- Imputed missing numerical values.
- Generated the final cleaned dataset.

### 2. Exploratory Data Analysis

Performed univariate, bivariate, and multivariate analysis to understand:

- Vehicle price distribution.
- Brand and model distribution.
- Transmission and fuel-type distribution.
- Mileage and engine-size patterns.
- Relationships between vehicle characteristics and price.

### 3. Regression Modelling

Three regression algorithms were developed and compared:

- Decision Tree Regressor
- Random Forest Regressor
- XGBoost Regressor

The baseline Random Forest model achieved the best overall test performance.

### Regression Results

| Model | Test R² | Test MAE | Test RMSE |
|---|---:|---:|---:|
| Decision Tree | 0.9386 | £1,422.15 | £2,448.26 |
| Random Forest | 0.9640 | £1,166.96 | £1,872.79 |
| XGBoost | 0.9575 | £1,339.11 | £2,036.86 |

**Selected model:** Random Forest Regressor.

### 4. Model Explainability

SHAP was used to understand the influence of vehicle characteristics on Random Forest predictions.

Important features included:

- Transmission
- Manufacturing year
- Engine size
- Mileage
- MPG

The global SHAP analysis used a sample of 20 test records.

### 5. Dimensionality Reduction

PCA was applied to the processed clustering features.

- Original dimensions: 25
- Selected principal components: 9
- Cumulative explained variance: 90.01%

t-SNE was also used to visualise the data in two dimensions.

### 6. Clustering

Three clustering algorithms were implemented:

- K-Means
- Agglomerative Hierarchical Clustering
- DBSCAN

### Clustering Evaluation

All three algorithms were compared using the same 5,000-record sample.

| Algorithm | Silhouette Score |
|---|---:|
| K-Means | 0.2599 |
| Hierarchical | 0.2443 |
| DBSCAN | 0.1322 |

The DBSCAN score excludes noise observations.

K-Means was selected for the final market segmentation with four clusters.

### 7. Final Market Segments

| Cluster | Segment Name | Number of Cars | Median Price |
|---|---|---:|---:|
| 0 | Modern Mid-Range Cars | 41,408 | £13,000 |
| 1 | Older High-Mileage Cars | 9,786 | £10,339 |
| 2 | Fuel-Efficient Affordable Cars | 24,780 | £10,398 |
| 3 | Premium-Priced Modern Cars | 30,290 | £24,750 |

## Streamlit Application

The application provides the following features:

### Price Prediction

Users can enter:

- Brand and model
- Manufacturing year
- Mileage
- Transmission
- Fuel type
- Road tax
- MPG
- Engine size

The application predicts the estimated used-car price using the trained Random Forest model.

### Market Segment Prediction

The application assigns the entered vehicle to one of the four K-Means market segments and displays the corresponding segment profile.

### Interactive Clustering Visualisation

Users can select:

- PCA or t-SNE.
- K-Means, Hierarchical, or DBSCAN.

The application displays interactive scatter plots using Plotly.

## Project Structure

The following is a suggested representation of the project structure. Adjust filenames to match the actual files in your repository.

```text
AutoScope/
│
├── Data/
│   └── cleaned_cars.csv
│
├── Notebooks/
│   ├── Data_Preprocessing.ipynb
│   ├── EDA.ipynb
│   └── Machine_Learning.ipynb
│
├── app.py
├── autoscope_artifacts.pkl
├── README.md
└── requirements.txt
```

The `autoscope_artifacts.pkl` file contains the trained regression model, preprocessing pipelines, PCA model, K-Means model, segment profiles, and visualisation data.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/ShubhSaini/AI_ML-Projects.git
```

### 2. Navigate to the Project Directory

```bash
cd "Project 3 AIML_AutoScope"
```

### 3. Create a Virtual Environment (Optional)

```bash
python -m venv venv
```

Activate the environment:

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install Dependencies

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

Otherwise, install the required packages:

```bash
pip install pandas numpy matplotlib seaborn scikit-learn xgboost shap streamlit plotly joblib
```

### 5. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your browser.

## Model Artifacts

The application loads the saved model artifacts from:

```text
autoscope_artifacts.pkl
```

Ensure this file is present in the same project directory as `app.py`.

The artifact file is required to run the application without retraining the models.

## Key Findings

- The Random Forest model achieved a test R² score of 0.9640.
- Engine size and manufacturing year showed positive relationships with vehicle price.
- Mileage showed a negative relationship with vehicle price.
- PCA reduced the clustering feature space from 25 to nine dimensions while retaining 90.01% of the variance.
- K-Means achieved the highest silhouette score in the consistent clustering comparison.
- Four market segments were identified based on vehicle characteristics.

## Limitations

- The analysis is based on historical used-car listing data.
- SHAP global analysis used a sample of 20 test records.
- Clustering scores indicate moderate separation between groups.
- Hierarchical Clustering and DBSCAN were evaluated using samples due to computational requirements.
- Predicted prices are estimates and may differ from current market prices.

## Future Scope

- Incorporate updated used-car market data.
- Evaluate predictions against more recent listings.
- Explore additional clustering approaches.
- Expand the Streamlit application with further market analysis features.
- Deploy the application online.

## Author

**Shubham Saini**

GitHub: [ShubhSaini](https://github.com/ShubhSaini)

---

*AutoScope — Exploring the UK Used Car Market Through Machine Learning.*
