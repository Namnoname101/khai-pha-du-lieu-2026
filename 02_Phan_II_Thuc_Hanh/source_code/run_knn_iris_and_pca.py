import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, classification_report
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

print("=== 1. EX2(b): 80/20 SPLIT ON EX2 DATASET (20 SAMPLES -> 16 TRAIN, 4 TEST) ===")
data_ex2 = [
    (4, 3, '+'), (3, 7, '+'), (7, 4, '+'), (4, 1, '+'),
    (6, 5, '+'), (5, 6, '+'), (3, 7, '+'), (6, 2, '+'),
    (4, 6, '-'), (4, 4, '-'), (5, 8, '-'), (7, 8, '-'),
    (7, 6, '-'), (4, 10, '-'), (9, 7, '-'), (5, 4, '-'),
    (8, 5, '-'), (6, 6, '-'), (7, 4, '-'), (8, 8, '-'),
]
X_ex2 = np.array([[r[0], r[1]] for r in data_ex2])
y_ex2 = np.array([r[2] for r in data_ex2])

X_tr, X_te, y_tr, y_te, idx_tr, idx_te = train_test_split(
    X_ex2, y_ex2, np.arange(1, 21), test_size=0.2, random_state=42, stratify=y_ex2
)
print("Stratified 80/20 Split (random_state=42):")
print("  Train indices (16):", idx_tr.tolist())
print("  Test indices  (4) :", idx_te.tolist(), "Test coords:", X_te.tolist(), "True labels:", y_te.tolist())
for k in [1, 3, 5, 7, 9]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_tr, y_tr)
    y_pred = knn.predict(X_te)
    acc = accuracy_score(y_te, y_pred)
    cm = confusion_matrix(y_te, y_pred, labels=['+', '-'])
    print(f"  k={k}: Pred={y_pred.tolist()}, Acc={acc*100:.2f}%, CM(+/-)=[TP={cm[0,0]}, FN={cm[0,1]}; FP={cm[1,0]}, TN={cm[1,1]}]")

train_mask = [i not in [6, 7, 18, 19] for i in range(20)]
X_tr2, y_tr2 = X_ex2[train_mask], y_ex2[train_mask]
X_te2, y_te2 = X_ex2[~np.array(train_mask)], y_ex2[~np.array(train_mask)]
print("\nBalanced Sequential 80/20 Split (Train: rows 1-6 & 9-18; Test: rows 7,8,19,20):")
for k in [1, 3, 5, 7, 9]:
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_tr2, y_tr2)
    y_pred2 = knn.predict(X_te2)
    acc2 = accuracy_score(y_te2, y_pred2)
    cm2 = confusion_matrix(y_te2, y_pred2, labels=['+', '-'])
    print(f"  k={k}: Pred={y_pred2.tolist()}, Acc={acc2*100:.2f}%, CM(+/-)=[TP={cm2[0,0]}, FN={cm2[0,1]}; FP={cm2[1,0]}, TN={cm2[1,1]}]")

print("\n=== 2. EX3: KNN ON UCI IRIS DATASET (2 STRONGEST FEATURES VS FULL 4 FEATURES) ===")
iris = load_iris()
X_iris, y_iris = iris.data, iris.target
Xi_tr, Xi_te, yi_tr, yi_te = train_test_split(X_iris, y_iris, test_size=0.2, random_state=42, stratify=y_iris)
for name, cols in [("2 Strongest Features (Petal Length & Petal Width)", [2, 3]), ("Full 4 Features", [0, 1, 2, 3])]:
    print(f"\n  [{name}]")
    for k in [1, 3, 5, 7, 9]:
        knn = KNeighborsClassifier(n_neighbors=k)
        knn.fit(Xi_tr[:, cols], yi_tr)
        yp = knn.predict(Xi_te[:, cols])
        print(f"    k={k}: Accuracy = {accuracy_score(yi_te, yp)*100:.2f}%, CM =\n{confusion_matrix(yi_te, yp)}")

print("\n=== 3. SECTION II.4: PCA ON EXERCISE 3.2.1 (IRIS & SAMPLE MATRIX) ===")
scaler = StandardScaler()
X_iris_scaled = scaler.fit_transform(X_iris)
pca = PCA(n_components=2)
X_iris_pca = pca.fit_transform(X_iris_scaled)
print("  Iris PCA Explained Variance:", pca.explained_variance_)
print("  Iris PCA Explained Variance Ratio:", pca.explained_variance_ratio_)
print("  Cumulative 2 PCs:", sum(pca.explained_variance_ratio_)*100, "%")
print("  PCA Components (Loadings):\n", pca.components_)
