# Initial MVP Development Assignment: IZI Health

## Project Overview

The initial version of IZI Health is a mobile-responsive healthcare navigation and NCD care support platform for Kigali, Rwanda. The MVP supports facility search, facility profile viewing, basic chatbot-based symptom-to-specialist guidance, and NCD care tracking.

## Development Tools

The selected development tools are appropriate for the assignment requirements:

- Frontend: React.js with Vite
- Backend: Node.js with Express.js
- ML Notebook: Python, Pandas, Scikit-learn, Matplotlib, Seaborn
- API Testing: Postman examples
- Dataset Storage: CSV files
- Version Control: GitHub-ready folder structure

## ML Track: Model Notebook

The notebook is located at:

`notebooks/IZI_Health_ModelNotebook.ipynb`

It contains data visualization, data engineering, model architecture, training, and initial performance evaluation.

## Data Visualization and Data Engineering

The notebook uses the uploaded Kaggle datasets:

1. Disease symptom and patient profile dataset
2. Diabetes prediction dataset
3. Healthcare QA dataset for future chatbot support
4. Heart disease dataset for future NCD expansion

For the current MVP, the main datasets are the disease symptom dataset and diabetes prediction dataset.

The disease symptom dataset is transformed from disease prediction into specialist guidance. This makes the system safer because the chatbot recommends a care direction instead of diagnosing the user.

## Model Architecture

### Model 1: Symptom-to-Specialist Guidance

- Input: fever, cough, fatigue, difficulty breathing, age, gender, blood pressure, cholesterol level, and outcome variable
- Target: recommended specialist
- Preprocessing: one-hot encoding for categorical variables and scaling for numerical variables
- Model: Random Forest Classifier
- Purpose: suggest a care direction such as General Practitioner, Cardiologist, Pulmonologist, Dermatologist, or Endocrinologist/NCD Clinic

### Model 2: Diabetes Risk Prediction

- Input: gender, age, hypertension, heart disease, smoking history, BMI, HbA1c level, and blood glucose level
- Target: diabetes status
- Preprocessing: one-hot encoding and scaling
- Model: Logistic Regression with class balancing
- Purpose: support the NCD care feature by identifying possible diabetes risk patterns

## Initial Performance Metrics

The project reports:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion matrix

The initial results are saved in:

`docs/initial_ml_results.md`

## Deployment Option

The deployment option is a web MVP supported by an API.

### Web MVP Screens

1. Home page
2. Facility search page
3. Facility profile cards
4. Chatbot navigation page
5. NCD care tracker
6. Admin dashboard mockup

### Backend API Endpoints

- `GET /api/facilities`
- `GET /api/facilities/:id`
- `POST /api/chatbot`
- `POST /api/health-logs`

## Rubric Alignment

### 1. Clear understanding of project requirements

The project directly addresses IZI Health's purpose: healthcare navigation, verified facility search, symptom-to-specialist guidance, and NCD care support.

### 2. Development environment setup

The project separates the ML notebook, frontend, backend, API examples, datasets, documentation, and figures. This organization supports efficient development and testing.

### 3. Clear navigation and layout

The MVP layout is simple and logical. Users can move from the home page to facility search, chatbot guidance, NCD tracking, and admin management. The interface is mobile-responsive and designed for effortless interaction.

## Safety Statement

IZI Health does not diagnose, prescribe medication, or replace professional medical care. The model supports navigation by suggesting a specialist or facility direction only.
