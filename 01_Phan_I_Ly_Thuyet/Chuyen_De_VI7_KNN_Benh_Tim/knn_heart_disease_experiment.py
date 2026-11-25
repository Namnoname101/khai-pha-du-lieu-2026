import urllib.request
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score, classification_report

url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data'
local_csv = r'C:\Users\dai99\.gemini\antigravity\brain\5937dd8b-de7f-4fe4-9b77-7888fbc685f9\scratch\heart_cleveland.csv'
cols = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal','target']

try:
    urllib.request.urlretrieve(url, local_csv)
    df = pd.read_csv(local_csv, names=cols, na_values='?')
    print(f"Downloaded UCI Heart Disease Cleveland: {df.shape} rows")
except Exception as e:
    print("Download error:", e)
    raise

df_clean = df.fillna(df.median(numeric_only=True))
df_clean['disease'] = (df_clean['target'] > 0).astype(int)
print("Class distribution (0=Healthy, 1=Heart Disease):\n", df_clean['disease'].value_counts().to_dict())

X = df_clean[cols[:-1]].values
y = df_clean['disease'].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

unknown_patient_raw = np.array([[58, 1, 4, 145, 250, 0, 2, 130, 1, 2.4, 2, 2, 7]])
unknown_patient_healthy = np.array([[42, 0, 2, 120, 195, 0, 0, 172, 0, 0.0, 1, 0, 3]])
knn_full = KNeighborsClassifier(n_neighbors=5)
knn_full.fit(X_scaled, y)
pred_high = knn_full.predict(scaler.transform(unknown_patient_raw))[0]
prob_high = knn_full.predict_proba(scaler.transform(unknown_patient_raw))[0]
pred_low = knn_full.predict(scaler.transform(unknown_patient_healthy))[0]
prob_low = knn_full.predict_proba(scaler.transform(unknown_patient_healthy))[0]
print(f"7.1.1 Unknown Patient A (58M, cp=4, thalach=130, oldpeak=2.4, ca=2, thal=7): Pred={pred_high}, Prob={prob_high}")
print(f"7.1.1 Unknown Patient B (42F, cp=2, thalach=172, oldpeak=0.0, ca=0, thal=3): Pred={pred_low}, Prob={prob_low}")

X_tr, X_te, y_tr, y_te = train_test_split(X_scaled, y, test_size=0.2, random_state=42, stratify=y)
print(f"\n7.1.2 80/20 Split: Train={len(X_tr)}, Test={len(X_te)} (Healthy={sum(y_te==0)}, Disease={sum(y_te==1)})")
for k in [3, 5, 7, 9]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_tr, y_tr)
    yp = knn.predict(X_te)
    cm = confusion_matrix(y_te, yp)
    acc = accuracy_score(y_te, yp)
    prec = precision_score(y_te, yp)
    rec = recall_score(y_te, yp)
    f1 = f1_score(y_te, yp)
    print(f"  KNN (k={k}): Acc={acc*100:.2f}%, Prec={prec*100:.2f}%, Rec={rec*100:.2f}%, F1={f1*100:.2f}%, CM=[TN={cm[0,0]}, FP={cm[0,1]}; FN={cm[1,0]}, TP={cm[1,1]}]")

print("\n=== PART 3 MULTI-ALGORITHM BENCHMARK ON UCI HEART DISEASE ===")
models = {
    "KNN (k=7)": KNeighborsClassifier(n_neighbors=7),
    "Naive Bayes (GaussianNB)": GaussianNB(),
    "Decision Tree (C4.5/Entropy, max_depth=4)": DecisionTreeClassifier(criterion='entropy', max_depth=4, random_state=42),
    "Decision Tree (CART/Gini, max_depth=4)": DecisionTreeClassifier(criterion='gini', max_depth=4, random_state=42),
}
for name, clf in models.items():
    clf.fit(X_tr, y_tr)
    yp = clf.predict(X_te)
    cm = confusion_matrix(y_te, yp)
    print(f"  {name}: Acc={accuracy_score(y_te, yp)*100:.2f}%, Prec={precision_score(y_te, yp)*100:.2f}%, Rec={recall_score(y_te, yp)*100:.2f}%, F1={f1_score(y_te, yp)*100:.2f}%, CM={cm.tolist()}")
