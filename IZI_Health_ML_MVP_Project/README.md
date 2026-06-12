# IZI Health ML MVP/Solution Demonstration Project

IZI Health is an initial software product MVP for healthcare navigation and NCD care support in Kigali, Rwanda. The system helps users search facilities, view services, receive safe symptom-to-specialist guidance, and record basic NCD care tasks.

Link to the video demo: https://drive.google.com/drive/folders/125yf0YoWKFTPIXqDWYEZfcMSDL3hCxXY?usp=drive_link

## Project Components

```text
IZI_Health_ML_MVP_Project/
├── notebooks/
│   └── IZI_Health_ModelNotebook.ipynb
├── ml/
│   └── train_models.py
├── frontend/
│   └── React/Vite MVP interface
├── backend/
│   └── Express API prototype
├── data/
│   ├── raw/ uploaded Kaggle datasets
│   └── processed/kigali_facilities.csv
├── figures/ generated visualizations and confusion matrices
├── docs/ assignment write-up and ML results
└── api/ Postman/API examples
```

## ML Track Deliverables

### 1. Data Visualization and Data Engineering
The notebook includes:
- Disease and specialist distribution charts
- Diabetes age, BMI, and class distribution charts
- Data cleaning and feature preparation
- Disease-to-specialist mapping for safe healthcare navigation

### 2. Model Architecture
Two initial models are included:

**Model 1: Symptom-to-Specialist Guidance**
- Input: symptoms, age, gender, blood pressure, cholesterol
- Preprocessing: one-hot encoding and scaling
- Model: Random Forest Classifier
- Output: recommended specialist/care direction

**Model 2: Diabetes Risk Prediction**
- Input: gender, age, hypertension, heart disease, smoking history, BMI, HbA1c, glucose
- Preprocessing: one-hot encoding and scaling
- Model: Logistic Regression with class balancing
- Output: diabetes risk class

### 3. Initial Performance Metrics
Run:

```bash
pip install -r requirements.txt
python ml/train_models.py
```

The metrics are saved in:

```text
docs/initial_ml_results.md
```

### 4. Deployment Option
The MVP includes:
- Web interface mockup using React/Vite
- Backend API using Node.js and Express
- API examples for Postman

## Run the Frontend

```bash
cd frontend
npm install
npm run dev
```

## Run the Backend

```bash
cd backend
npm install
npm run dev
```

## API Examples

See:

```text
api/postman_examples.md
```

## Safety Note
IZI Health provides navigation support only. It does not diagnose disease, prescribe medication, or replace licensed healthcare professionals.
