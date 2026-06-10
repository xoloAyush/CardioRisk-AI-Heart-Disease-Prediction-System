# CardioRisk AI - Heart Disease Prediction System

## Overview

CardioRisk AI is a Machine Learning-powered web application that predicts the likelihood of heart disease based on patient medical information. The project combines data preprocessing, model training, evaluation, and deployment through an interactive Streamlit interface.

## Problem Statement

Heart disease is one of the leading causes of death worldwide. Early prediction can help patients seek medical attention and adopt preventive measures. This project aims to assist in risk assessment using machine learning techniques.

### Dataset Features

The dataset contains patient health information used to predict the risk of heart disease. The features include:

* **Age** – Age of the patient.
* **Sex** – Gender of the patient.
* **Chest Pain Type** – Type of chest pain experienced.
* **Resting Blood Pressure** – Blood pressure measured while resting.
* **Cholesterol** – Cholesterol level in the blood.
* **Fasting Blood Sugar** – Whether fasting blood sugar is above 120 mg/dL.
* **Resting ECG** – Results of the resting ECG test.
* **Maximum Heart Rate** – Highest heart rate achieved during exercise.
* **Exercise-Induced Angina** – Whether chest pain occurs during exercise.
* **Oldpeak** – ST depression caused by exercise compared to rest.
* **ST Slope** – Slope of the ST segment during peak exercise.
* **Heart Disease** – Target variable showing the presence (1) or absence (0) of heart disease.

## Data Preprocessing

The following preprocessing steps were performed:

* Data exploration and analysis
* One-hot encoding of categorical features
* Feature scaling using StandardScaler
* Feature-target separation
* Train-test split using stratified sampling

## Machine Learning Models Evaluated

Multiple machine learning algorithms were trained and compared:

* Logistic Regression
* Gaussian Naive Bayes
* Decision Tree Classifier
* Support Vector Machine (SVM)
* K-Nearest Neighbors (KNN)

## Final Model

After evaluation, the K-Nearest Neighbors (KNN) model was selected and saved for deployment.

Saved artifacts:

* KNN_heart.pkl
* scaler.pkl
* columns.pkl

## Web Application

A Streamlit-based web application was developed to allow users to:

* Enter patient health information
* Perform real-time heart disease prediction
* View prediction results instantly
* Display processed input data

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-learn
* Joblib
* Streamlit
* Jupyter Notebook

## Project Structure

```text
├── app.py
├── ml_01_heart.ipynb
├── heart.csv
├── KNN_heart.pkl
├── scaler.pkl
├── columns.pkl
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/xoloAyush/CardioRisk-AI-Heart-Disease-Prediction-System.git
cd CardioRisk-AI-Heart-Disease-Prediction-System
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## Learning Outcomes

Through this project, I learned:

* Data preprocessing and feature engineering
* Handling categorical and numerical data
* Model training and evaluation
* Comparing multiple machine learning algorithms
* Model serialization using Joblib
* Building interactive ML applications using Streamlit
* Deploying machine learning models

## Future Enhancements

* Hyperparameter tuning for improved accuracy
* Model explainability using SHAP
* Probability-based predictions
* Enhanced UI/UX design
