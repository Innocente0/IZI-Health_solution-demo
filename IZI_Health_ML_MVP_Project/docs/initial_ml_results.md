# Initial ML Results for IZI Health

## Model 1: Symptom-to-Specialist Guidance
- Dataset: Disease symptom and patient profile dataset
- Input features: symptoms, age, gender, blood pressure, cholesterol, outcome variable
- Target: recommended specialist category created from disease-to-specialist mapping
- Model: Random Forest Classifier
- Accuracy: 0.750
- Weighted Precision: 0.803
- Weighted Recall: 0.750
- Weighted F1-score: 0.750

## Model 2: Diabetes Risk Prediction
- Dataset: Diabetes prediction dataset
- Input features: gender, age, hypertension, heart disease, smoking history, BMI, HbA1c level, blood glucose level
- Target: diabetes status
- Model: Logistic Regression with class balancing
- Accuracy: 0.889
- Precision: 0.426
- Recall: 0.894
- F1-score: 0.577

## Safety Note
These models are for prototype healthcare navigation only. IZI Health does not diagnose illness, prescribe treatment, or replace professional medical care.
