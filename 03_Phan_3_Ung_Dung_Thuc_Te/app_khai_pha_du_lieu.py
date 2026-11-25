"""
PHẦN 3: CHƯƠNG TRÌNH ỨNG DỤNG THỰC TẾ - HỆ THỐNG KHAI PHÁ DỮ LIỆU & CHẨN ĐOÁN BỆNH TIM MẠCH (CardioMine Suite)
Chạy ứng dụng Web bằng lệnh:
    streamlit run app_khai_pha_du_lieu.py
"""
import os
import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns

from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.naive_bayes import GaussianNB
from sklearn.tree import DecisionTreeClassifier
from sklearn.cluster import KMeans
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

st.set_page_config(page_title="CardioMine - Ứng dụng Khai phá dữ liệu", layout="wide")

st.title("Hệ Thống Khai Phá Dữ Liệu Lâm Sàng & Hỗ Trợ Chẩn Đoán Bệnh Tim (UCI)")
st.caption("Báo cáo Kết thúc Học phần Khai phá dữ liệu — GVHD: TS. Nguyễn Thị Ngọc Anh")

@st.cache_data
def load_heart_data():
    cols = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal','target']
    local_p = os.path.join(os.path.dirname(__file__), "heart_cleveland_clean.csv")
    if os.path.exists(local_p):
        return pd.read_csv(local_p)
    url = 'https://archive.ics.uci.edu/ml/machine-learning-databases/heart-disease/processed.cleveland.data'
    df = pd.read_csv(url, names=cols, na_values='?')
    df = df.fillna(df.median(numeric_only=True))
    df['disease'] = (df['target'] > 0).astype(int)
    return df

df = load_heart_data()
feature_cols = ['age','sex','cp','trestbps','chol','fbs','restecg','thalach','exang','oldpeak','slope','ca','thal']
X = df[feature_cols].values
y = df['disease'].values
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

tab1, tab2, tab3, tab4 = st.tabs([
    "1. Tiền xử lý & Giảm chiều PCA",
    "2. Phân lớp & Đánh giá Confusion Matrix (80/20)",
    "3. Chẩn đoán Bệnh nhân mới (Real-time)",
    "4. Phân cụm K-Means & Luật kết hợp"
])

with tab1:
    st.subheader("1. Dữ liệu UCI Heart Disease (Cleveland - 303 Bệnh nhân, 14 Thuộc tính)")
    col_a, col_b, col_c = st.columns(3)
    col_a.metric("Tổng số hồ sơ bệnh nhân", len(df))
    col_b.metric("Khỏe mạnh (Lớp 0)", int(sum(y == 0)))
    col_c.metric("Mắc bệnh tim (Lớp 1)", int(sum(y == 1)))
    st.dataframe(df.head(15), use_container_width=True)

    st.subheader("2. Giảm số chiều dữ liệu bằng PCA (Từ 13 chiều xuống 2 Thành phần chính)")
    pca = PCA(n_components=2)
    X_pca = pca.fit_transform(X_scaled)
    fig, ax = plt.subplots(figsize=(8, 4.5))
    for lbl, name, col in [(0, "Khỏe mạnh (0)", "#2563eb"), (1, "Bệnh tim (1)", "#dc2626")]:
        m = (y == lbl)
        ax.scatter(X_pca[m, 0], X_pca[m, 1], c=col, label=name, alpha=0.75, edgecolors='k')
    ax.set_xlabel(f"PC1 ({pca.explained_variance_ratio_[0]*100:.2f}% phương sai)")
    ax.set_ylabel(f"PC2 ({pca.explained_variance_ratio_[1]*100:.2f}% phương sai)")
    ax.set_title("Không gian 2D sau khi trích xuất thành phần chính PCA")
    ax.legend()
    ax.grid(True, alpha=0.3)
    st.pyplot(fig)

