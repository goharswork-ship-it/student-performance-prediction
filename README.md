# AI-Based Student Pass/Fail Predictor

This machine learning project predicts whether a student is likely to pass or fail based on academic and personal study-related features.

## Project Goal

The goal of this project is to build a classification-based machine learning application and deploy it as an interactive web app.

## Dataset

Student Performance Dataset

Features used:
- Gender
- Age
- Study hours per week
- Attendance rate
- Parent education
- Internet access
- Extracurricular activities
- Previous score

Target:
- Passed

## Machine Learning Workflow

- Loaded and explored dataset
- Removed unnecessary columns
- Handled missing values in parent education
- Encoded categorical features
- Split data into training and testing sets
- Trained multiple classification models
- Compared model performance
- Selected best model
- Built Streamlit app for deployment

## Models Compared

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier
- KNN Classifier
- SVM Classifier

## Best Model

SVM Classifier

Performance:
- Accuracy: 0.86
- F1 Score: 0.90

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- Git
- GitHub

## How to Run Locally

Install dependencies:

```bash
pip install -r requirements.txt