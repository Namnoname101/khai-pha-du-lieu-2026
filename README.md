# Data Mining & Clinical Decision Support Suite (Khai Phá Dữ Liệu)

**Tác giả:** Trương Công Quảng Đại (`3120224021` — Lớp `24CNTT3`)  
**Khoa:** Toán – Tin, Trường Đại học Sư phạm – Đại học Đà Nẵng  
**Giảng viên hướng dẫn:** TS. Nguyễn Thị Ngọc Anh

---

## Cấu trúc Dự án (Repository Architecture)

```text
├── 01_Phan_I_Ly_Thuyet/
│   ├── Bao_Cao_Phan_I_Va_Phan_3_Toan_Tap.docx
│   ├── Chuyen_De_II4_PCA_FeatureExtraction/
│   │   └── pca_3_2_1_visualization.png
│   └── Chuyen_De_VI7_KNN_Benh_Tim/
│       ├── heart_cleveland_clean.csv
│       ├── heart_disease_train.arff
│       ├── heart_unknown_patient.arff
│       ├── heart_knn_results.png
│       └── knn_heart_disease_experiment.py
├── 02_Phan_II_Thuc_Hanh/
│   ├── Bang_Tinh_Chi_Tiet_Phan_II.xlsx
│   ├── Bao_Cao_Phan_II_Tinh_Tay_Chi_Tiet.pptx
│   ├── Bao_Cao_Phan_II_Loi_Giai_Chi_Tiet.docx
│   ├── datasets/
│   │   ├── iris.data
│   │   ├── iris.names
│   │   ├── iris.csv
│   │   └── iris.arff
│   ├── figures/
│   │   ├── ex3_iris_scatter_comparison.png
│   │   └── ex7_kmeans_clustering.png
│   └── source_code/
│       ├── solve_all_part2_math.py
│       └── run_knn_iris_and_pca.py
├── 03_Phan_3_Ung_Dung_Thuc_Te/
│   ├── app_khai_pha_du_lieu.py
│   ├── cardio_mining_benchmark.py
│   └── heart_cleveland_clean.csv
├── 04_Bao_Cao_LaTeX_Chuan_UED/
│   ├── main.tex
│   ├── logo_ued.jpg
│   ├── pca_3_2_1_visualization.png
│   ├── heart_knn_results.png
│   ├── ex3_iris_scatter_comparison.png
│   └── ex7_kmeans_clustering.png
└── Bao_Cao_Cuoi_Ki_KPDL_Overleaf_UED.zip
```

---

## Hướng dẫn Khởi chạy Nhanh

### 1. Biên dịch Báo cáo LaTeX trên Overleaf
- Tải trực tiếp file `Bao_Cao_Cuoi_Ki_KPDL_Overleaf_UED.zip` lên [Overleaf](https://www.overleaf.com) (`New Project -> Upload Project`) và nhấn **Recompile**.

### 2. Chạy Kiểm chứng Toán học & Thực nghiệm Python
```bash
pip install numpy pandas scikit-learn matplotlib seaborn openpyxl streamlit
python 02_Phan_II_Thuc_Hanh/source_code/solve_all_part2_math.py
python 02_Phan_II_Thuc_Hanh/source_code/run_knn_iris_and_pca.py
python 01_Phan_I_Ly_Thuyet/Chuyen_De_VI7_KNN_Benh_Tim/knn_heart_disease_experiment.py
```

### 3. Khởi chạy Ứng dụng Web Thực tế (Phần 3 — Streamlit Dashboard)
```bash
streamlit run 03_Phan_3_Ung_Dung_Thuc_Te/app_khai_pha_du_lieu.py
```
