import zipfile
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, classification_report, ConfusionMatrixDisplay
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / 'data' / 'raw'
FIG = ROOT / 'figures'
DOCS = ROOT / 'docs'
FIG.mkdir(exist_ok=True); DOCS.mkdir(exist_ok=True)

def unzip_csv(zip_name, csv_name):
    with zipfile.ZipFile(RAW / zip_name) as z:
        with z.open(csv_name) as f:
            return pd.read_csv(f)

def map_specialist(disease):
    d = str(disease).lower()
    if any(x in d for x in ['diabetes', 'hypoglycemia', 'hyperglycemia']): return 'Endocrinologist/NCD Clinic'
    if any(x in d for x in ['hypertension', 'heart', 'angina', 'stroke']): return 'Cardiologist'
    if any(x in d for x in ['asthma', 'bronchitis', 'pneumonia', 'tuberculosis']): return 'Pulmonologist'
    if any(x in d for x in ['pregnancy', 'pcos', 'menstrual']): return 'Gynecologist'
    if any(x in d for x in ['skin', 'eczema', 'psoriasis', 'acne']): return 'Dermatologist'
    if any(x in d for x in ['anxiety', 'depression', 'panic']): return 'Mental Health Specialist'
    return 'General Practitioner'

# Model 1: Symptom + patient profile -> specialist guidance
symptom_df = unzip_csv('disease symptom and patient profile.zip', 'Disease_symptom_and_patient_profile_dataset.csv')
symptom_df['Recommended Specialist'] = symptom_df['Disease'].apply(map_specialist)
plt.figure(figsize=(8,4)); symptom_df['Recommended Specialist'].value_counts().plot(kind='bar'); plt.title('Recommended Specialist Distribution'); plt.tight_layout(); plt.savefig(FIG/'specialist_distribution.png'); plt.close()
plt.figure(figsize=(8,4)); symptom_df['Disease'].value_counts().head(10).plot(kind='bar'); plt.title('Top 10 Disease Labels in Symptom Dataset'); plt.tight_layout(); plt.savefig(FIG/'disease_distribution.png'); plt.close()
X = symptom_df.drop(columns=['Disease','Recommended Specialist'])
y = symptom_df['Recommended Specialist']
cat_cols = X.select_dtypes(include='object').columns.tolist(); num_cols = X.select_dtypes(exclude='object').columns.tolist()
pre = ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), cat_cols), ('num', StandardScaler(), num_cols)])
clf = Pipeline([('preprocess', pre), ('model', RandomForestClassifier(n_estimators=200, random_state=42, class_weight='balanced'))])
# Some specialist classes are very small in this public dataset, so the first prototype uses a random split.
X_train, X_test, y_train, y_test = train_test_split(X,y,test_size=0.25,random_state=42)
clf.fit(X_train,y_train); pred=clf.predict(X_test)
acc=accuracy_score(y_test,pred); p,r,f1,_=precision_recall_fscore_support(y_test,pred,average='weighted',zero_division=0)
fig, ax = plt.subplots(figsize=(8,6)); ConfusionMatrixDisplay.from_predictions(y_test,pred,xticks_rotation=45,ax=ax); plt.tight_layout(); plt.savefig(FIG/'specialist_confusion_matrix.png'); plt.close()

# Model 2: Diabetes risk prediction
D = unzip_csv('diabetes_prediction_dataset.csv.zip', 'diabetes_prediction_dataset.csv')
plt.figure(figsize=(7,4)); D['age'].plot(kind='hist', bins=30); plt.title('Age Distribution in Diabetes Dataset'); plt.tight_layout(); plt.savefig(FIG/'diabetes_age_distribution.png'); plt.close()
plt.figure(figsize=(7,4)); D['bmi'].plot(kind='hist', bins=30); plt.title('BMI Distribution in Diabetes Dataset'); plt.tight_layout(); plt.savefig(FIG/'diabetes_bmi_distribution.png'); plt.close()
plt.figure(figsize=(5,4)); D['diabetes'].value_counts().plot(kind='bar'); plt.title('Diabetes Class Distribution'); plt.tight_layout(); plt.savefig(FIG/'diabetes_class_distribution.png'); plt.close()
Xd=D.drop(columns=['diabetes']); yd=D['diabetes']
cat=Xd.select_dtypes(include='object').columns.tolist(); num=Xd.select_dtypes(exclude='object').columns.tolist()
pre2=ColumnTransformer([('cat', OneHotEncoder(handle_unknown='ignore'), cat), ('num', StandardScaler(), num)])
model2=Pipeline([('preprocess',pre2),('model',LogisticRegression(max_iter=1000,class_weight='balanced'))])
Xd_train,Xd_test,yd_train,yd_test=train_test_split(Xd,yd,test_size=0.2,random_state=42,stratify=yd)
model2.fit(Xd_train,yd_train); pd2=model2.predict(Xd_test)
acc2=accuracy_score(yd_test,pd2); p2,r2,f12,_=precision_recall_fscore_support(yd_test,pd2,average='binary',zero_division=0)
fig, ax = plt.subplots(figsize=(5,4)); ConfusionMatrixDisplay.from_predictions(yd_test,pd2,ax=ax); plt.tight_layout(); plt.savefig(FIG/'diabetes_confusion_matrix.png'); plt.close()

report = f'''# Initial ML Results for IZI Health

## Model 1: Symptom-to-Specialist Guidance
- Dataset: Disease symptom and patient profile dataset
- Input features: symptoms, age, gender, blood pressure, cholesterol, outcome variable
- Target: recommended specialist category created from disease-to-specialist mapping
- Model: Random Forest Classifier
- Accuracy: {acc:.3f}
- Weighted Precision: {p:.3f}
- Weighted Recall: {r:.3f}
- Weighted F1-score: {f1:.3f}

## Model 2: Diabetes Risk Prediction
- Dataset: Diabetes prediction dataset
- Input features: gender, age, hypertension, heart disease, smoking history, BMI, HbA1c level, blood glucose level
- Target: diabetes status
- Model: Logistic Regression with class balancing
- Accuracy: {acc2:.3f}
- Precision: {p2:.3f}
- Recall: {r2:.3f}
- F1-score: {f12:.3f}

## Safety Note
These models are for prototype healthcare navigation only. IZI Health does not diagnose illness, prescribe treatment, or replace professional medical care.
'''
(DOCS/'initial_ml_results.md').write_text(report)
print(report)