with tab2:
    st.subheader("So sánh hiệu năng Phân lớp: K-NN, Naïve Bayes, Decision Tree (C4.5 & CART)")
    k_val = st.slider("Chọn số láng giềng k cho thuật toán K-NN:", 1, 15, 5, step=2)
    X_tr, X_te, y_tr, y_te = train_test_split(X_scaled, y, test_size=0.2, random_state=42, stratify=y)

    models = {
        f"K-NN (k={k_val})": KNeighborsClassifier(n_neighbors=k_val),
        "Naïve Bayes (GaussianNB)": GaussianNB(),
        "Decision Tree (C4.5 / Entropy)": DecisionTreeClassifier(criterion='entropy', max_depth=4, random_state=42),
        "Decision Tree (CART / Gini)": DecisionTreeClassifier(criterion='gini', max_depth=4, random_state=42),
    }
    rows = []
    fig, axes = plt.subplots(1, 4, figsize=(16, 3.8))
    for idx, (m_name, clf) in enumerate(models.items()):
        clf.fit(X_tr, y_tr)
        yp = clf.predict(X_te)
        cm = confusion_matrix(y_te, yp)
        rows.append({
            "Thuật toán": m_name,
            "TN": cm[0,0], "FP": cm[0,1], "FN": cm[1,0], "TP": cm[1,1],
            "Accuracy (%)": round(accuracy_score(y_te, yp)*100, 2),
            "Precision (%)": round(precision_score(y_te, yp)*100, 2),
            "Recall (%)": round(recall_score(y_te, yp)*100, 2),
            "F1-Score (%)": round(f1_score(y_te, yp)*100, 2),
        })
        sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', cbar=False, ax=axes[idx])
        axes[idx].set_title(m_name, fontsize=10)
        axes[idx].set_xlabel("Dự đoán"); axes[idx].set_ylabel("Thực tế")
    st.dataframe(pd.DataFrame(rows), use_container_width=True)
    st.pyplot(fig)

with tab3:
    st.subheader("Chẩn đoán Tình trạng Bệnh tim cho Bệnh nhân mới")
    c1, c2, c3 = st.columns(3)
    age = c1.number_input("Tuổi (age)", 20, 90, 58)
    sex = c1.selectbox("Giới tính (sex: 1=Nam, 0=Nữ)", [1, 0], index=0)
    cp = c1.selectbox("Loại đau ngực (cp: 1..4)", [1, 2, 3, 4], index=3)
    trestbps = c1.number_input("Huyết áp nghỉ (trestbps mmHg)", 80, 220, 145)
    chol = c2.number_input("Cholesterol (mg/dl)", 100, 600, 250)
    fbs = c2.selectbox("Đường huyết đói > 120 (fbs)", [0, 1], index=0)
    restecg = c2.selectbox("Điện tâm đồ (restecg: 0..2)", [0, 1, 2], index=2)
    thalach = c2.number_input("Nhịp tim tối đa (thalach)", 60, 220, 130)
    exang = c3.selectbox("Đau ngực khi gắng sức (exang)", [1, 0], index=0)
    oldpeak = c3.number_input("Độ chênh ST (oldpeak)", 0.0, 7.0, 2.4, step=0.1)
    slope = c3.selectbox("Độ dốc ST (slope: 1..3)", [1, 2, 3], index=1)
    ca = c3.selectbox("Số mạch vành chính (ca: 0..3)", [0, 1, 2, 3], index=2)
    thal = c3.selectbox("Thalassemia (thal: 3, 6, 7)", [3, 6, 7], index=2)

    x_new = scaler.transform(np.array([[age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]]))
    knn_clf = KNeighborsClassifier(n_neighbors=5).fit(X_scaled, y)
    pred_new = knn_clf.predict(x_new)[0]
    prob_new = knn_clf.predict_proba(x_new)[0]
    if pred_new == 1:
        st.error(f"Kết quả dự đoán K-NN (k=5): MẮC BỆNH TIM (Lớp 1) — Xác suất nguy cơ: {prob_new[1]*100:.1f}%")
    else:
        st.success(f"Kết quả dự đoán K-NN (k=5): KHỎE MẠNH / KHÔNG BỆNH (Lớp 0) — Độ an toàn: {prob_new[0]*100:.1f}%")

with tab4:
    st.subheader("Phân cụm hồ sơ bệnh nhân bằng K-Means (k = 3 nhóm nguy cơ)")
    km = KMeans(n_clusters=3, random_state=42, n_init=10).fit(X_scaled)
    pca2 = PCA(n_components=2).fit_transform(X_scaled)
    fig2, ax2 = plt.subplots(figsize=(8, 4.2))
    for c_id, col in [(0, '#2563eb'), (1, '#16a34a'), (2, '#dc2626')]:
        m = (km.labels_ == c_id)
        ax2.scatter(pca2[m, 0], pca2[m, 1], c=col, label=f"Cụm {c_id+1} ({sum(m)} bệnh nhân)", alpha=0.8, edgecolors='k')
    ax2.set_title("Phân cụm K-Means (k=3) trên không gian PCA 2D")
    ax2.legend(); ax2.grid(True, alpha=0.3)
    st.pyplot(fig2)
