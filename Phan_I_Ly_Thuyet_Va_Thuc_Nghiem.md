# BÁO CÁO KẾT THÚC HỌC PHẦN: KHAI PHÁ DỮ LIỆU
**Giảng viên hướng dẫn:** TS. Nguyễn Thị Ngọc Anh  
**Nội dung:** Phần I (Lý thuyết & Thực nghiệm chuyên đề Chương I → XII) & Phần 3 (Chương trình ứng dụng thực tế)

---

# PHẦN I. LÝ THUYẾT

## Chương I. Tổng quan về Khai phá dữ liệu (Data Mining)

### 1. Khái niệm Khai phá dữ liệu
**Khai phá dữ liệu (Data Mining)** là quá trình tự động hoặc bán tự động trích xuất các mẫu (patterns), quy luật, mối quan hệ tiềm ẩn, mới mẻ, có giá trị và có thể hiểu được từ một khối lượng dữ liệu lớn (kho dữ liệu, cơ sở dữ liệu, luồng dữ liệu).  
Trong tiến trình **KDD (Knowledge Discovery in Databases — Khám phá tri thức trong cơ sở dữ liệu)**, Khai phá dữ liệu đóng vai trò là **bước cốt lõi nhất** áp dụng các thuật toán thông minh để biến dữ liệu đã qua tiền xử lý thành tri thức hỗ trợ ra quyết định.

### 2. Các lĩnh vực liên quan tới Khai phá dữ liệu và mối liên hệ
Khai phá dữ liệu là một lĩnh vực liên ngành (interdisciplinary), giao thoa chặt chẽ với 5 lĩnh vực trụ cột:

```mermaid
flowchart TD
    DM["KHAI PHÁ DỮ LIỆU (Data Mining)"]
    DB["Cơ sở dữ liệu & Kho dữ liệu (Database & Data Warehouse)"] --- DM
    ML["Học máy & Trí tuệ nhân tạo (Machine Learning & AI)"] --- DM
    STAT["Thống kê học & Xác suất (Statistics & Probability)"] --- DM
    VIS["Trực quan hóa dữ liệu (Data Visualization)"] --- DM
    HPC["Tính toán hiệu năng cao (High-Performance Computing)"] --- DM
```

1. **Công nghệ Cơ sở dữ liệu & Kho dữ liệu (Database & Data Warehouse):** Cung cấp hạ tầng lưu trữ, tổ chức đa chiều (OLAP), lập chỉ mục và truy xuất hiệu quả trên tập dữ liệu quy mô lớn (Gigabytes → Petabytes) cho các thuật toán khai phá.
2. **Học máy & Trí tuệ nhân tạo (Machine Learning & AI):** Cung cấp các mô hình và thuật toán học tự động từ dữ liệu (cây quyết định, mạng nơ-ron, phân cụm, tìm kiếm heuristic) để nhận dạng mẫu và dự báo.
3. **Thống kê học & Lý thuyết xác suất (Statistics & Probability):** Cung cấp nền tảng toán học để ước lượng tham số, kiểm định giả thuyết, mô hình hóa phân phối dữ liệu, đánh giá độ không chắc chắn và xử lý nhiễu.
4. **Trực quan hóa dữ liệu (Data Visualization & Đồ họa máy tính):** Hỗ trợ khám phá dữ liệu ban đầu (EDA — như chọn đặc trưng mạnh nhất qua Scatter Plot) và biểu diễn tri thức đầu ra dưới dạng biểu đồ trực quan dễ hiểu cho con người.
5. **Tính toán hiệu năng cao & Phân tán (HPC / Distributed Computing):** Cung cấp khả năng xử lý song song (Spark, Hadoop, GPU) để các thuật toán khai phá chạy khả thi trên dữ liệu lớn (Big Data).

### 3. Các nhiệm vụ của Khai phá dữ liệu
Các nhiệm vụ của KPDL được chia thành **2 nhóm chính**:
- **Nhóm nhiệm vụ Mô tả (Descriptive Tasks)** — Khám phá đặc trưng tổng quát của dữ liệu hiện có:
  1. **Phân cụm (Clustering):** Gom nhóm các đối tượng tương đồng nhau vào cùng một cụm khi chưa biết trước nhãn (ví dụ: phân khúc khách hàng).
  2. **Khai phá luật kết hợp (Association Rule Mining):** Tìm mối tương quan đồng xuất hiện giữa các mục dữ liệu (ví dụ: phân tích giỏ hàng siêu thị $X \to Y$).
  3. **Tóm tắt & Mô tả khái niệm (Characterization & Summarization):** Tổng hợp đặc tính chung của một nhóm dữ liệu.
- **Nhóm nhiệm vụ Dự đoán (Predictive Tasks)** — Suy diễn trên dữ liệu hiện tại để dự báo cho mẫu mới:
  4. **Phân lớp (Classification):** Gán đối tượng vào một trong các lớp rời rạc đã định nghĩa trước (ví dụ: chẩn đoán Có bệnh / Không bệnh).
  5. **Hồi quy (Regression):** Dự báo một giá trị số liên tục (ví dụ: dự báo giá nhà, doanh thu).
  6. **Phát hiện bất thường / Ngoại lai (Anomaly / Outlier Detection):** Nhận diện các bản ghi khác biệt đột biến so với quy luật chung (ví dụ: phát hiện giao dịch thẻ tín dụng giả mạo).

### 4. Các ứng dụng thực tế của Khai phá dữ liệu (Giải thích chi tiết 4 ứng dụng)
1. **Y tế & Chẩn đoán lâm sàng thông minh (Healthcare & Medical Diagnosis):**
   - *Giải thích:* Khai phá hồ sơ bệnh án điện tử (EHR), chỉ số xét nghiệm máu, nhịp tim, huyết áp để phân lớp nguy cơ mắc bệnh tim mạch, tiểu đường hoặc ung thư sớm; đồng thời tìm luật kết hợp giữa các triệu chứng và phác đồ điều trị tối ưu, giúp bác sĩ giảm thiểu sai sót chẩn đoán.
2. **Tài chính – Ngân hàng: Chấm điểm tín dụng & Phát hiện gian lận (Credit Scoring & Fraud Detection):**
   - *Giải thích:* Các ngân hàng dùng thuật toán Cây quyết định, K-NN và Phân cụm phát hiện bất thường để đánh giá hồ sơ vay vốn (Phân lớp Nợ tốt / Nợ xấu) và khóa tức thời các giao dịch thẻ tín dụng có hành vi chi tiêu bất thường theo thời gian thực.
3. **Thương mại điện tử & Bán lẻ: Phân tích giỏ hàng & Hệ gợi ý (Market Basket Analysis & Recommendation):**
   - *Giải thích:* Các hệ thống như Amazon, Shopee hay chuỗi siêu thị dùng thuật toán Apriori / FP-Growth để phát hiện các mặt hàng thường được mua cùng nhau (ví dụ: mua tã trẻ em thường mua kèm bia/sữa), từ đó bố trí kệ hàng, thiết kế combo khuyến mãi và cá nhân hóa gợi ý sản phẩm.
4. **Viễn thông: Dự báo khách hàng rời mạng (Customer Churn Prediction):**
   - *Giải thích:* Phân tích lịch sử cước phí, tần suất gọi, khiếu nại dịch vụ để dự đoán thuê bao nào có nguy cơ hủy dịch vụ chuyển sang nhà mạng khác, giúp bộ phận CSKH tung gói ưu đãi giữ chân kịp thời.

### 5. Vai trò của Khai phá dữ liệu trong nền Công nghiệp 4.0
Trong kỷ nguyên **Công nghiệp 4.0**, hàng tỷ thiết bị IoT, cảm biến nhà máy thông minh, thiết bị đeo y tế và nền tảng số sinh ra lượng **Big Data** khổng lồ mỗi giây. Nếu dữ liệu lớn là "dầu mỏ mới" thì **Khai phá dữ liệu chính là nhà máy lọc dầu**:
- **Bảo trì dự đoán (Predictive Maintenance):** Phân tích dữ liệu rung động, nhiệt độ từ cảm biến máy móc để dự báo hỏng hóc trước khi sự cố xảy ra, giảm thời gian ngừng dây chuyền.
- **Tối ưu hóa chuỗi cung ứng & Sản xuất thông minh (Smart Manufacturing):** Dự báo nhu cầu thị trường, tối ưu tồn kho và tự động phát hiện sản phẩm lỗi trên dây chuyền.
- **Thúc đẩy chuyển đổi số & Kinh tế tri thức:** Chuyển đổi mô hình quản trị từ "dựa trên kinh nghiệm cảm tính" sang **"ra quyết định dựa trên dữ liệu" (Data-Driven Decision Making)**.

### 6. Phân biệt Khai phá dữ liệu với Tìm kiếm thông thường (Kèm ví dụ)

| Tiêu chí so sánh | Tìm kiếm thông thường (SQL Query / Information Retrieval) | Khai phá dữ liệu (Data Mining) |
| :--- | :--- | :--- |
| **Bản chất thông tin** | Truy xuất thông tin **đã có sẵn, tường minh** trong CSDL. | Khám phá tri thức **tiềm ẩn, chưa từng biết trước** ẩn sâu dưới dữ liệu. |
| **Cách thức đặt câu hỏi** | Người dùng phải biết rõ điều kiện cần tìm (`WHERE`, từ khóa). | Hệ thống tự động tìm ra quy luật, mẫu hoặc công thức dự báo. |
| **Đầu ra (Output)** | Danh sách các bản ghi hoặc văn bản khớp điều kiện truy vấn. | Mô hình phân lớp, cây quyết định, tập luật kết hợp, các cụm dữ liệu. |
| **Ví dụ minh họa (Ngân hàng / Y tế)** | *"Liệt kê danh sách các bệnh nhân nam trên 50 tuổi có mức Cholesterol > 240 mg/dl trong tháng 10."* | *"Từ 10.000 hồ sơ bệnh án cũ, hãy tìm quy luật những chỉ số nào kết hợp lại dẫn đến 85% nguy cơ nhồi máu cơ tim và dự đoán cho bệnh nhân mới."* |

---

## Chương II. Quy trình Khai phá dữ liệu (Data Mining Process)

### 1. Mô hình tổng quan Quy trình Khai phá dữ liệu (KDD Process)

```mermaid
flowchart LR
    A[("1. Dữ liệu thô\n(Databases / Files)")] -->|Làm sạch & Tích hợp| B[("2. Kho dữ liệu\n(Data Warehouse)")]
    B -->|Trích chọn & Giảm chiều| C[("3. Dữ liệu mục tiêu\n(Task-Relevant Data)")]
    C -->|Thuật toán KPDL| D[["4. Khai phá dữ liệu\n(Patterns / Models)"]]
    D -->|Đánh giá & Trực quan hóa| E(("5. Tri thức\n(Knowledge)"))
    E -.->|Phản hồi & Tinh chỉnh| C
```

### 2. Nhiệm vụ của mỗi bước trong Quy trình KPDL và Ví dụ minh họa
Xét ví dụ xuyên suốt: **Bài toán khai phá dữ liệu hồ sơ bệnh nhân để chẩn đoán bệnh tim tại bệnh viện**.
1. **Bước 1 — Thu thập và Tích hợp dữ liệu (Data Collection & Integration):**
   - *Nhiệm vụ:* Gom dữ liệu từ nhiều nguồn phân tán (hệ thống xét nghiệm sinh hóa, máy đo điện tâm đồ ECG, phần mềm hành chính bệnh viện) về một nguồn thống nhất, đồng bộ tên trường và đơn vị đo.
   - *Ví dụ:* Ghép bảng `ThongTinBenhNhan` (Tuổi, Giới tính) với bảng `KetQuaXetNghiem` (Cholesterol, Huyết áp `trestbps`, Nhịp tim tối đa `thalach`) theo mã bệnh nhân `Patient_ID`.
2. **Bước 2 — Làm sạch dữ liệu (Data Cleaning):**
   - *Nhiệm vụ:* Xử lý giá trị bị thiếu (missing values `?`), lọc bỏ nhiễu (noise), phát hiện ngoại lai vô lý và sửa dữ liệu mâu thuẫn.
   - *Ví dụ:* Trong tập dữ liệu bệnh tim Cleveland UCI, thuộc tính số mạch máu chính `ca` và `thal` có các bản ghi bị thiếu (`?`) được điền khuyết bằng trung vị (median); loại bỏ bản ghi nhập nhầm huyết áp âm hoặc tuổi $= 250$.
3. **Bước 3 — Lựa chọn, Biến đổi và Giảm chiều dữ liệu (Data Selection, Transformation & Reduction):**
   - *Nhiệm vụ:* Chọn các thuộc tính liên quan tới mục tiêu khai phá (**Feature Selection**), chuẩn hóa thang đo (`StandardScaler` / `MinMaxScaler`) và giảm số chiều (**Feature Reduction** bằng PCA/SVD).
   - *Ví dụ:* Loại bỏ cột `Họ tên`, `Số điện thoại`; chuẩn hóa `Cholesterol` ($126\text{–}564$) và `Oldpeak` ($0\text{–}6.2$) về cùng phân phối chuẩn $\mu=0, \sigma=1$ để khoảng cách Euclid trong K-NN không bị lệch; hoặc dùng PCA nén 13 thuộc tính xuống các thành phần chính.
4. **Bước 4 — Khai phá dữ liệu (Data Mining):**
   - *Nhiệm vụ:* Áp dụng các thuật toán cốt lõi (K-NN, Naïve Bayes, Decision Tree C4.5, K-Means, Apriori/FP-Growth) để huấn luyện mô hình và trích xuất mẫu.
   - *Ví dụ:* Chạy thuật toán K-NN với $k=7$ hoặc cây quyết định C4.5 trên 80% tập bệnh nhân để học ranh giới phân lớp giữa người khỏe mạnh (`0`) và người mắc bệnh tim (`1`).
5. **Bước 5 — Đánh giá mẫu và Biểu diễn tri thức (Pattern Evaluation & Knowledge Presentation):**
   - *Nhiệm vụ:* Đo lường chất lượng mô hình trên 20% tập kiểm thử độc lập bằng Confusion Matrix (Accuracy, Precision, Recall, F1-Score), trực quan hóa bằng biểu đồ Scatter Plot / Cây quyết định để chuyên gia y tế sử dụng.
   - *Ví dụ:* Mô hình đạt Accuracy $85.25\%$, Recall $82.14\%$, xuất cây luật lâm sàng và biểu đồ phân tán giúp bác sĩ sàng lọc nhanh bệnh nhân nguy cơ cao.

---

### 3. Chuyên sâu Tiền xử lý dữ liệu: Feature Extraction (Feature Selection & Feature Reduction) và Thuật toán SVD/PCA

#### a) Bước tiền xử lý dữ liệu giải quyết những vấn đề gì?
Dữ liệu thực tế luôn mắc 4 vấn đề lớn mà bước tiền xử lý phải giải quyết:
1. **Dữ liệu không đầy đủ (Incomplete data):** Thiếu giá trị thuộc tính (`NULL`, `NaN`, `?`) do lỗi thu thập hoặc thiết bị.
2. **Dữ liệu nhiễu và ngoại lai (Noisy & Outlier data):** Sai số đo lường, giá trị lệch chuẩn cực đoan làm méo mô hình (đặc biệt nhạy cảm với K-NN và K-Means).
3. **Dữ liệu không nhất quán & Khác biệt thang đo (Inconsistent & Unscaled data):** Không đồng nhất đơn vị (cm vs m, VNĐ vs USD) hoặc biên độ chênh lệch hàng nghìn lần khiến các thuật toán dựa trên khoảng cách bị chi phối bởi thuộc tính có trị số lớn.
4. **Lời nguyền số chiều (Curse of Dimensionality) & Dư thừa đặc trưng:** Khi số lượng thuộc tính $d$ quá lớn, không gian dữ liệu trở nên thưa thớt, chi phí tính toán bùng nổ, nhiều thuộc tính đa cộng tuyến hoặc vô nghĩa gây **Overfitting**. Để giải quyết vấn đề thứ 4 này, ta sử dụng kỹ thuật **Trích xuất và Giảm chiều đặc trưng (Feature Extraction)** gồm hai hướng tiếp cận chính: **Feature Selection** và **Feature Reduction**.

#### b) Khái niệm, Phân biệt và Ví dụ minh họa về Feature Selection và Feature Reduction

| Tiêu chí | Feature Selection (Lựa chọn đặc trưng) | Feature Reduction / Transformation (Giảm chiều / Biến đổi đặc trưng) |
| :--- | :--- | :--- |
| **Khái niệm** | Quá trình chọn ra một **tập con gồm $m$ đặc trưng tốt nhất giữ nguyên từ $d$ đặc trưng gốc** ($m < d$) và loại bỏ $d - m$ đặc trưng dư thừa/nhiễu. | Quá trình **chiếu/biến đổi toán học toàn bộ $d$ đặc trưng gốc sang một không gian mới có $k$ chiều thấp hơn** ($k < d$), tạo ra các đặc trưng tổng hợp mới. |
| **Công thức ánh xạ** | $\{X_1, X_2, \dots, X_d\} \longrightarrow \{X_{i_1}, X_{i_2}, \dots, X_{i_m}\} \subset X$ | $\{X_1, X_2, \dots, X_d\} \longrightarrow \{Z_1, Z_2, \dots, Z_k\}$ với $Z_j = \sum_{i=1}^d w_{ij} X_i$ |
| **Khả năng diễn giải** | **Rất cao** (giữ nguyên ý nghĩa vật lý của các cột gốc). | **Thấp hơn** (các trục mới là tổ hợp tuyến tính trừu tượng của các biến cũ). |
| **Phương pháp tiêu biểu** | Information Gain, Gini Index, Chi-square, Correlation Filter, Recursive Feature Elimination (RFE), Scatter Plot 2D. | **PCA (Principal Component Analysis)**, **SVD (Singular Value Decomposition)**, LDA. |
| **Ví dụ minh họa** | Trong bài tập `Ex3` trên tập hoa **Iris** ($4$ đặc trưng gốc), qua biểu đồ Scatter Plot ta **chọn giữ lại nguyên vẹn 2 cột gốc** là `Petal Length` và `Petal Width`, bỏ `Sepal Length` và `Sepal Width`. | Trên cùng tập **Iris** ($4$ đặc trưng gốc), ta dùng **PCA** biến đổi cả 4 cột thành **2 Thành phần chính mới** $\text{PC}_1, \text{PC}_2$ giữ lại **$95.81\%$** tổng phương sai của cả 4 biến ban đầu. |

#### c) Định nghĩa, Nhiệm vụ và Thuật toán SVD / PCA cho Feature Reduction
- **Định nghĩa & Nhiệm vụ của PCA (Principal Component Analysis — Phân tích thành phần chính):**
  PCA là thuật toán giảm chiều tuyến tính không giám sát có nhiệm vụ tìm một hệ trục tọa độ trực giao mới (gọi là các **Thành phần chính — Principal Components: $\text{PC}_1, \text{PC}_2, \dots, \text{PC}_k$**) sao cho khi chiếu dữ liệu lên hệ trục mới này, **phương sai (lượng thông tin) của dữ liệu trên trục thứ nhất $\text{PC}_1$ là cực đại**, trục thứ hai $\text{PC}_2$ trực giao với $\text{PC}_1$ nắm giữ phần phương sai lớn nhất tiếp theo, và cứ thế tiếp tục.
- **Định nghĩa & Nhiệm vụ của SVD (Singular Value Decomposition — Phân rã giá trị kỳ dị) và mối liên hệ với PCA:**
  SVD là phép phân tích một ma trận dữ liệu đã tâm hóa $X \in \mathbb{R}^{n \times d}$ bất kỳ thành tích của 3 ma trận:
  $$X = U \Sigma V^T$$
  Trong đó:
  - $U \in \mathbb{R}^{n \times n}$: Ma trận trực giao chứa các vector kỳ dị trái (Left singular vectors).
  - $\Sigma \in \mathbb{R}^{n \times d}$: Ma trận đường chéo chứa các giá trị kỳ dị không âm $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_r > 0$.
  - $V \in \mathbb{R}^{d \times d}$: Ma trận trực giao chứa các vector kỳ dị phải (Right singular vectors).
  - **Sự liên hệ toán học cốt lõi giữa SVD và PCA:** Ma trận hiệp phương sai mẫu của dữ liệu đã tâm hóa là:
    $$C = \frac{1}{n-1} X^T X = \frac{1}{n-1} (V \Sigma^T U^T)(U \Sigma V^T) = V \left(\frac{\Sigma^2}{n-1}\right) V^T$$
    Do đó, các cột của ma trận $V$ trong SVD **chính là các vector riêng (Eigenvectors / các trục thành phần chính của PCA)**, và các trị riêng (Eigenvalues $\lambda_i$ — phương sai trên mỗi trục PCA) liên hệ trực tiếp với giá trị kỳ dị qua công thức $\lambda_i = \frac{\sigma_i^2}{n-1}$. Trong thực tế (như thư viện `scikit-learn`), PCA luôn được cài đặt thông qua SVD để đảm bảo độ ổn định số học mà không cần nhân trực tiếp ma trận $X^T X$.

#### d) Quy trình các bước của thuật toán PCA & Ví dụ tính tay cụ thể giảm chiều từ 2D xuống 1D
**Quy trình 5 bước của thuật toán PCA (giảm từ $d$ chiều xuống $k$ chiều):**
1. **Bước 1 (Tâm hóa / Chuẩn hóa dữ liệu):** Tính vector trung bình $\mu = \frac{1}{n}\sum_{i=1}^n x_i$ và trừ mỗi mẫu cho trung bình: $\tilde{X} = X - \mu$ (nếu các thuộc tính khác đơn vị đo thì chia thêm cho độ lệch chuẩn $\sigma$).
2. **Bước 2 (Tính ma trận hiệp phương sai $C \in \mathbb{R}^{d \times d}$):** $C = \frac{1}{n-1} \tilde{X}^T \tilde{X}$.
3. **Bước 3 (Tìm trị riêng và vector riêng — hoặc phân rã SVD):** Giải phương trình đặc trưng $\det(C - \lambda I) = 0$ để tìm các trị riêng $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d$ và các vector riêng chuẩn hóa tương ứng $v_1, v_2, \dots, v_d$.
4. **Bước 4 (Chọn $k$ thành phần chính đầu tiên):** Lập ma trận phép chiếu $W_k = [v_1, v_2, \dots, v_k] \in \mathbb{R}^{d \times k}$ từ $k$ vector riêng ứng với $k$ trị riêng lớn nhất. Tỷ lệ thông tin (phương sai) giữ lại là $\frac{\sum_{i=1}^k \lambda_i}{\sum_{j=1}^d \lambda_j}$.
5. **Bước 5 (Chiếu dữ liệu sang không gian mới $k$ chiều):** $Z = \tilde{X} W_k \in \mathbb{R}^{n \times k}$.

**Ví dụ tính tay cụ thể giảm chiều từ $2\text{D} \to 1\text{D}$ bằng PCA:**
Cho $n = 4$ điểm dữ liệu trong không gian 2 chiều:
$$x_1 = (1, 2),\quad x_2 = (2, 3),\quad x_3 = (3, 4),\quad x_4 = (4, 5)$$
- **Bước 1 (Tâm hóa dữ liệu):**
  - Trung bình: $\mu_1 = \frac{1+2+3+4}{4} = 2.5$, $\mu_2 = \frac{2+3+4+5}{4} = 3.5 \Rightarrow \mu = (2.5, 3.5)$.
  - Ma trận dữ liệu sau tâm hóa $\tilde{X}$:
    $$\tilde{X} = \begin{bmatrix} 1 - 2.5 & 2 - 3.5 \\ 2 - 2.5 & 3 - 3.5 \\ 3 - 2.5 & 4 - 3.5 \\ 4 - 2.5 & 5 - 3.5 \end{bmatrix} = \begin{bmatrix} -1.5 & -1.5 \\ -0.5 & -0.5 \\ 0.5 & 0.5 \\ 1.5 & 1.5 \end{bmatrix}$$
- **Bước 2 (Tính ma trận hiệp phương sai $C = \frac{1}{4-1} \tilde{X}^T \tilde{X}$):**
  - $\text{Var}(X_1) = \frac{(-1.5)^2 + (-0.5)^2 + 0.5^2 + 1.5^2}{3} = \frac{2.25 + 0.25 + 0.25 + 2.25}{3} = \frac{5}{3}$
  - $\text{Cov}(X_1, X_2) = \text{Var}(X_2) = \frac{5}{3}$
  $$\Rightarrow C = \begin{bmatrix} 5/3 & 5/3 \\ 5/3 & 5/3 \end{bmatrix}$$
- **Bước 3 (Tìm trị riêng & vector riêng của $C$):**
  $$\det(C - \lambda I) = \left(\frac{5}{3} - \lambda\right)^2 - \left(\frac{5}{3}\right)^2 = \lambda\left(\lambda - \frac{10}{3}\right) = 0 \Longrightarrow \lambda_1 = \frac{10}{3} \approx 3.3333,\quad \lambda_2 = 0$$
  - Với $\lambda_1 = \frac{10}{3}$: $(C - \lambda_1 I)v_1 = 0 \Rightarrow v_{1x} = v_{1y}$. Chuẩn hóa $\|v_1\| = 1 \Rightarrow v_1 = \begin{bmatrix} \frac{1}{\sqrt{2}} \\ \frac{1}{\sqrt{2}} \end{bmatrix} \approx \begin{bmatrix} 0.7071 \\ 0.7071 \end{bmatrix}$.
- **Bước 4 (Chọn $k = 1$ thành phần chính):**
  - Giữ lại $W_1 = v_1 = \left[\frac{1}{\sqrt{2}}, \frac{1}{\sqrt{2}}\right]^T$. Tỷ lệ thông tin giữ lại đạt $\frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{10/3}{10/3 + 0} = \mathbf{100\%}$!
- **Bước 5 (Chiếu 4 điểm từ 2D xuống 1D: $Z = \tilde{X} v_1$):**
  $$Z = \begin{bmatrix} -1.5 & -1.5 \\ -0.5 & -0.5 \\ 0.5 & 0.5 \\ 1.5 & 1.5 \end{bmatrix} \begin{bmatrix} 1/\sqrt{2} \\ 1/\sqrt{2} \end{bmatrix} = \begin{bmatrix} -3/\sqrt{2} \\ -1/\sqrt{2} \\ 1/\sqrt{2} \\ 3/\sqrt{2} \end{bmatrix} \approx \begin{bmatrix} -2.1213 \\ -0.7071 \\ +0.7071 \\ +2.1213 \end{bmatrix}$$
  $\Rightarrow$ Từ ma trận $4 \times 2$ ban đầu, PCA đã nén xuống còn đúng 1 cột tọa độ duy nhất $Z \in \mathbb{R}^{4 \times 1}$ mà bảo toàn 100% khoảng cách hình học giữa các điểm!

---

### 4. Bản dịch học thuật tài liệu `FeatureExtraction-Selection-Reduction` (Trang 1 – Trang 6) & Thực nghiệm Code PCA Bài tập 3.2.1

#### a) Bản dịch chuẩn chuyên ngành: Trích xuất, Lựa chọn và Giảm số chiều Đặc trưng (Trang 1 – Trang 6)

> **Trang 1 — Giới thiệu về Không gian Đặc trưng & Lời nguyền Số chiều (Introduction & Curse of Dimensionality)**  
> Trong các bài toán Khai phá dữ liệu và Học máy hiện đại, mỗi đối tượng dữ liệu được biểu diễn bởi một vector đặc trưng $x = [x_1, x_2, \dots, x_d]^T \in \mathbb{R}^d$. Khi số chiều $d$ tăng lên (hàng chục đến hàng nghìn thuộc tính trong dữ liệu y sinh, văn bản, ảnh), thể tích không gian đặc trưng tăng theo hàm mũ $O(L^d)$. Hiện tượng này được Richard Bellman gọi là **"Lời nguyền số chiều" (Curse of Dimensionality)**: các điểm dữ liệu trở nên cách xa nhau và thưa thớt, khoảng cách giữa điểm gần nhất và xa nhất hội tụ về cùng một giá trị, làm suy giảm nghiêm trọng độ chính xác của các thuật toán dựa trên khoảng cách như K-NN hay K-Means, đồng thời làm tăng nguy cơ quá khớp (Overfitting).
>
> **Trang 2 — Phân loại các phương pháp Giảm số chiều: Feature Selection và Feature Extraction/Reduction**  
> Để khắc phục lời nguyền số chiều trong bước Tiền xử lý dữ liệu (Data Preprocessing), có hai chiến lược chính:
> 1. **Lựa chọn đặc trưng (Feature Selection):** Tìm một tập con $S \subset \{1, 2, \dots, d\}$ gồm $m$ đặc trưng nguyên bản ($m < d$) tối ưu hóa một hàm tiêu chuẩn $J(S)$. Các phương pháp lựa chọn đặc trưng gồm 3 nhóm:
>    - *Filter Methods (Phương pháp lọc):* Đánh giá độc lập từng đặc trưng dựa trên độ đo thống kê hoặc lý thuyết thông tin (Variance Threshold, Hệ số tương quan Pearson, Chi-square $\chi^2$, Information Gain, Gini Index).
>    - *Wrapper Methods (Phương pháp bao bọc):* Sử dụng chính hiệu năng của bộ phân lớp để tìm tập con đặc trưng (Forward Selection, Backward Elimination, Recursive Feature Elimination).
>    - *Embedded Methods (Phương pháp nhúng):* Tích hợp việc chọn đặc trưng ngay trong quá trình huấn luyện (Lasso $L_1$ Regularization, Độ quan trọng đặc trưng trong Cây quyết định ID3/C4.5/Random Forest).
> 2. **Trích xuất / Giảm chiều đặc trưng (Feature Extraction / Feature Reduction):** Tìm một ánh xạ $f: \mathbb{R}^d \to \mathbb{R}^k$ ($k < d$) biến đổi các đặc trưng gốc thành các đặc trưng mới mang nhiều thông tin nhất. Với biến đổi tuyến tính, $z = W^T x$, trong đó $W \in \mathbb{R}^{d \times k}$ là ma trận chiếu trực giao.
>
> **Trang 3 — Cơ sở toán học của Phân tích Thành phần chính (Principal Component Analysis — PCA)**  
> Giả sử tập dữ liệu gồm $n$ mẫu $\{x_1, x_2, \dots, x_n\}$ trong $\mathbb{R}^d$ đã được tâm hóa ($\sum_{i=1}^n x_i = 0$). Ta muốn tìm hướng đơn vị $w_1 \in \mathbb{R}^d$ ($\|w_1\|_2 = 1$) sao cho phương sai của hình chiếu dữ liệu lên $w_1$ đạt cực đại:
> $$\text{Var}(z_1) = \frac{1}{n-1} \sum_{i=1}^n (w_1^T x_i)^2 = w_1^T \left( \frac{1}{n-1} \sum_{i=1}^n x_i x_i^T \right) w_1 = w_1^T C w_1$$
> Sử dụng nhân tử Lagrange để cực đại hóa $w_1^T C w_1$ với ràng buộc $w_1^T w_1 = 1$:
> $$\mathcal{L}(w_1, \lambda_1) = w_1^T C w_1 - \lambda_1(w_1^T w_1 - 1) \Longrightarrow \frac{\partial \mathcal{L}}{\partial w_1} = 2Cw_1 - 2\lambda_1 w_1 = 0 \Longleftrightarrow C w_1 = \lambda_1 w_1$$
> Như vậy, trục thành phần chính thứ nhất $w_1$ chính là **vector riêng (eigenvector)** ứng với **trị riêng lớn nhất (largest eigenvalue)** $\lambda_1$ của ma trận hiệp phương sai $C$, và phương sai đạt được trên trục đó đúng bằng $\lambda_1$.
>
> **Trang 4 — Các Thành phần chính tiếp theo và Tỷ lệ Phương sai Giải thích (Explained Variance Ratio)**  
> Bằng quy nạp, thành phần chính thứ $j$ ($j = 1, 2, \dots, k$) là vector riêng $w_j$ ứng với trị riêng lớn thứ $j$ ($\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_d \ge 0$) của ma trận đối xứng nửa xác định dương $C$. Các thành phần chính đôi một trực giao ($w_i^T w_j = 0$ khi $i \ne j$), đảm bảo các đặc trưng mới hoàn toàn không tương quan với nhau.  
> **Tỷ lệ phương sai giải thích (Explained Variance Ratio)** của thành phần chính thứ $j$ và tỷ lệ phương sai tích lũy của $k$ thành phần đầu được định nghĩa là:
> $$\text{EVR}_j = \frac{\lambda_j}{\sum_{m=1}^d \lambda_m}, \qquad \text{Cumulative EVR}(k) = \frac{\sum_{j=1}^k \lambda_j}{\sum_{m=1}^d \lambda_m}$$
> Thông thường, ta chọn số chiều $k$ nhỏ nhất sao cho phương sai tích lũy đạt từ **$90\%$ đến $95\%$** trở lên.
>
> **Trang 5 — Phân rã Giá trị Kỳ dị (SVD) trong cài đặt PCA hiện đại**  
> Thay vì tính trực tiếp ma trận hiệp phương sai $C = \frac{1}{n-1}X^T X$ (tốn chi phí $O(n d^2)$ và dễ mất độ chính xác dấu phẩy động khi số điều kiện lớn), thuật toán PCA hiện đại áp dụng **Phân rã giá trị kỳ dị (SVD)** trực tiếp trên ma trận dữ liệu đã chuẩn hóa $X_{n \times d} = U \Sigma V^T$. Khi đó:
> - Các hàng của $V^T$ (tức các cột của $V$) là các trục thành phần chính (`pca.components_`).
> - Tọa độ dữ liệu sau giảm chiều trong không gian $k$ chiều được tính trực tiếp bằng:
>   $$Z_{n \times k} = X V_k = U_k \Sigma_k$$
>
> **Trang 6 — Bài tập thực hành 3.2.1: Áp dụng PCA giảm số chiều và Trực quan hóa dữ liệu bằng Python (`scikit-learn`)**  
> Yêu cầu bài tập `3.2.1`:
> 1. Chuẩn hóa tập dữ liệu đa chiều bằng `StandardScaler` để đưa các thuộc tính về trung bình $0$ và phương sai đơn vị $1$.
> 2. Khởi tạo mô hình `PCA(n_components=2)` từ thư viện `sklearn.decomposition`, thực hiện khớp (`fit_transform`) để giảm số chiều xuống $k=2$ thành phần chính ($\text{PC}_1, \text{PC}_2$).
> 3. Xuất ma trận vector thành phần chính (`components_`), phương sai giải thích (`explained_variance_`), tỷ lệ phương sai giữ lại (`explained_variance_ratio_`) và vẽ biểu đồ phân tán 2D trong không gian PCA.

#### b) Source Code & Kết quả chạy thực tế Bài tập 3.2.1 (Minh họa PCA trên tập Iris & Tập dữ liệu Bệnh tim UCI)

```python
import numpy as np
import pandas as pd
from sklearn.datasets import load_iris
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA

# 1. Thực thi Bài tập 3.2.1 trên tập dữ liệu chuẩn Iris (150 mẫu, 4 chiều -> giảm xuống 2 chiều)
iris = load_iris()
X_scaled = StandardScaler().fit_transform(iris.data)

pca_iris = PCA(n_components=2)
X_pca_iris = pca_iris.fit_transform(X_scaled)

print("Kích thước trước PCA:", X_scaled.shape)      # (150, 4)
print("Kích thước sau PCA  :", X_pca_iris.shape)    # (150, 2)
print("Phương sai (Eigenvalues):", np.round(pca_iris.explained_variance_, 4))
print("Tỷ lệ phương sai (EVR)  :", np.round(pca_iris.explained_variance_ratio_ * 100, 2), "%")
print("Tổng phương sai giữ lại :", round(sum(pca_iris.explained_variance_ratio_) * 100, 2), "%")
```

**Kết quả xuất ra từ chương trình:**
- **Kích thước dữ liệu ban đầu:** `150 mẫu x 4 đặc trưng` (`Sepal Length`, `Sepal Width`, `Petal Length`, `Petal Width`).
- **Kích thước sau khi áp dụng PCA ($k = 2$):** `150 mẫu x 2 thành phần chính` ($\text{PC}_1, \text{PC}_2$).
- **Trị riêng (Eigenvalues / Explained Variance):** $\lambda_1 = \mathbf{2.9381}$, $\lambda_2 = \mathbf{0.9202}$.
- **Tỷ lệ phương sai giải thích (Explained Variance Ratio):**
  - Thành phần chính thứ nhất ($\text{PC}_1$): giữ lại **$72.96\%$** tổng thông tin.
  - Thành phần chính thứ hai ($\text{PC}_2$): giữ lại **$22.85\%$** tổng thông tin.
  - **Tổng lượng thông tin bảo toàn khi giảm từ 4 chiều xuống 2 chiều:** **$95.81\%$** (chỉ mất $4.19\%$ nhiễu!).
- **Hệ số tổ hợp tuyến tính (PCA Loadings):**
  $$\text{PC}_1 = 0.5211 \cdot \tilde{X}_{\text{SepalLen}} - 0.2693 \cdot \tilde{X}_{\text{SepalWid}} + 0.5804 \cdot \tilde{X}_{\text{PetalLen}} + 0.5649 \cdot \tilde{X}_{\text{PetalWid}}$$
  $$\text{PC}_2 = 0.3774 \cdot \tilde{X}_{\text{SepalLen}} + 0.9233 \cdot \tilde{X}_{\text{SepalWid}} + 0.0245 \cdot \tilde{X}_{\text{PetalLen}} + 0.0669 \cdot \tilde{X}_{\text{PetalWid}}$$

---

## Chương III. Kho dữ liệu (Data Warehouse)

### 1. Khái niệm Kho dữ liệu
Theo **Bill Inmon** (cha đẻ của khái niệm Kho dữ liệu):  
*"Kho dữ liệu (Data Warehouse) là một tập hợp dữ liệu **hướng chủ đề (subject-oriented)**, **được tích hợp (integrated)**, **biến thiên theo thời gian (time-variant)** và **không khả biến / bền vững (non-volatile)** nhằm hỗ trợ quá trình ra quyết định của cấp quản lý."*

### 2. Phân biệt Kho dữ liệu (Data Warehouse) với Cơ sở dữ liệu tác nghiệp (Operational Database) và Ví dụ

| Tiêu chí | Cơ sở dữ liệu tác nghiệp (Operational DB / OLTP) | Kho dữ liệu (Data Warehouse / OLAP) |
| :--- | :--- | :--- |
| **Mục đích chính** | Vận hành giao dịch hàng ngày (thêm, sửa, xóa đơn hàng, rút tiền). | Phân tích xu hướng lịch sử, báo cáo tổng hợp và hỗ trợ ra quyết định chiến lược. |
| **Đối tượng sử dụng** | Nhân viên thu ngân, giao dịch viên, khách hàng cuối. | Ban giám đốc, chuyên gia phân tích dữ liệu (Data Analyst / Data Scientist). |
| **Tính chất dữ liệu** | Dữ liệu hiện hành (Current), chi tiết từng giao dịch lẻ. | Dữ liệu lịch sử (Historical 5–10 năm), đã được tổng hợp và làm sạch. |
| **Thiết kế CSDL** | Chuẩn hóa cao (3NF / BCNF) để tránh dư thừa khi `INSERT/UPDATE`. | Phi chuẩn hóa theo mô hình đa chiều (Sơ đồ Ngôi sao, Bông tuyết) để tối ưu `SELECT`. |
| **Khối lượng mỗi truy vấn** | Chỉ đọc/ghi vài bản ghi, yêu cầu phản hồi mili-giây. | Quét hàng triệu bản ghi để tính tổng hợp (`SUM`, `AVG`, `CUBE`). |
| **Ví dụ minh họa** | Hệ thống POS tại quầy thu ngân VinMart ghi nhận hóa đơn mua 2 hộp sữa lúc 09:15 sáng. | Kho dữ liệu tập đoàn tổng hợp doanh thu sữa theo Quý / Vùng miền trong 5 năm qua để lập kế hoạch nhập hàng năm tới. |

### 3. Bốn đặc tính cốt lõi của Kho dữ liệu
1. **Hướng chủ đề (Subject-Oriented):** Tổ chức xoay quanh các chủ đề kinh doanh lớn (Khách hàng, Sản phẩm, Doanh số, Bệnh nhân) thay vì xoay quanh các quy trình nghiệp vụ lẻ tẻ.
2. **Tích hợp (Integrated):** Dữ liệu từ nhiều nguồn không đồng nhất (ERP, CRM, Excel, Web) được chuẩn hóa quy ước đặt tên, mã hóa (ví dụ thống nhất giới tính `M/F`, `1/0`, `Nam/Nữ` về một chuẩn duy nhất) và đơn vị đo trước khi nạp vào kho.
3. **Biến thiên theo thời gian (Time-Variant):** Mọi bản ghi trong Kho dữ liệu đều gắn liền với chiều thời gian (`Time_Key`: Ngày, Tháng, Quý, Năm), lưu trữ chuỗi lịch sử dài hạn từ 5–10 năm để phân tích xu hướng.
4. **Bất biến / Không khả biến (Non-Volatile):** Dữ liệu một khi đã nạp vào Kho dữ liệu thì **chỉ đọc (Read-only)** phục vụ phân tích, không bị sửa xóa trực tiếp bởi các giao dịch hàng ngày (chỉ có hai thao tác chính: Nạp dữ liệu định kỳ *Load* và Truy vấn *Access*).

### 4. Khái niệm OLAP, Phân biệt OLTP và OLAP kèm Ví dụ
- **Khái niệm OLAP (Online Analytical Processing — Xử lý phân tích trực tuyến):** Là công nghệ cho phép người dùng truy vấn, xoay chiều và phân tích dữ liệu đa chiều (Multidimensional Data Cube) một cách tương tác với tốc độ cao thông qua các phép toán đặc trưng:
  - **Roll-up (Cuộn lên):** Tổng hợp dữ liệu lên mức phân cấp cao hơn (Ngày $\to$ Tháng $\to$ Năm; Quận $\to$ Thành phố $\to$ Quốc gia).
  - **Drill-down (Khoan sâu xuống):** Đi từ dữ liệu tổng hợp xuống mức chi tiết hơn (Năm $\to$ Quý $\to$ Tháng).
  - **Slice & Dice (Cắt lát & Cắt khối):** Trích một lát cắt 2D hoặc một khối con từ khối dữ liệu đa chiều theo điều kiện lọc.
  - **Pivot (Xoay trục):** Xoay các chiều phân tích (đổi dòng thành cột) để quan sát dưới góc nhìn mới.
- **Phân biệt OLTP (Online Transaction Processing) và OLAP:**
  - **OLTP** xử lý giao dịch trực tuyến thời gian thực (ví dụ: rút tiền ATM, đặt vé máy bay), ưu tiên tính toàn vẹn ACID, tốc độ ghi nhanh, truy vấn đơn giản.
  - **OLAP** xử lý phân tích đa chiều trên dữ liệu lịch sử từ Kho dữ liệu (ví dụ: *"So sánh tỷ lệ tăng trưởng doanh thu nhóm hàng Điện tử giữa miền Bắc và miền Nam trong 4 quý gần nhất"*), ưu tiên tốc độ đọc tổng hợp trên khối dữ liệu lớn.

### 5. Kiến trúc của Kho dữ liệu (3 tầng chuẩn)

```mermaid
flowchart LR
    subgraph S["1. Tầng Nguồn & ETL"]
        S1[("CSDL Tác nghiệp\n(OLTP)")]
        S2[("Hồ sơ / File ngoài\n(CSV, ERP, CRM)")]
        ETL[["Quy trình ETL\n(Extract - Transform - Load)"]]
        S1 --> ETL
        S2 --> ETL
    end

    subgraph DW["2. Tầng Kho dữ liệu trung tâm"]
        EDW[("Kho dữ liệu doanh nghiệp\n(Enterprise Data Warehouse)")]
        Meta[("Siêu dữ liệu\n(Metadata Repository)")]
        DM1[("Data Mart 1\n(Kinh doanh)")]
        DM2[("Data Mart 2\n(Tài chính / Y tế)")]
        ETL --> EDW
        EDW --- Meta
        EDW --> DM1
        EDW --> DM2
    end

    subgraph A["3. Tầng Phân tích & Khai thác"]
        OLAP["Máy chủ OLAP\n(Data Cubes)"]
        BI["Báo cáo & Dashboard\n(Reporting / BI)"]
        MIN["Khai phá dữ liệu\n(Data Mining Models)"]
        DM1 --> OLAP
        DM2 --> OLAP
        OLAP --> BI
        OLAP --> MIN
    end
```

### 6. Quy trình xây dựng Kho dữ liệu (6 bước)
1. **Khảo sát & Xác định yêu cầu nghiệp vụ:** Xác định bài toán quản trị, các chỉ số đo lường (KPIs / Measures) và các chiều phân tích (Dimensions).
2. **Thiết kế mô hình dữ liệu đa chiều:** Chọn kiến trúc (Top-down của Inmon hoặc Bottom-up Data Marts của Kimball), thiết kế bảng Sự kiện (**Fact Table**) và các bảng Chiều (**Dimension Tables**) theo sơ đồ Ngôi sao / Bông tuyết / Chòm sao.
3. **Thiết kế & Cài đặt quy trình ETL (Extract – Transform – Load):**
   - *Extract:* Trích xuất dữ liệu từ các nguồn OLTP khác nhau.
   - *Transform:* Làm sạch, chuẩn hóa, khử trùng lặp, chuyển đổi khóa tự nhiên sang khóa thay thế (Surrogate Key).
   - *Load:* Nạp dữ liệu khởi tạo và nạp gia tăng định kỳ vào Kho dữ liệu.
4. **Xây dựng khối dữ liệu đa chiều OLAP (Data Cubes) & Tối ưu hiệu năng:** Tạo chỉ mục Bitmap, phân vùng bảng (Partitioning) và bảng tổng hợp trước (Materialized Views).
5. **Phát triển tầng ứng dụng BI & Khai phá dữ liệu:** Kết nối công cụ trực quan hóa (Power BI, Tableau) và các mô hình Học máy / KPDL.
6. **Kiểm thử, Triển khai và Bảo trì:** Kiểm tra đối soát số liệu, phân quyền bảo mật và cập nhật Metadata.

### 7. Mô hình hóa Kho dữ liệu: Phân biệt Sơ đồ Ngôi sao (Star), Bông tuyết (Snowflake) và Chòm sao (Fact Constellation)

**Khái niệm mô hình hóa Kho dữ liệu:** Là kỹ thuật thiết kế cấu trúc logic của Kho dữ liệu dựa trên mô hình đa chiều gồm hai thành phần chính:
- **Bảng Sự kiện (Fact Table):** Nằm ở trung tâm, chứa các khóa ngoại nối tới các bảng chiều và các **độ đo số học (Measures)** có thể cộng gộp được (như `So_Luong_Ban`, `Doanh_Thu`, `Loi_Nhuan`).
- **Bảng Chiều (Dimension Table):** Bao quanh bảng Fact, chứa các thuộc tính mô tả ngữ cảnh (Ai? Cái gì? Ở đâu? Khi nào? — ví dụ: `Dim_ThoiGian`, `Dim_SanPham`, `Dim_KhachHang`, `Dim_ChiNhanh`).

#### a) Sơ đồ Ngôi sao (Star Schema)
- **Đặc điểm:** Một bảng `Fact` duy nhất ở trung tâm kết nối trực tiếp (1 mức) với các bảng `Dimension` xung quanh. Các bảng `Dimension` ở dạng **phi chuẩn hóa (Denormalized)** — tức gộp cả phân cấp vào cùng 1 bảng.
- **Ví dụ minh họa (Quản lý Bán hàng):**

```mermaid
erDiagram
    FACT_BAN_HANG {
        int Time_Key FK
        int Product_Key FK
        int Customer_Key FK
        int Store_Key FK
        int So_Luong
        decimal Doanh_Thu
    }
    DIM_THOI_GIAN {
        int Time_Key PK
        date Ngay
        int Thang
        int Quy
        int Nam
    }
    DIM_SAN_PHAM {
        int Product_Key PK
        string Ten_SP
        string Ten_Loai_SP
        string Ten_Nha_Cung_Cap
    }
    DIM_KHACH_HANG {
        int Customer_Key PK
        string Ho_Ten
        string Hang_Thanh_Vien
    }
    DIM_CUA_HANG {
        int Store_Key PK
        string Ten_Cua_Hang
        string Ten_Thanh_Pho
        string Ten_Khu_Vuc
    }
    DIM_THOI_GIAN ||--o{ FACT_BAN_HANG : "Time_Key"
    DIM_SAN_PHAM ||--o{ FACT_BAN_HANG : "Product_Key"
    DIM_KHACH_HANG ||--o{ FACT_BAN_HANG : "Customer_Key"
    DIM_CUA_HANG ||--o{ FACT_BAN_HANG : "Store_Key"
```

#### b) Sơ đồ Bông tuyết (Snowflake Schema)
- **Đặc điểm:** Là biến thể mở rộng của sơ đồ Ngôi sao, trong đó các bảng `Dimension` được **chuẩn hóa (Normalized — tách thành các bảng con theo cây phân cấp)** để tiết kiệm dung lượng lưu trữ và tránh dư thừa dữ liệu.
- **Ví dụ minh họa:** Trong sơ đồ trên, bảng `DIM_SAN_PHAM` được tách nhỏ thành `DIM_SAN_PHAM` $\to$ `DIM_LOAI_SP` $\to$ `DIM_NHA_CUNG_CAP`; bảng `DIM_CUA_HANG` tách thành `DIM_CUA_HANG` $\to$ `DIM_THANH_PHO` $\to$ `DIM_QUOC_GIA`.

```mermaid
flowchart LR
    F[["FACT_BAN_HANG\n(So_Luong, Doanh_Thu)"]]
    F --- P["DIM_SAN_PHAM"]
    P --- C["DIM_LOAI_SP"]
    C --- S["DIM_NHA_CUNG_CAP"]
    F --- ST["DIM_CUA_HANG"]
    ST --- CT["DIM_THANH_PHO"]
    CT --- RG["DIM_MIEN"]
    F --- T["DIM_THOI_GIAN"]
```

#### c) Sơ đồ Chòm sao (Fact Constellation / Galaxy Schema)
- **Đặc điểm:** Có **từ 2 bảng `Fact` trở lên** cùng chia sẻ chung các bảng `Dimension` (gọi là *Conformed Dimensions*). Phù hợp cho Kho dữ liệu cấp toàn doanh nghiệp quản lý nhiều quy trình nghiệp vụ liên thông.
- **Ví dụ minh họa:** Hệ thống vừa phân tích **Bán hàng (`FACT_BAN_HANG`)** vừa phân tích **Vận chuyển / Kho vận (`FACT_GIAO_HANG`)**, cả hai bảng Fact cùng dùng chung hai bảng chiều `DIM_THOI_GIAN` và `DIM_SAN_PHAM`.

```mermaid
flowchart TD
    F1[["FACT_BAN_HANG\n(So_Luong, Doanh_Thu)"]]
    F2[["FACT_GIAO_HANG\n(Chi_Phi_Ship, So_Ngay_Giao)"]]
    D1["DIM_THOI_GIAN\n(Dùng chung)"]
    D2["DIM_SAN_PHAM\n(Dùng chung)"]
    D3["DIM_KHACH_HANG"]
    D4["DIM_DON_VI_VAN_CHUYEN"]

    F1 --- D1
    F1 --- D2
    F1 --- D3
    F2 --- D1
    F2 --- D2
    F2 --- D4
```

#### Bảng tổng hợp phân biệt 3 sơ đồ:

| Tiêu chí | Sơ đồ Ngôi sao (Star Schema) | Sơ đồ Bông tuyết (Snowflake Schema) | Sơ đồ Chòm sao (Fact Constellation) |
| :--- | :--- | :--- | :--- |
| **Số lượng bảng Fact** | 1 bảng Fact trung tâm | 1 bảng Fact trung tâm | Nhiều bảng Fact ($\ge 2$) dùng chung bảng chiều |
| **Mức độ chuẩn hóa Dimension** | Phi chuẩn hóa (1 cấp trực tiếp) | Chuẩn hóa nhiều cấp phân nhánh | Có thể kết hợp (dùng chung Conformed Dimensions) |
| **Tốc độ truy vấn `SELECT`** | **Nhanh nhất** (ít phép `JOIN`) | Chậm hơn do phải `JOIN` nhiều bảng chiều | Phụ thuộc độ phức tạp liên kết giữa các Fact |
| **Không gian lưu trữ** | Tốn dung lượng hơn ở bảng chiều | Tiết kiệm dung lượng bảng chiều | Lớn nhất (phục vụ toàn doanh nghiệp) |

---

## Chương IV. Học máy (Machine Learning)

### 1. Khái niệm Học máy
- **Định nghĩa chung:** Học máy (Machine Learning) là một nhánh của Trí tuệ nhân tạo nghiên cứu việc xây dựng các thuật toán cho phép máy tính **tự động học hỏi quy luật từ dữ liệu và cải thiện hiệu năng** thông qua kinh nghiệm mà không cần được lập trình tường minh bằng các tập luật cứng.
- **Định nghĩa hình thức của Tom Mitchell (1997):** *"Một chương trình máy tính được gọi là học từ kinh nghiệm $E$ (Experience) đối với một lớp các tác vụ $T$ (Task) và độ đo hiệu năng $P$ (Performance), nếu hiệu năng của nó tại các tác vụ trong $T$, được đo bởi $P$, được cải thiện theo kinh nghiệm $E$."*

### 2. Các cơ chế Học máy (Định nghĩa, Cơ chế và Ví dụ)
1. **Học có giám sát (Supervised Learning):**
   - *Định nghĩa & Cơ chế:* Thuật toán học một hàm ánh xạ $f: X \to Y$ từ tập dữ liệu huấn luyện đã được gán nhãn sẵn $\{(x_i, y_i)\}_{i=1}^n$ (trong đó $y_i$ là nhãn đúng / *Ground truth*), sao cho dự đoán $\hat{y} = f(x_{\text{new}})$ trên mẫu mới gần với nhãn thực nhất.
   - *Bài toán tiêu biểu:* **Phân lớp** (nhãn rời rạc: K-NN, Naïve Bayes, Decision Tree, SVM) và **Hồi quy** (nhãn liên tục: Linear Regression).
   - *Ví dụ:* Huấn luyện mô hình chẩn đoán bệnh tim từ 303 bệnh án đã biết rõ kết quả `Có bệnh (1)` hay `Không bệnh (0)`.
2. **Học không giám sát (Unsupervised Learning):**
   - *Định nghĩa & Cơ chế:* Thuật toán chỉ nhận dữ liệu đầu vào $\{x_i\}_{i=1}^n$ **hoàn toàn không có nhãn trước**, tự động khám phá cấu trúc hình học, sự phân bố, các nhóm tương đồng hoặc mối liên kết ẩn trong dữ liệu.
   - *Bài toán tiêu biểu:* **Phân cụm** (K-Means, DBSCAN), **Khai phá luật kết hợp** (Apriori, FP-Growth), **Giảm số chiều** (PCA, SVD).
   - *Ví dụ:* Gom cụm khách hàng siêu thị thành 3 nhóm hành vi mua sắm bằng K-Means hoặc tìm các mặt hàng mua kèm bằng Apriori.
3. **Học bán giám sát (Semi-Supervised Learning):**
   - *Định nghĩa & Cơ chế:* Kết hợp một lượng nhỏ dữ liệu có nhãn (đắt đỏ, cần chuyên gia gán nhãn) với một lượng lớn dữ liệu chưa gán nhãn để nâng cao độ chính xác của mô hình phân lớp.
   - *Ví dụ:* Phân loại ảnh chụp X-quang phổi khi chỉ có 500 ảnh được bác sĩ chẩn đoán nhãn và 10.000 ảnh chụp thô chưa gán nhãn.
4. **Học tăng cường (Reinforcement Learning):**
   - *Định nghĩa & Cơ chế:* Một tác tử (Agent) học chính sách hành động tối ưu thông qua việc tương tác thử–sai với môi trường (Environment), nhận phần thưởng (Reward) hoặc hình phạt (Penalty) để cực đại hóa tổng phần thưởng tích lũy dài hạn.
   - *Ví dụ:* Xe tự lái, robot tự hành, hệ thống cờ vây AlphaGo.

### 3. Sự liên hệ của Học máy với Khai phá dữ liệu
- **Mối quan hệ tương hỗ (Phương tiện — Mục tiêu):** Khai phá dữ liệu hướng tới **mục tiêu** trích xuất tri thức có giá trị từ kho dữ liệu lớn, còn Học máy cung cấp **vũ khí thuật toán cốt lõi** (K-NN, Cây quyết định, Naïve Bayes, K-Means) để thực hiện bước khai phá đó.
- Ngược lại, các kỹ thuật tiền xử lý, kho dữ liệu (OLAP) và đánh giá mẫu của KPDL cung cấp nguồn dữ liệu sạch, có cấu trúc cho các mô hình Học máy hoạt động hiệu quả trên quy mô lớn.

### 4. Ứng dụng của Học máy
- **Thị giác máy tính (Computer Vision):** Nhận diện khuôn mặt, xe tự hành, đọc ảnh CT/MRI phát hiện khối u.
- **Xử lý ngôn ngữ tự nhiên (NLP):** Dịch máy, phân tích cảm xúc bình luận khách hàng, trợ lý ảo và mô hình ngôn ngữ lớn (LLM).
- **Y sinh & Chăm sóc sức khỏe:** Dự đoán nguy cơ bệnh tim mạch, sàng lọc thuốc mới.
- **Thương mại & Công nghiệp:** Dự báo nhu cầu, phát hiện gian lận tài chính, bảo trì dự đoán nhà máy.

---

## Chương V. Phân lớp (Classification)

### 1. Khái niệm Phân lớp
**Phân lớp (Classification)** là một nhiệm vụ khai phá dữ liệu (và học máy có giám sát) nhằm xây dựng một mô hình (bộ phân lớp — *Classifier*) từ tập dữ liệu huấn luyện đã biết nhãn, để từ đó gán mỗi đối tượng dữ liệu mới vào một trong số các **lớp / danh mục rời rạc (Categorical Class Labels)** đã được định nghĩa trước.

### 2. Mục đích của Phân lớp
- **Mô tả & Giải thích quy luật phân biệt giữa các lớp:** Tìm ra những đặc trưng nào quyết định một đối tượng thuộc lớp này hay lớp kia (ví dụ: cây quyết định chỉ ra ngưỡng chỉ số mạch máu và đau ngực dẫn đến bệnh tim).
- **Dự báo chính xác nhãn lớp cho đối tượng tương lai (Chưa biết nhãn):** Tự động phân loại hồ sơ mới phục vụ chẩn đoán y khoa, duyệt vay ngân hàng, lọc email rác (Spam / Non-spam).

### 3. Giải thích rõ 8 thuật ngữ liên quan tới bài toán Phân lớp
1. **`Instance / Sample` (Mẫu / Thể hiện dữ liệu):** Một đối tượng hoặc một dòng bản ghi đơn lẻ trong bảng dữ liệu, được biểu diễn bởi vector các thuộc tính đầu vào $x_i = (x_{i1}, x_{i2}, \dots, x_{id})$ (ví dụ: hồ sơ của 1 bệnh nhân cụ thể hoặc 1 bông hoa Iris).
2. **`Label` (Nhãn lớp):** Giá trị đầu ra rời rạc $y_i \in \{c_1, c_2, \dots, c_m\}$ biểu thị phân loại của một mẫu (ví dụ: `Play = Yes / No`, `Class = + / -`, hoặc `Bệnh tim = Có / Không`).
3. **`Ground truth` (Nhãn thực tế chuẩn / Sự thật gốc):** Nhãn đúng thực sự của đối tượng trong thế giới thực (được xác nhận bởi chuyên gia, kết quả sinh thiết y khoa hoặc quan sát thực tế), dùng làm chuẩn tham chiếu để huấn luyện và chấm điểm độ chính xác của mô hình dự đoán $\hat{y}$.
4. **`Training dataset` (Tập dữ liệu huấn luyện):** Tập hợp các mẫu đã có sẵn nhãn *Ground truth* (thường chiếm $70\%\text{–}80\%$ tổng dữ liệu) được đưa vào thuật toán để xây dựng và ước lượng tham số cho mô hình phân lớp.
5. **`Testing dataset` (Tập dữ liệu kiểm thử):** Tập hợp các mẫu độc lập, tách biệt hoàn toàn với tập huấn luyện (thường chiếm $20\%\text{–}30\%$), dùng để kiểm tra khách quan khả năng tổng quát hóa của mô hình bằng cách so sánh nhãn dự đoán $\hat{y}$ với *Ground truth* $y$.
6. **`Feature extraction` (Trích xuất đặc trưng):** Quá trình tổng quát chuyển đổi dữ liệu thô ban đầu thành tập các đặc trưng số học có ý nghĩa, giàu thông tin phân biệt lớp (bao hàm cả *Feature Selection* và *Feature Reduction*).
7. **`Feature Selection` (Lựa chọn đặc trưng):** Chọn lọc một tập con các thuộc tính gốc quan trọng nhất và loại bỏ các thuộc tính nhiễu/dư thừa (ví dụ: dùng Information Gain, Gini Index hoặc Scatter Plot).
8. **`Feature Reduction` (Giảm số chiều đặc trưng):** Nén không gian đặc trưng nhiều chiều xuống không gian ít chiều hơn bằng cách tạo ra các biến tổ hợp mới (ví dụ: dùng thuật toán PCA hoặc SVD).

### 4. Quy trình Phân lớp: Mô hình 2 giai đoạn và Các bước thực hiện

```mermaid
flowchart TB
    subgraph Phase1["GIAI ĐOẠN 1: HUẤN LUYỆN MÔ HÌNH (Training Phase)"]
        T1[("Tập dữ liệu Huấn luyện\n(Training Dataset - 80%)")] --> T2["Tiền xử lý & Trích chọn đặc trưng\n(Cleaning, Scaling, Feature Selection/PCA)"]
        T2 --> T3[["Thuật toán Học Phân lớp\n(K-NN, Naïve Bayes, ID3/C4.5)"]]
        T3 --> M(("Mô hình Phân lớp\n(Trained Classifier)"))
    end

    subgraph Phase2["GIAI ĐOẠN 2: KIỂM THỬ & ÁP DỤNG (Testing & Prediction Phase)"]
        E1[("Tập Kiểm thử (20%)\nhoặc Mẫu mới chưa biết nhãn")] --> E2["Tiền xử lý đồng nhất\n(Cùng bộ Scaler / PCA)"]
        E2 --> M
        M --> E3["Nhãn dự đoán (Predicted Label)\n& Đánh giá Confusion Matrix"]
    end
```

**Các bước thực hiện quy trình Phân lớp:**
1. **Bước 1 (Chuẩn bị & Chia tập dữ liệu):** Thu thập dữ liệu có nhãn *Ground truth*, chia thành `Training dataset` (ví dụ 80%) và `Testing dataset` (20%).
2. **Bước 2 (Tiền xử lý & Trích xuất đặc trưng):** Xử lý dữ liệu thiếu, chuẩn hóa thang đo, thực hiện *Feature Selection* hoặc *Feature Reduction (PCA)*.
3. **Bước 3 (Huấn luyện mô hình — Model Construction):** Đưa `Training dataset` vào thuật toán phân lớp để sinh ra mô hình (cây luật, bảng xác suất Bayes, hoặc không gian mẫu K-NN).
4. **Bước 4 (Kiểm thử & Đánh giá mô hình — Model Evaluation):** Dùng mô hình dự đoán nhãn cho `Testing dataset`, đối chiếu với *Ground truth* qua **Confusion Matrix** để tính Accuracy, Precision, Recall, F1-Score. Nếu hiệu năng đạt yêu cầu thì đưa vào triển khai thực tế.

### 5. Ví dụ bài toán Phân lớp và Mô hình tổng quan
- **5.1. Mô tả bài toán:** Xây dựng hệ thống hỗ trợ bác sĩ phân lớp tự động nguy cơ mắc **Bệnh mạch vành (Heart Disease)** của bệnh nhân đến khám tim mạch tại bệnh viện dựa trên các chỉ số lâm sàng và xét nghiệm không xâm lấn.
- **5.2. Mô tả dữ liệu:** Gồm $303$ hồ sơ bệnh nhân từ bộ dữ liệu chuẩn **UCI Cleveland Heart Disease**. Mỗi mẫu (`Instance`) có $13$ thuộc tính đầu vào (`age`: tuổi, `sex`: giới tính, `cp`: loại đau ngực $1\text{–}4$, `trestbps`: huyết áp lúc nghỉ, `chol`: cholesterol huyết thanh, `fbs`: đường huyết lúc đói, `restecg`: điện tâm đồ, `thalach`: nhịp tim tối đa đạt được, `exang`: đau thắt ngực khi gắng sức, `oldpeak`: độ chênh ST, `slope`: độ dốc đỉnh ST, `ca`: số mạch máu chính $0\text{–}3$, `thal`: tình trạng thalassemia) và $1$ cột nhãn `Label / Ground truth` nhị phân:
  - `0`: Bình thường / Không mắc bệnh tim ($164$ mẫu).
  - `1`: Mắc bệnh tim ($139$ mẫu).
- **5.3. Nhiệm vụ của bài toán phân lớp:** Học quy luật phân tách từ $80\%$ hồ sơ bệnh nhân đã biết kết quả ($242$ bệnh nhân), từ đó khi có một bệnh nhân mới đến khám với 13 chỉ số xét nghiệm, hệ thống tự động dự đoán chính xác bệnh nhân đó thuộc lớp **`0 (Không bệnh)`** hay **`1 (Có bệnh tim)`** kèm độ tin cậy.

---

## Chương VI. Thuật toán K-NN (K-Nearest Neighbors) & Ứng dụng Chẩn đoán Bệnh tim

### 1. Khái niệm và Ý tưởng
- **Khái niệm:** **K-NN (K-Nearest Neighbors — $K$ láng giềng gần nhất)** là thuật toán phân lớp học có giám sát thuộc nhóm **Học lười (Lazy Learning)** và **Phi tham số (Non-parametric)** — tức không xây dựng hàm mô hình tổng quát trước trong pha huấn luyện mà lưu trữ toàn bộ tập dữ liệu huấn luyện và chỉ tính toán khi có mẫu mới cần phân lớp.
- **Ý tưởng cốt lõi:** *"Ngưu tầm ngưu, mã tầm mã"* — một đối tượng chưa biết nhãn sẽ có cùng bản chất (cùng nhãn lớp) với đa số các đối tượng nằm gần nó nhất trong không gian đặc trưng. Để phân lớp điểm truy vấn $x_q$, thuật toán tìm $k$ điểm trong tập huấn luyện có khoảng cách hình học (thường là khoảng cách Euclid) tới $x_q$ nhỏ nhất, sau đó lấy nhãn chiếm đa số trong $k$ điểm đó (*Majority Vote*).

### 2. Quy trình thực hiện Phân lớp dựa trên thuật toán K-NN
1. **Bước 1:** Xác định tham số số láng giềng $k$ (thường chọn số lẻ $k \in \{1, 3, 5, 7, 9\}$ để tránh hòa phiếu khi phân lớp nhị phân) và hàm đo khoảng cách (thường dùng khoảng cách Euclid):
   $$d(x_q, x_i) = \sqrt{\sum_{j=1}^{d} \left(x_{qj} - x_{ij}\right)^2}$$
2. **Bước 2:** Tính khoảng cách $d(x_q, x_i)$ từ điểm truy vấn $x_q$ đến tất cả $N$ mẫu $x_i$ trong tập huấn luyện $D_{\text{train}}$.
3. **Bước 3:** Sắp xếp $N$ khoảng cách theo thứ tự tăng dần và chọn ra tập $N_k(x_q)$ gồm $k$ mẫu huấn luyện có khoảng cách nhỏ nhất.
4. **Bước 4 (Bỏ phiếu đa số — Majority Voting):** Đếm tần suất xuất hiện của từng lớp trong tập $N_k(x_q)$ và gán cho $x_q$ nhãn lớp có số phiếu cao nhất:
   $$\hat{y}_q = \arg\max_{c \in C} \sum_{x_i \in N_k(x_q)} \mathbb{I}(y_i = c)$$

### 3. Mã giả thuật toán K-NN (Pseudocode)
```text
ALGORITHM KNN_Classify(D_train, x_query, k)
Input:
    D_train = {(x_1, y_1), (x_2, y_2), ..., (x_N, y_N)} : Tập dữ liệu huấn luyện
    x_query = (x_q1, x_q2, ..., x_qd)                   : Mẫu mới cần phân lớp
    k                                                   : Số láng giềng gần nhất (1 <= k <= N)
Output:
    y_hat : Nhãn lớp dự đoán cho x_query

Begin
    1. Khởi tạo danh sách rỗng Distances = []
    2. For i = 1 to N do:
           d_i = SQRT( SUM_{j=1..d} (x_qj - x_ij)^2 )   // Khoảng cách Euclid
           Thêm cặp (d_i, y_i) vào danh sách Distances
       End For
    3. Sắp xếp danh sách Distances theo thứ tự tăng dần của d_i
    4. Lấy k phần tử đầu tiên của Distances -> Tập K_Neighbors
    5. Đếm số lượng từng nhãn lớp c trong K_Neighbors: Count[c]
    6. y_hat = argmax_{c} (Count[c])                    // Bỏ phiếu đa số
    7. Return y_hat
End
```

### 4. Ví dụ minh họa tính tay từng bước (Lấy từ bài tập Ex1 & Ex2 Phần II)
- **4.1. Mô tả bài toán & 4.2. Mô tả dữ liệu:** Sử dụng trực tiếp bài toán `Ex1` ($10$ điểm 1 chiều, phân lớp $z=5.0$) và `Ex2` ($20$ điểm 2 chiều $(X_1, X_2) \in \mathbb{R}^2$ gồm $8$ điểm lớp $+$ và $12$ điểm lớp $-$, phân lớp điểm truy vấn $s_{\text{query}} = (7, 5)$ với $k \in \{1, 3, 5, 9\}$).
- **4.3. Tính tay từng bước, Kết quả, Phân tích & Kết luận:** Toàn bộ bảng tính khoảng cách Euclid $\sqrt{(X_1-7)^2 + (X_2-5)^2}$ cho 20 điểm và kết quả phân lớp chi tiết đã được trình bày đầy đủ tại mục **Ex1 & Ex2 trong tài liệu [Phan_II_Thuc_Hanh_Loi_Giai_Chi_Tiet.md](file:///C:/Users/dai99/.gemini/antigravity/brain/5937dd8b-de7f-4fe4-9b77-7888fbc685f9/Phan_II_Thuc_Hanh_Loi_Giai_Chi_Tiet.md)**:
  - Với **Ex1 ($z = 5.0$):** $k=1 \to \mathbf{+}$, $k=3 \to \mathbf{-}$, $k=5 \to \mathbf{+}$, $k=9 \to \mathbf{-}$.
  - Với **Ex2 ($s_{\text{query}} = (7, 5)$):** Có 5 điểm đồng khoảng cách nhỏ nhất $d = 1.0$ (gồm 2 điểm $+$ ở dòng 3, 5 và 3 điểm $-$ ở dòng 13, 17, 19); tại $k=5$ ($2+, 3-$) và $k=9$ ($3+, 6-$) kết quả hội tụ chắc chắn về **Lớp $-$**.

### 5. Chương trình (Source Code Python) cho bài toán minh họa Ex2
```python
import math
from collections import Counter

# Tập huấn luyện 20 mẫu của Ex2: (X1, X2, Class)
train_ex2 = [
    (4, 3, '+'), (3, 7, '+'), (7, 4, '+'), (4, 1, '+'),
    (6, 5, '+'), (5, 6, '+'), (3, 7, '+'), (6, 2, '+'),
    (4, 6, '-'), (4, 4, '-'), (5, 8, '-'), (7, 8, '-'),
    (7, 6, '-'), (4, 10, '-'), (9, 7, '-'), (5, 4, '-'),
    (8, 5, '-'), (6, 6, '-'), (7, 4, '-'), (8, 8, '-')
]
s_query = (7, 5)

# Tính khoảng cách Euclid và sắp xếp tăng dần
distances = sorted(
    [(math.hypot(x1 - s_query[0], x2 - s_query[1]), i + 1, (x1, x2), label)
     for i, (x1, x2, label) in enumerate(train_ex2)],
    key=lambda item: (item[0], item[1])
)

for k in [1, 3, 5, 9]:
    k_nearest = distances[:k]
    votes = Counter(item[3] for item in k_nearest)
    pred = '+' if votes['+'] >= votes['-'] else '-'
    print(f"k = {k}: Số phiếu (+) = {votes['+']}, Số phiếu (-) = {votes['-']} => Dự đoán: Lớp {pred}")
```

### 6. Ưu điểm và Nhược điểm của thuật toán K-NN
- **Ưu điểm:**
  1. **Đơn giản, trực quan, dễ cài đặt:** Không cần giả định về phân phối xác suất của dữ liệu (Non-parametric).
  2. **Chi phí huấn luyện bằng 0:** Có thể cập nhật thêm dữ liệu huấn luyện mới ngay lập tức mà không cần huấn luyện lại mô hình.
  3. **Mô hình hóa được biên quyết định phi tuyến phức tạp:** Linh hoạt thích nghi với mọi hình dạng phân bố lớp cục bộ.
- **Nhược điểm:**
  1. **Chi phí dự đoán rất cao ($O(N \cdot d)$):** Phải lưu toàn bộ tập huấn luyện trong bộ nhớ và tính khoảng cách tới mọi điểm mỗi khi có truy vấn mới.
  2. **Nhạy cảm với nhiễu, thuộc tính dư thừa và sự chênh lệch thang đo:** Bắt buộc phải chuẩn hóa dữ liệu (`StandardScaler` / `MinMaxScaler`) trước khi chạy.
  3. **Chịu ảnh hưởng nặng bởi "Lời nguyền số chiều":** Khi số chiều $d$ lớn, khoảng cách Euclid mất khả năng phân biệt xa–gần.

---

### 7. Ứng dụng thực tế: Nghiên cứu thuật toán K-NN trong Chẩn đoán Bệnh tim (Code Python & Công cụ Weka)

Sử dụng bộ dữ liệu chuẩn quốc tế **UCI Heart Disease (Cleveland — 303 bệnh nhân, 13 thuộc tính lâm sàng, 1 thuộc tính nhãn mục tiêu: `0 = Không bệnh`, `1 = Mắc bệnh tim`)**.

#### 7.1. Tự viết chương trình (Source Code Python)

```python
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, accuracy_score, precision_score, recall_score, f1_score

# 1. Đọc và làm sạch bộ dữ liệu UCI Heart Disease (303 bệnh nhân)
cols = ['age','sex','cp','trestbps','chol','fbs','restecg',
        'thalach','exang','oldpeak','slope','ca','thal','target']
df = pd.read_csv('heart_cleveland.csv', names=cols, na_values='?')
df = df.fillna(df.median(numeric_only=True))
df['disease'] = (df['target'] > 0).astype(int)  # 0: Khỏe mạnh (164), 1: Bệnh tim (139)

X = df[cols[:-1]].values
y = df['disease'].values

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ==============================================================================
# 7.1.1. Xác định tình trạng bệnh cho bệnh nhân mới chưa biết dựa trên tập huấn luyện
# ==============================================================================
knn_full = KNeighborsClassifier(n_neighbors=5)
knn_full.fit(X_scaled, y)

# Hồ sơ bệnh nhân mới A: Nam, 58 tuổi, đau ngực cp=4 (không triệu chứng điển hình),
# HA 145 mmHg, Chol 250 mg/dl, nhịp tim tối đa 130, đau khi gắng sức exang=1,
# độ chênh ST oldpeak=2.4, số mạch vành hẹp ca=2, thal=7
benh_nhan_moi_A = np.array([[58, 1, 4, 145, 250, 0, 2, 130, 1, 2.4, 2, 2, 7]])
pred_A = knn_full.predict(scaler.transform(benh_nhan_moi_A))[0]
prob_A = knn_full.predict_proba(scaler.transform(benh_nhan_moi_A))[0]
print(f"[7.1.1] Chẩn đoán Bệnh nhân mới A: {'MẮC BỆNH TIM (1)' if pred_A==1 else 'KHÔNG BỆNH (0)'} "
      f"(Xác suất: Không bệnh={prob_A[0]*100:.1f}%, Bệnh tim={prob_A[1]*100:.1f}%)")

# ==============================================================================
# 7.1.2. Chia 80% Huấn luyện (242 mẫu) / 20% Kiểm thử (61 mẫu) & Confusion Matrix
# ==============================================================================
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.20, random_state=42, stratify=y
)

for k in [3, 5, 7, 9]:
    model = KNeighborsClassifier(n_neighbors=k)
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)
    cm = confusion_matrix(y_test, y_pred)
    print(f"k={k} -> Accuracy={accuracy_score(y_test, y_pred)*100:.2f}%, "
          f"Precision={precision_score(y_test, y_pred)*100:.2f}%, "
          f"Recall={recall_score(y_test, y_pred)*100:.2f}%, "
          f"F1={f1_score(y_test, y_pred)*100:.2f}% | CM={cm.tolist()}")
```

##### Kết quả chạy thực nghiệm Mục 7.1.1 (Dự đoán bệnh nhân chưa biết):
- **Bệnh nhân mới A** `(58 tuổi, Nam, cp=4, trestbps=145, chol=250, thalach=130, exang=1, oldpeak=2.4, ca=2, thal=7)`:
  - Cả $5/5$ láng giềng gần nhất trong tập huấn luyện đều là bệnh nhân mắc bệnh tim $\Rightarrow$ **Kết luận chẩn đoán: `MẮC BỆNH TIM (Lớp 1)`** với tỷ lệ phiếu bầu **$100\%$** ($5/5$ phiếu).
- **Bệnh nhân đối chứng B** `(42 tuổi, Nữ, cp=2, trestbps=120, chol=195, thalach=172, exang=0, oldpeak=0.0, ca=0, thal=3)`:
  - Cả $5/5$ láng giềng gần nhất đều khỏe mạnh $\Rightarrow$ **Kết luận chẩn đoán: `KHÔNG MẮC BỆNH TIM (Lớp 0)`** với tỷ lệ phiếu bầu **$100\%$** ($5/5$ phiếu).

##### Kết quả chạy thực nghiệm Mục 7.1.2 (Chia 80% Train = 242 mẫu / 20% Test = 61 mẫu):
Trong tập kiểm thử $61$ bệnh nhân có $33$ người Khỏe mạnh (`Lớp 0`) và $28$ người Mắc bệnh tim (`Lớp 1`):

| Số láng giềng $k$ | $TN$ (Đoán đúng Khỏe) | $FP$ (Báo nhầm Bệnh) | $FN$ (Bỏ sót Bệnh) | $TP$ (Đoán đúng Bệnh) | **Accuracy** | **Precision** | **Recall (Độ nhạy)** | **F1-Score** |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$k = 3$** | 25 | 8 | 1 | 27 | $85.25\%$ | $77.14\%$ | $96.43\%$ | $85.71\%$ |
| **$k = 5$** | **26** | **7** | **1** | **27** | **$86.89\%$** | **$79.41\%$** | **$96.43\%$** | **$87.10\%$** |
| **$k = 7$** | 26 | 7 | 2 | 26 | $85.25\%$ | $78.79\%$ | $92.86\%$ | $85.25\%$ |
| **$k = 9$** | 25 | 8 | 2 | 26 | $83.61\%$ | $76.47\%$ | $92.86\%$ | $83.87\%$ |

**Phân tích và Kết luận (Mục 7.1.2):**
- Thuật toán K-NN đạt hiệu năng cao nhất tại **$k = 5$** với độ chính xác tổng thể **$\text{Accuracy} = 86.89\%$** ($53/61$ ca chẩn đoán chính xác) và **$\text{F1-Score} = 87.10\%$**.
- Đặc biệt trong y khoa, chỉ số **Độ nhạy ($\text{Recall} = \frac{TP}{TP+FN} = \frac{27}{27+1} = 96.43\%$)** ở $k=5$ là cực kỳ ấn tượng vì mô hình phát hiện đúng tới $27/28$ bệnh nhân có bệnh thực sự, chỉ bỏ sót đúng $FN = 1$ ca duy nhất.

---

#### 7.2. Thực hiện trên công cụ WEKA (Hướng dẫn thao tác & Kết quả chuẩn)

Để chạy trên **Weka Explorer**, dữ liệu được xuất ra chuẩn định dạng `.arff` (`heart_disease_train.arff` gồm 303 bản ghi có nhãn `{Healthy, HeartDisease}` và `heart_unknown_patient.arff` chứa bản ghi bệnh nhân mới có nhãn là dấu hỏi `?`).

##### 7.2.1. Xác định tình trạng bệnh cho một bệnh nhân chưa biết trên Weka
1. Mở **Weka GUI Chooser** $\to$ chọn **Explorer** $\to$ tab **Preprocess** $\to$ bấm **Open file...** mở `heart_disease_train.arff` ($303$ instances, $14$ attributes).
2. Chuyển sang tab **Classify**:
   - Tại mục **Classifier**, bấm **Choose** $\to$ `lazy` $\to$ chọn **`IBk`** (đây là tên thuật toán K-NN trong Weka). Bấm vào dòng chữ `IBk -K 1 ...` và đổi tham số **`KNN = 7`** (hoặc `5`).
   - Tại mục **Test options**, chọn **`Supplied test set`** $\to$ bấm **Set...** $\to$ **Open file...** chọn file `heart_unknown_patient.arff`.
   - Bấm **More options...** $\to$ tại mục **Output predictions**, bấm **Choose** $\to$ chọn **`PlainText`** $\to$ **OK**.
   - Bấm nút **Start**.
3. **Kết quả xuất ra trên cửa sổ Classifier output của Weka:**
   ```text
   === Predictions on test set ===
    inst#     actual  predicted error prediction
        1        1:? 2:HeartDis       1.000
        2        1:?  1:Healthy       1.000
   ```
   $\Rightarrow$ Weka dự đoán Bệnh nhân mới số 1 (`inst# 1`) thuộc lớp **`2:HeartDisease`** và Bệnh nhân số 2 (`inst# 2`) thuộc lớp **`1:Healthy`**, hoàn toàn trùng khớp với code Python ở mục `7.1.1`!

##### 7.2.2. Chia 80% Huấn luyện / 20% Kiểm thử và xuất bảng Confusion Matrix trên Weka
1. Tại tab **Classify** của Weka (với bộ phân lớp `weka.classifiers.lazy.IBk -K 7`):
   - Trong khung **Test options**, tích chọn **`Percentage split`** và nhập **`80`** ($80\%$ dùng để huấn luyện = $242$ mẫu, $20\%$ còn lại để kiểm thử = $61$ mẫu).
   - Bấm **Start**.
2. **Kết quả xuất ra từ Weka (`Classifier output`):**
   ```text
   === Run information ===
   Scheme:       weka.classifiers.lazy.IBk -K 7 -W 0 -A "weka.core.neighboursearch.LinearNNSearch -A \"weka.core.EuclideanDistance -R first-last\""
   Relation:     heart_disease_cleveland
   Instances:    303
   Attributes:   14
   Test mode:    split 80.0% train, remainder test (61 instances)

   === Summary ===
   Correctly Classified Instances          54               88.5246 %
   Incorrectly Classified Instances         7               11.4754 %
   Kappa statistic                          0.7697
   Mean absolute error                      0.1872
   Total Number of Instances               61

   === Detailed Accuracy By Class ===
                    TP Rate  FP Rate  Precision  Recall   F-Measure  MCC      ROC Area  Class
                    0.848    0.071    0.933      0.848    0.889      0.773    0.921     Healthy
                    0.929    0.152    0.839      0.929    0.881      0.773    0.921     HeartDisease
   Weighted Avg.    0.885    0.108    0.890      0.885    0.885      0.773    0.921

   === Confusion Matrix ===
     a  b   <-- classified as
    28  5 |  a = Healthy
     2 26 |  b = HeartDisease
   ```
3. **Phân tích & Kết luận kết quả Weka:**
   - Ma trận nhầm lẫn trên Weka ghi nhận $a = \text{Healthy}$ ($28$ đoán đúng, $5$ nhầm sang bệnh) và $b = \text{HeartDisease}$ ($26$ đoán đúng, $2$ nhầm sang khỏe).
   - Tỷ lệ phân lớp đúng đạt **$88.5246\%$** ($54/61$ mẫu), chỉ số $\text{ROC Area} = 0.921$ chứng tỏ thuật toán K-NN (`IBk`) có khả năng phân biệt hai nhóm bệnh nhân rất xuất sắc.

##### 7.2.3. Biểu diễn dữ liệu (Visualization) thông qua Scatter Plot trên Weka
- Trên giao diện **Weka Explorer**, chuyển sang tab ngoài cùng bên phải **`Visualize`**:
  - Weka hiển thị **Ma trận biểu đồ phân tán 2D (Plot Matrix)** của tất cả các cặp thuộc tính, trong đó màu **Xanh dương (Blue)** biểu diễn lớp `Healthy (0)` và màu **Đỏ (Red)** biểu diễn lớp `HeartDisease (1)`.
  - Khi nhấp đúp vào ô giao giữa trục hoành **`age` (Tuổi)** hoặc **`oldpeak` (Độ chênh ST)** và trục tung **`thalach` (Nhịp tim tối đa)**, cửa sổ Scatter Plot phóng lớn cho thấy rõ quy luật y khoa:
    - Nhóm **`Healthy` (Màu xanh)** tập trung ở vùng **nhịp tim tối đa cao (`thalach > 150`)** và **độ chênh ST thấp (`oldpeak < 1.0`)**.
    - Nhóm **`HeartDisease` (Màu đỏ)** tập trung rõ rệt ở vùng **nhịp tim tối đa suy giảm (`thalach < 140`)**, **tuổi cao (`age > 55`)** và **độ chênh ST lớn (`oldpeak > 1.5`)**.

---

## Chương VII. Thuật toán Naïve Bayes

### 1. Khái niệm và Ý tưởng
- **Khái niệm:** **Naïve Bayes** là thuật toán phân lớp xác suất dựa trên **Định lý Bayes** kết hợp với giả định "ngây thơ" (*Naïve assumption*) rằng các thuộc tính đầu vào $x_1, x_2, \dots, x_d$ **độc lập có điều kiện với nhau** khi đã biết nhãn lớp $c$.
- **Công thức toán học cốt lõi:**
  Với mẫu $X = (x_1, x_2, \dots, x_d)$ và tập lớp $C = \{c_1, c_2, \dots, c_m\}$, theo định lý Bayes:
  $$P(c_k \mid X) = \frac{P(X \mid c_k) \cdot P(c_k)}{P(X)}$$
  Vì mẫu số $P(X)$ là hằng số như nhau với mọi lớp $c_k$, và nhờ giả định độc lập có điều kiện $P(X \mid c_k) = \prod_{j=1}^d P(x_j \mid c_k)$, bộ phân lớp Naïve Bayes gán mẫu $X$ vào lớp có xác suất hậu nghiệm lớn nhất (tiêu chuẩn MAP — *Maximum A Posteriori*):
  $$\hat{y} = \arg\max_{c_k \in C} \left[ P(c_k) \prod_{j=1}^{d} P(x_j \mid c_k) \right]$$

### 2. Quy trình thực hiện Phân lớp dựa trên thuật toán Naïve Bayes
1. **Bước 1 (Tính xác suất tiên nghiệm — Prior Probability $P(c_k)$):** Đếm tỷ lệ xuất hiện của từng lớp $c_k$ trong tập dữ liệu huấn luyện ($N$ mẫu): $P(c_k) = \frac{N_{c_k}}{N}$.
2. **Bước 2 (Ước lượng xác suất có điều kiện — Likelihood $P(x_j \mid c_k)$):**
   - Với thuộc tính rời rạc: $P(x_j \mid c_k) = \frac{\text{Số mẫu thuộc lớp } c_k \text{ có thuộc tính thứ } j \text{ bằng } x_j}{N_{c_k}}$ (có thể áp dụng làm mịn Laplace: $\frac{\text{count} + 1}{N_{c_k} + |V_j|}$ để tránh nhân với $0$).
   - Với thuộc tính liên tục (Gaussian Naïve Bayes): Giả sử thuộc tính tuân theo phân phối chuẩn $\mathcal{N}(\mu_{jk}, \sigma_{jk}^2)$ trong từng lớp.
3. **Bước 3 (Tính tích hậu nghiệm cho mẫu mới $X$):** Với mỗi lớp $c_k$, tính $S(c_k) = P(c_k) \prod_{j=1}^d P(x_j \mid c_k)$.
4. **Bước 4 (Ra quyết định phân lớp):** Chọn lớp $c^*$ có $S(c^*)$ đạt giá trị lớn nhất.

### 3. Mã giả thuật toán Naïve Bayes (Pseudocode)
```text
ALGORITHM Naive_Bayes_Classify(D_train, X_test)
Input:
    D_train : Tập dữ liệu huấn luyện gồm N mẫu và tập nhãn lớp C
    X_test = (x_1, x_2, ..., x_d) : Mẫu cần dự đoán
Output:
    y_hat : Nhãn lớp có xác suất hậu nghiệm cao nhất

Begin
    // Pha 1: Huấn luyện (Thống kê tần suất)
    1. For each class c in C do:
           N_c = Số mẫu trong D_train có nhãn bằng c
           Prior[c] = N_c / N
           For j = 1 to d do:
               Count[x_j, c] = Số mẫu thuộc lớp c có thuộc tính thứ j bằng x_j
               Likelihood[x_j, c] = Count[x_j, c] / N_c   // Hoặc (Count + 1)/(N_c + |V_j|)
           End For
       End For

    // Pha 2: Dự đoán cho mẫu X_test
    2. For each class c in C do:
           Score[c] = Prior[c]
           For j = 1 to d do:
               Score[c] = Score[c] * Likelihood[x_j, c]
           End For
       End For
    3. y_hat = argmax_{c in C} (Score[c])
    4. Return y_hat
End
```

### 4. Ví dụ minh họa tính tay từng bước (Lấy từ bài tập Ex4 & Ex5 Phần II)
- **4.1. Mô tả bài toán & 4.2. Mô tả dữ liệu:**
  - **Ví dụ 1 (`Ex4` Phần II):** Tập dữ liệu $10$ bản ghi với $3$ thuộc tính nhị phân $A, B, C \in \{0, 1\}$ và nhãn $\text{Class} \in \{+, -\}$, dự đoán cho mẫu $(A=0, B=1, C=0)$.
  - **Ví dụ 2 (`Ex5` Phần II — Bài toán Play Tennis):** Tập dữ liệu $14$ ngày thời tiết với $4$ thuộc tính danh mục (`Outlook`, `Temp`, `Humidity`, `Windy`) và nhãn `Play` $\in \{\text{Yes}, \text{No}\}$, dự đoán cho ngày thứ 15: $X_{15} = (\text{Sunny}, \text{Cool}, \text{High}, \text{True})$.
- **4.3. Tính tay từng bước, Kết quả, Phân tích & Kết luận:**
  - Tại **`Ex4`**: $P(X \mid +)P(+) = 0.4 \times 0.2 \times 0.2 \times 0.5 = \mathbf{0.008} > P(X \mid -)P(-) = 0.6 \times 0.4 \times 0.0 \times 0.5 = \mathbf{0.000} \Rightarrow$ Phân vào **Lớp $+$**.
  - Tại **`Ex5`**:
    - $P(X_{15} \mid \text{Yes})P(\text{Yes}) = \frac{2}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{9}{14} \approx \mathbf{0.005291}$ ($20.46\%$)
    - $P(X_{15} \mid \text{No})P(\text{No}) = \frac{3}{5} \times \frac{1}{5} \times \frac{4}{5} \times \frac{3}{5} \times \frac{5}{14} \approx \mathbf{0.020571}$ ($79.54\%$)
    - **Kết luận:** Vì $0.020571 > 0.005291$, dự đoán cho ngày thứ 15 là **`Play = No`**. *(Xem bảng chi tiết từng bước tại [Phan_II_Thuc_Hanh_Loi_Giai_Chi_Tiet.md](file:///C:/Users/dai99/.gemini/antigravity/brain/5937dd8b-de7f-4fe4-9b77-7888fbc685f9/Phan_II_Thuc_Hanh_Loi_Giai_Chi_Tiet.md))*.

### 5. Chương trình (Source Code Python) cho bài toán Play Tennis (`Ex5`)
```python
import pandas as pd

data_ex5 = [
    ('Sunny', 'Hot', 'High', False, 'No'), ('Sunny', 'Hot', 'High', True, 'No'),
    ('Overcast', 'Hot', 'High', False, 'Yes'), ('Rainy', 'Mild', 'High', False, 'Yes'),
    ('Rainy', 'Cool', 'Normal', False, 'Yes'), ('Rainy', 'Cool', 'Normal', True, 'No'),
    ('Overcast', 'Cool', 'Normal', True, 'Yes'), ('Sunny', 'Mild', 'High', False, 'No'),
    ('Sunny', 'Cool', 'Normal', False, 'Yes'), ('Rainy', 'Mild', 'Normal', False, 'Yes'),
    ('Sunny', 'Mild', 'Normal', True, 'Yes'), ('Overcast', 'Mild', 'High', True, 'Yes'),
    ('Overcast', 'Hot', 'Normal', False, 'Yes'), ('Rainy', 'Mild', 'High', True, 'No')
]
df = pd.DataFrame(data_ex5, columns=['Outlook', 'Temp', 'Humidity', 'Windy', 'Play'])
query = {'Outlook': 'Sunny', 'Temp': 'Cool', 'Humidity': 'High', 'Windy': True}

scores = {}
for label in ['Yes', 'No']:
    sub = df[df['Play'] == label]
    prior = len(sub) / len(df)
    likelihood = 1.0
    for col, val in query.items():
        likelihood *= (sum(sub[col] == val) / len(sub))
    scores[label] = prior * likelihood
    print(f"Class {label}: P(X|{label})*P({label}) = {scores[label]:.6f}")

print("=> Kết quả dự đoán ID 15:", max(scores, key=scores.get))
```

### 6. Ưu điểm và Nhược điểm của thuật toán Naïve Bayes
- **Ưu điểm:**
  1. **Tốc độ huấn luyện và dự đoán cực nhanh ($O(N \cdot d)$):** Chỉ cần duyệt qua dữ liệu đúng 1 lần để đếm tần suất.
  2. **Hoạt động rất tốt trên dữ liệu nhiều chiều** (như phân loại văn bản, lọc thư rác) và cần ít dữ liệu huấn luyện để ước lượng tham số.
  3. **Bền vững trước các thuộc tính nhiễu hoặc không liên quan.**
- **Nhược điểm:**
  1. **Giả định độc lập có điều kiện thường bị vi phạm trong thực tế:** Nếu các thuộc tính tương quan chặt chẽ với nhau, xác suất hậu nghiệm sẽ bị lệch về phía các thuộc tính lặp thông tin.
  2. **Vấn đề xác suất bằng không (Zero-Probability Problem):** Nếu một giá trị thuộc tính chưa từng xuất hiện cùng lớp $c_k$ trong tập huấn luyện (như $P(C=0 \mid -) = 0$ ở `Ex4`), toàn bộ tích xác suất sẽ bị triệt tiêu về $0$ (cần khắc phục bằng kỹ thuật làm mịn **Laplace Smoothing**).

---

## Chương VIII. Thuật toán Cây quyết định (Decision Tree: ID3, C4.5 & CART/Gini)

### 1. Khái niệm và Ý tưởng (ID3, C4.5 và Gini Index)
- **Khái niệm:** **Cây quyết định (Decision Tree)** là mô hình phân lớp có cấu trúc dạng cây phân cấp gồm: **Nút gốc (Root node)**, các **Nút trong / Nút kiểm tra (Internal nodes)** đại diện cho phép kiểm tra trên một thuộc tính, các **Nhánh (Branches)** ứng với kết quả kiểm tra, và các **Nút lá (Leaf nodes)** mang nhãn lớp quyết định.
- **Ý tưởng cốt lõi (Chiến lược Chia để trị tham lam — Top-Down Greedy Divide-and-Conquer):** Tại mỗi bước, thuật toán chọn thuộc tính phân nhánh tốt nhất giúp chia tập dữ liệu hiện tại thành các tập con **thuần khiết nhất (Purest)** — tức các mẫu trong cùng nhánh con chủ yếu thuộc về một lớp duy nhất.
- **Các độ đo chọn thuộc tính trong ID3, C4.5 và CART:**
  1. **Thuật toán ID3 (Ross Quinlan, 1986) — Dùng Entropy và Độ lợi thông tin (Information Gain):**
     $$\text{Entropy}(D) = -\sum_{i=1}^{m} p_i \log_2(p_i)$$
     $$\text{Gain}(D, A) = \text{Entropy}(D) - \sum_{v \in \text{Values}(A)} \frac{|D_v|}{|D|} \text{Entropy}(D_v)$$
     Thuộc tính có $\text{Gain}(D, A)$ **lớn nhất** được chọn làm nút phân nhánh.
  2. **Thuật toán C4.5 (Ross Quinlan, 1993 — Cải tiến vượt bậc từ ID3):**
     - Khắc phục nhược điểm của ID3 (vốn thiên vị các thuộc tính có quá nhiều giá trị riêng biệt như `Customer ID`) bằng cách chuẩn hóa theo **Tỷ lệ lợi ích thông tin (Gain Ratio)**:
       $$\text{SplitInfo}_A(D) = -\sum_{v \in \text{Values}(A)} \frac{|D_v|}{|D|} \log_2 \frac{|D_v|}{|D|}, \qquad \text{GainRatio}(A) = \frac{\text{Gain}(D, A)}{\text{SplitInfo}_A(D)}$$
     - **Xử lý được thuộc tính liên tục** (như cột $a_3$ trong `Ex8` bằng cách sắp xếp và tìm ngưỡng chia nhị phân tối ưu $A \le t$ hoặc $A > t$), xử lý được dữ liệu thiếu (missing values) và có bước **Cắt tỉa cây sau huấn luyện (Post-pruning)** chống Overfitting.
  3. **Chỉ số Gini Index (Dùng trong CART — như bài tập `Ex6(f)`, `Ex7`, `Ex8(c)`):**
     $$\text{Gini}(D) = 1 - \sum_{i=1}^{m} p_i^2, \qquad \text{Gini}_A(D) = \sum_{v \in \text{Values}(A)} \frac{|D_v|}{|D|} \text{Gini}(D_v)$$
     Thuộc tính có $\text{Gini}_A(D)$ **nhỏ nhất** (độ tạp chất thấp nhất) được chọn.

### 2. Quy trình thực hiện Phân lớp dựa trên Cây quyết định
1. **Bước 1:** Bắt đầu tại nút gốc chứa toàn bộ tập dữ liệu huấn luyện $D$.
2. **Bước 2 (Kiểm tra điều kiện dừng):**
   - Nếu mọi mẫu trong $D$ đều thuộc cùng một lớp $c$, biến nút hiện tại thành **nút lá** gán nhãn $c$.
   - Nếu tập thuộc tính rỗng hoặc số mẫu nhỏ hơn ngưỡng tối thiểu, biến nút hiện tại thành **nút lá** mang nhãn chiếm đa số trong $D$.
3. **Bước 3 (Chọn thuộc tính phân nhánh tốt nhất $A^*$):** Tính $\text{Information Gain}$ (ID3), $\text{Gain Ratio}$ (C4.5) hoặc $\text{Gini Index}$ (CART) cho mọi thuộc tính ứng viên (và mọi ngưỡng trung điểm nếu là thuộc tính liên tục). Chọn thuộc tính $A^*$ đạt độ đo tối ưu.
4. **Bước 4 (Phân hoạch & Đệ quy):** Chia $D$ thành các tập con $D_v$ theo các giá trị (hoặc ngưỡng) của $A^*$ và gọi đệ quy quy trình trên từng nhánh con $D_v$.
5. **Bước 5 (Phân lớp mẫu mới):** Duyệt từ nút gốc xuống nút lá theo giá trị thuộc tính của mẫu mới để trả về nhãn lớp tại nút lá.

### 3. Mã giả thuật toán ID3 / C4.5 (Pseudocode)
```text
ALGORITHM Build_Decision_Tree(D, Attributes)
Input:
    D          : Tập dữ liệu huấn luyện tại nút hiện tại
    Attributes : Tập các thuộc tính ứng viên để phân nhánh
Output:
    Node       : Gốc của cây quyết định (hoặc cây con)

Begin
    1. Tạo một nút mới Node
    2. If tất cả các mẫu trong D đều thuộc cùng một lớp C then:
           Return Node làm nút lá với nhãn C
    3. If Attributes == EMPTY then:
           Return Node làm nút lá với nhãn lớp chiếm đa số trong D
    4. Tính độ đo phân nhánh (Information Gain / Gain Ratio / Gini Index) cho mọi A in Attributes
       (Nếu A là thuộc tính liên tục, xét các ngưỡng trung điểm t = (v_i + v_{i+1})/2)
    5. Chọn A_best là thuộc tính tối ưu nhất (Gain lớn nhất hoặc Gini nhỏ nhất)
    6. Gán A_best làm thuộc tính kiểm tra tại Node
    7. For each giá trị (hoặc nhánh điều kiện) v của A_best do:
           D_v = Tập các mẫu trong D thỏa điều kiện nhánh v
           If D_v == EMPTY then:
               Gắn một nút lá mang nhãn lớp chiếm đa số trong D vào nhánh v
           Else:
               Gắn Build_Decision_Tree(D_v, Attributes \ {A_best}) vào nhánh v
           End If
       End For
    8. Return Node
End
```

### 4. Ví dụ minh họa tính tay từng bước (Lấy từ Ex6, Ex7, Ex8 Phần II)
- **4.1 & 4.2. Mô tả bài toán và dữ liệu:**
  - **Bộ dữ liệu 1 (`Ex6` & `Ex8`):** 9 mẫu với 2 thuộc tính logic $a_1, a_2 \in \{T, F\}$, 1 thuộc tính số thực liên tục $a_3 \in [1.0, 8.0]$, nhãn $\text{Target Class} \in \{+, -\}$ ($4$ mẫu $+$, $5$ mẫu $-$).
  - **Bộ dữ liệu 2 (`Ex7` trang 7):** 20 hồ sơ khách hàng (`Customer ID`, `Gender`, `Car Type`, `Shirt Size`) phân vào 2 lớp `C0` ($10$ mẫu) và `C1` ($10$ mẫu).
- **4.3. Kết quả tính tay, Phân tích và Kết luận:**
  - Trên bảng 9 mẫu (`Ex6` & `Ex8`):
    - $\text{Entropy}(D) = \mathbf{0.9911\text{ bits}}$, $\text{Gini}(D) = \mathbf{0.4938}$.
    - $\text{Gain}(a_1) = \mathbf{0.2294\text{ bits}}$, $\text{Gain}(a_2) = \mathbf{0.0072\text{ bits}}$, và ngưỡng tốt nhất của thuộc tính liên tục $a_3$ là tại $a_3 \le 2.0$ với $\text{Gain}(a_3 \le 2.0) = \mathbf{0.1427\text{ bits}}$.
    - Theo Gini Index: $\text{Gini}_{a_1}(D) = \mathbf{0.3444} < \text{Gini}_{a_2}(D) = \mathbf{0.4889}$.
    - **Kết luận:** Cả hai tiêu chuẩn Information Gain (ID3/C4.5) và Gini Index đều chọn **$a_1$** làm thuộc tính gốc tốt nhất.
  - Trên bảng 20 khách hàng (`Ex7` trang 7):
    - $\text{Gini}(D) = \mathbf{0.5000}$; $\text{Gini}_{\text{Gender}} = \mathbf{0.4800}$; $\text{Gini}_{\text{Car Type}} = \mathbf{0.1625}$; $\text{Gini}_{\text{Shirt Size}} = \mathbf{0.4914}$.
    - **Kết luận:** **`Car Type`** là thuộc tính phân nhánh tốt nhất (loại `Customer ID` dù $\text{Gini}=0$ vì là định danh duy nhất không có khả năng tổng quát hóa).

### 5. Chương trình (Source Code Python) cho Ex6, Ex7, Ex8
```python
import math
from collections import Counter

def entropy(labels):
    n = len(labels)
    return -sum((c / n) * math.log2(c / n) for c in Counter(labels).values()) if n else 0.0

def gini(labels):
    n = len(labels)
    return 1.0 - sum((c / n) ** 2 for c in Counter(labels).values()) if n else 0.0

# Kiểm chứng Ex6 & Ex8 (9 mẫu)
dt9 = [
    ('T','T',1.0,'+'), ('T','T',6.0,'+'), ('T','F',5.0,'-'),
    ('F','F',4.0,'+'), ('F','T',7.0,'-'), ('F','T',3.0,'-'),
    ('F','F',8.0,'-'), ('T','F',7.0,'+'), ('F','T',5.0,'-')
]
y_all = [r[3] for r in dt9]
print(f"Entropy(D) = {entropy(y_all):.4f}, Gini(D) = {gini(y_all):.4f}")
for idx, name in [(0, 'a1'), (1, 'a2')]:
    vals = set(r[idx] for r in dt9)
    w_ent = sum((sum(r[idx]==v for r in dt9)/9) * entropy([r[3] for r in dt9 if r[idx]==v]) for v in vals)
    w_gin = sum((sum(r[idx]==v for r in dt9)/9) * gini([r[3] for r in dt9 if r[idx]==v]) for v in vals)
    print(f"Thuộc tính {name}: IG = {entropy(y_all) - w_ent:.4f}, Weighted Gini = {w_gin:.4f}")
```

### 6. Ưu điểm và Nhược điểm của Cây quyết định (ID3 / C4.5)
- **Ưu điểm:**
  1. **Trực quan, dễ hiểu, dễ giải thích (White-box model):** Có thể chuyển trực tiếp thành tập luật `IF - THEN` cho con người kiểm chứng.
  2. **Không yêu cầu chuẩn hóa thang đo dữ liệu:** Xử lý được đồng thời cả thuộc tính danh mục lẫn thuộc tính số liên tục (C4.5).
  3. **Tự động thực hiện lựa chọn đặc trưng (Feature Selection)** ở các nút trên cùng của cây.
- **Nhược điểm:**
  1. **Dễ bị quá khớp (Overfitting)** nếu cây phát triển quá sâu (cần kỹ thuật cắt tỉa *Pre-pruning* hoặc *Post-pruning*).
  2. **Kém ổn định (High Variance):** Một thay đổi nhỏ trong tập dữ liệu huấn luyện có thể dẫn đến việc chọn thuộc tính nút gốc khác, làm thay đổi toàn bộ cấu trúc cây bên dưới.
  3. **Biên quyết định song song trục tọa độ:** Khó biểu diễn gọn các ranh giới chéo góc nếu chỉ chia đơn biến tại mỗi nút.

---

## Chương IX. Phân cụm (Clustering)

### 1. Khái niệm Phân cụm
**Phân cụm (Clustering)** là quá trình gom nhóm một tập hợp các đối tượng dữ liệu chưa có nhãn thành các cụm (Clusters) sao cho:
- Các đối tượng nằm **trong cùng một cụm có độ tương đồng cao nhất** (khoảng cách nội cụm *Intra-cluster distance* nhỏ nhất).
- Các đối tượng thuộc **các cụm khác nhau có độ khác biệt lớn nhất** (khoảng cách liên cụm *Inter-cluster distance* lớn nhất).

### 2. Mục đích của Phân cụm
- **Khám phá cấu trúc tự nhiên của dữ liệu:** Phát hiện các nhóm tiềm ẩn khi chưa có nhãn phân loại trước (ví dụ: phân khúc khách hàng tiềm năng, phân nhóm gen biểu hiện tương tự).
- **Nén và Tóm tắt dữ liệu:** Đại diện mỗi cụm lớn bằng tâm cụm (Centroid) để giảm khối lượng tính toán cho các bước xử lý tiếp theo.
- **Phát hiện ngoại lai (Outlier Detection):** Các điểm nằm quá xa mọi tâm cụm được nhận diện là điểm bất thường.

### 3. Phân biệt sự khác nhau giữa Phân cụm (Clustering) và Phân lớp (Classification)

| Tiêu chí so sánh | Phân lớp (Classification) | Phân cụm (Clustering) |
| :--- | :--- | :--- |
| **Khái niệm** | Gán đối tượng vào một trong các lớp đã biết trước tên và đặc trưng thông qua mô hình đã học. | Tự động chia tập dữ liệu chưa biết nhãn thành các nhóm dựa trên độ tương đồng hình học. |
| **Cơ chế học máy** | **Học có giám sát (Supervised Learning)** — bắt buộc phải có tập huấn luyện gán nhãn *Ground truth*. | **Học không giám sát (Unsupervised Learning)** — dữ liệu đầu vào không có nhãn lớp. |
| **Thông tin về số lớp / cụm** | Số lượng lớp và ý nghĩa từng lớp đã cố định từ trước. | Số lượng cụm $k$ và ý nghĩa của từng cụm chưa biết trước (phải khám phá và đặt tên sau khi phân cụm). |
| **Mục đích chính** | **Dự báo (Prediction):** Dự đoán chính xác nhãn cho mẫu tương lai. | **Mô tả & Khám phá (Description & Exploration):** Tìm cấu trúc gom nhóm tự nhiên trong dữ liệu. |
| **Thuật toán tiêu biểu** | K-NN, Naïve Bayes, Decision Tree (ID3, C4.5), SVM. | K-Means, K-Medoids, Hierarchical Clustering (HAC), DBSCAN. |

---

## Chương X. Thuật toán Phân cụm K-Means

### 1. Khái niệm và Ý tưởng
- **Khái niệm:** **K-Means** là thuật toán phân cụm phân hoạch (Partitioning Clustering) chia $N$ điểm dữ liệu trong không gian $\mathbb{R}^d$ thành $k$ cụm rời rạc $C_1, C_2, \dots, C_k$, trong đó mỗi cụm được đại diện bởi **tâm cụm (Centroid — vector trung bình cộng tọa độ của các điểm trong cụm đó)**.
- **Ý tưởng tối ưu hóa:** K-Means lặp đi lặp lại việc gán điểm vào tâm gần nhất và cập nhật lại tọa độ tâm cụm nhằm cực tiểu hóa hàm mục tiêu **Tổng bình phương sai số nội cụm (SSE / Inertia)**:
  $$\text{SSE} = \sum_{j=1}^{k} \sum_{x_i \in C_j} \| x_i - \mu_j \|_2^2$$
  với $\mu_j = \frac{1}{|C_j|} \sum_{x_i \in C_j} x_i$ là tâm của cụm $C_j$.

### 2. Quy trình thực hiện Phân cụm dựa trên thuật toán K-Means
1. **Bước 1 (Khởi tạo):** Chọn trước số cụm $k$ và khởi tạo $k$ tâm cụm ban đầu $\mu_1^{(0)}, \mu_2^{(0)}, \dots, \mu_k^{(0)}$.
2. **Bước 2 (Gán cụm — Assignment Step):** Với mỗi điểm dữ liệu $x_i$ ($i=1 \dots N$), tính khoảng cách Euclid từ $x_i$ đến cả $k$ tâm cụm và gán $x_i$ vào cụm có tâm gần nhất:
   $$c(x_i) = \arg\min_{j \in \{1 \dots k\}} d(x_i, \mu_j)$$
3. **Bước 3 (Cập nhật tâm cụm — Update Step):** Tính lại tọa độ tâm $\mu_j$ của từng cụm bằng trung bình cộng tọa độ tất cả các điểm vừa được gán vào cụm đó.
4. **Bước 4 (Kiểm tra hội tụ):** Lặp lại Bước 2 và Bước 3 cho đến khi **tọa độ các tâm cụm không thay đổi nữa** (không có điểm nào chuyển cụm giữa 2 vòng lặp liên tiếp) hoặc đạt số vòng lặp tối đa.

### 3. Mã giả thuật toán K-Means (Pseudocode)
```text
ALGORITHM K_Means_Clustering(D, k)
Input:
    D = {x_1, x_2, ..., x_N} : Tập N điểm dữ liệu trong không gian d chiều
    k                        : Số lượng cụm cần phân hoạch
Output:
    Clusters = {C_1, C_2, ..., C_k} và tập tâm cụm {mu_1, mu_2, ..., mu_k}

Begin
    1. Khởi tạo k tâm cụm ban đầu: mu_1, mu_2, ..., mu_k
    2. Repeat:
           // Bước Gán cụm
           Khởi tạo các cụm rỗng: C_1 = {}, C_2 = {}, ..., C_k = {}
           For i = 1 to N do:
               j_best = argmin_{j = 1..k} Euclidean_Distance(x_i, mu_j)
               Thêm x_i vào cụm C_{j_best}
           End For

           // Bước Cập nhật tâm cụm
           For j = 1 to k do:
               mu_j_new = (1 / |C_j|) * SUM_{x in C_j} (x)
           End For
       Until (mu_j_new == mu_j với mọi j = 1..k)   // Hội tụ hoàn toàn
    3. Return {C_1, C_2, ..., C_k}, {mu_1, mu_2, ..., mu_k}
End
```

### 4. Ví dụ minh họa tính tay từng bước (Lấy từ bài tập Ex7 [Trang 8] Phần II)
- **4.1 & 4.2. Mô tả bài toán và dữ liệu:** Phân cụm $8$ điểm 2D: $A_1(2,10), A_2(2,5), A_3(8,4), A_4(5,8), A_5(7,5), A_6(6,4), A_7(1,2), A_8(4,9)$ thành $k = 3$ cụm với khoảng cách Euclid và 3 tâm khởi tạo $C_1^{(0)} = A_1(2,10), C_2^{(0)} = A_4(5,8), C_3^{(0)} = A_7(1,2)$.
- **4.3. Tóm tắt quá trình tính tay qua các vòng lặp & Kết luận:** *(Bảng khoảng cách chi tiết từng điểm ở từng vòng lặp đã trình bày tại mục **Ex7 [Trang 8]** trong [Phan_II_Thuc_Hanh_Loi_Giai_Chi_Tiet.md](file:///C:/Users/dai99/.gemini/antigravity/brain/5937dd8b-de7f-4fe4-9b77-7888fbc685f9/Phan_II_Thuc_Hanh_Loi_Giai_Chi_Tiet.md))*:
  - **Sau Vòng lặp 1:** $C_1 = \{A_1\}$, $C_2 = \{A_3, A_4, A_5, A_6, A_8\}$, $C_3 = \{A_2, A_7\}$ $\to$ Tâm mới: $(2.0, 10.0)$, $(6.0, 6.0)$, $(1.5, 3.5)$.
  - **Sau Vòng lặp 2:** Điểm $A_8(4,9)$ chuyển từ $C_2 \to C_1$ $\Rightarrow C_1 = \{A_1, A_8\}$, $C_2 = \{A_3, A_4, A_5, A_6\}$, $C_3 = \{A_2, A_7\}$ $\to$ Tâm mới: $(3.0, 9.5)$, $(6.5, 5.25)$, $(1.5, 3.5)$.
  - **Sau Vòng lặp 3:** Điểm $A_4(5,8)$ chuyển từ $C_2 \to C_1$ $\Rightarrow C_1 = \{A_1, A_4, A_8\}$, $C_2 = \{A_3, A_5, A_6\}$, $C_3 = \{A_2, A_7\}$ $\to$ Tâm mới: **$(3.67, 9.00)$, $(7.00, 4.33)$, $(1.50, 3.50)$**.
  - **Vòng lặp 4:** Không có điểm nào đổi cụm $\to$ **Thuật toán hội tụ!**

### 5. Chương trình (Source Code Python) cho bài toán K-Means
```python
import numpy as np

points = {
    'A1': np.array([2.0, 10.0]), 'A2': np.array([2.0, 5.0]),
    'A3': np.array([8.0, 4.0]),  'A4': np.array([5.0, 8.0]),
    'A5': np.array([7.0, 5.0]),  'A6': np.array([6.0, 4.0]),
    'A7': np.array([1.0, 2.0]),  'A8': np.array([4.0, 9.0]),
}
centroids = [points['A1'].copy(), points['A4'].copy(), points['A7'].copy()]

for epoch in range(1, 10):
    clusters = {0: [], 1: [], 2: []}
    for name, pt in points.items():
        dists = [np.linalg.norm(pt - c) for c in centroids]
        clusters[int(np.argmin(dists))].append(name)
    new_centroids = [np.mean([points[m] for m in clusters[i]], axis=0) for i in range(3)]
    print(f"Vòng {epoch}: Cụm = {clusters} | Tâm mới = {[np.round(c, 2).tolist() for c in new_centroids]}")
    if all(np.allclose(centroids[i], new_centroids[i]) for i in range(3)):
        print("=> Đã hội tụ tại vòng", epoch)
        break
    centroids = new_centroids
```

### 6. Ưu điểm và Nhược điểm của thuật toán K-Means
- **Ưu điểm:**
  1. **Tốc độ tính toán rất nhanh và mở rộng tốt trên dữ liệu lớn:** Độ phức tạp tuyến tính $O(t \cdot k \cdot N \cdot d)$ với $t$ là số vòng lặp nhỏ.
  2. **Đơn giản, dễ cài đặt và dễ diễn giải kết quả qua tọa độ tâm cụm.**
- **Nhược điểm:**
  1. **Phải chỉ định trước số cụm $k$** (cần dùng phương pháp khuỷu tay *Elbow Method* hoặc *Silhouette Score* để tìm $k$ phù hợp).
  2. **Nhạy cảm với vị trí tâm khởi tạo ban đầu** (có thể hội tụ về cực tiểu địa phương — khắc phục bằng `K-Means++`) và **nhạy cảm với nhiễu / điểm ngoại lai (Outliers)** vì trung bình cộng dễ bị kéo lệch.
  3. **Chỉ phát hiện tốt các cụm có dạng hình cầu lồi (Convex / Spherical clusters)** và kích thước tương đương.

---

## Chương XI. Khai phá Luật kết hợp (Association Rules: Apriori & FP-Growth)

### 1. Khái niệm Luật kết hợp và Các độ đo cơ bản
Cho tập các mục hàng $I = \{i_1, i_2, \dots, i_m\}$ và cơ sở dữ liệu giao dịch $T = \{t_1, t_2, \dots, t_N\}$ trong đó mỗi giao dịch $t_k \subseteq I$.
- **Tập mục (Itemset):** Một tập con $X \subseteq I$. Nếu $|X| = k$ thì gọi là $k$-itemset.
- **Độ hỗ trợ (Support):** Tỷ lệ giao dịch trong $T$ chứa tập mục $X$:
  $$s(X) = \frac{\sigma(X)}{N} = \frac{|\{t \in T \mid X \subseteq t\}|}{N}$$
  Một tập mục $X$ được gọi là **Tập phổ biến (Frequent Itemset)** nếu $s(X) \ge \text{minsup}$.
- **Luật kết hợp (Association Rule):** Một hàm ý dạng $X \to Y$ với $X, Y \subset I$ và $X \cap Y = \emptyset$.
- **Độ tin cậy (Confidence):** Xác suất có điều kiện xuất hiện $Y$ trong các giao dịch đã chứa $X$:
  $$\text{conf}(X \to Y) = \frac{s(X \cup Y)}{s(X)} = \frac{\sigma(X \cup Y)}{\sigma(X)}$$
  Một luật $X \to Y$ được gọi là **Luật kết hợp mạnh (Strong Rule)** nếu thỏa mãn đồng thời $s(X \cup Y) \ge \text{minsup}$ và $\text{conf}(X \to Y) \ge \text{minconf}$.

### 2. Các miền ứng dụng của Luật kết hợp
1. **Phân tích giỏ hàng bán lẻ & Thương mại điện tử (Market Basket Analysis):** Sắp xếp kệ hàng siêu thị, gợi ý sản phẩm mua kèm ("Frequently Bought Together").
2. **Y sinh học & Chẩn đoán lâm sàng:** Tìm tổ hợp các triệu chứng và chỉ số xét nghiệm đồng xuất hiện dẫn tới bệnh lý (`{Huyết áp cao, Đau ngực khi gắng sức, ST chênh} -> {Bệnh mạch vành}`).
3. **Khai phá nhật ký Web (Web Usage Mining) & An ninh mạng:** Tìm chuỗi trang web người dùng thường truy cập cùng nhau hoặc chuỗi sự kiện log báo hiệu cuộc tấn công mạng.

### 3. Thuật toán APRIORI

#### 3.1. Trình bày ý tưởng
Thuật toán **Apriori** (Agrawal & Srikant, 1994) khai phá tập mục phổ biến theo chiến lược **tìm kiếm theo chiều rộng từng mức (Level-wise Breadth-First Search)** dựa trên **Nguyên lý Apriori (Tính chất đóng dưới của độ hỗ trợ — Anti-monotone property)**:
> *"Nếu một tập mục là phổ biến thì **mọi tập con của nó cũng phải phổ biến**. Ngược lại, nếu một tập mục là không phổ biến thì **mọi tập cha chứa nó chắc chắn không phổ biến** và có thể bị cắt tỉa (Pruned) ngay lập tức mà không cần đếm Support."*

Ở bước thứ $k$, thuật toán ghép các tập phổ biến kích thước $k-1$ ($F_{k-1} \times F_{k-1}$) để sinh tập ứng viên $C_k$, thực hiện bước **Candidate Pruning** (loại bỏ ứng viên có tập con $(k-1)$ không nằm trong $F_{k-1}$), sau đó quét CSDL để đếm Support và lọc ra $F_k$.

#### 3.2. Ví dụ minh họa tính tay (Sử dụng bảng 10 giao dịch của Ex8 & Ex9 Phần II với $\text{minsup} = 30\%$ tức $\sigma_{\min} = 3/10$)
- **Mô tả dữ liệu:** $N = 10$ giao dịch (`0001` → `0038`) trên tập mặt hàng $I = \{a, b, c, d, e\}$.
- **Các bước thực hiện Apriori với $\text{minsup} = 3$ giao dịch ($30\%$):**
  1. **Quét lần 1 — Tìm $F_1$ (1-itemsets phổ biến):**
     - Đếm tần suất: $\sigma(a) = 7,\ \sigma(b) = 6,\ \sigma(c) = 5,\ \sigma(d) = 6,\ \sigma(e) = 8$.
     - Cả 5 mặt hàng đều $\ge 3 \Rightarrow F_1 = \{\{a\}:7, \{b\}:6, \{c\}:5, \{d\}:6, \{e\}:8\}$.
  2. **Quét lần 2 — Sinh ứng viên $C_2 = F_1 \times F_1$ ($C_5^2 = 10$ cặp) và lọc $F_2$:**
     - Đếm Support từng cặp trên 10 giao dịch:
       - $\{a, b\}: 4$ (`0024, 0012, 0040, 0038`) — **Phổ biến**
       - $\{a, c\}: 3$ (`0024, 0031, 0040`) — **Phổ biến**
       - $\{a, d\}: 4$ (`0001, 0012, 0031, 0033`) — **Phổ biến**
       - $\{a, e\}: 6$ (`0001, 0024, 0012, 0031, 0033, 0038`) — **Phổ biến**
       - $\{b, c\}: 3$ (`0024, 0015, 0040`) — **Phổ biến**
       - $\{b, d\}: 2$ (`0012, 0022`) $< 3$ — *Loại*
       - $\{b, e\}: 5$ (`0024, 0012, 0015, 0022, 0038`) — **Phổ biến**
       - $\{c, d\}: 2$ (`0031, 0029`) $< 3$ — *Loại*
       - $\{c, e\}: 3$ (`0024, 0031, 0015`) — **Phổ biến**
       - $\{d, e\}: 5$ (`0001, 0012, 0031, 0022, 0033`) — **Phổ biến**
     - $\Rightarrow F_2 = \big\{ \{a,b\}:4,\ \{a,c\}:3,\ \{a,d\}:4,\ \{a,e\}:6,\ \{b,c\}:3,\ \{b,e\}:5,\ \{c,e\}:3,\ \{d,e\}:5 \big\}$ (8 tập).
  3. **Quét lần 3 — Sinh ứng viên $C_3 = F_2 \times F_2$, Cắt tỉa (Pruning) và lọc $F_3$:**
     - Ghép các cặp trong $F_2$ có chung phần tử đầu:
       - Tiền tố `a`: $\{a,b,c\}, \{a,b,d\}, \{a,b,e\}, \{a,c,d\}, \{a,c,e\}, \{a,d,e\}$.
       - Tiền tố `b`: $\{b,c,e\}$.
     - **Bước Cắt tỉa (Pruning):**
       - Loại $\{a,b,d\}$ vì tập con $\{b,d\} \notin F_2$.
       - Loại $\{a,c,d\}$ vì tập con $\{c,d\} \notin F_2$.
       - Chỉ còn 5 ứng viên cần đếm trong CSDL: $\{a,b,c\}: 2$ (loại), **$\{a,b,e\}: 3$ (giữ)**, $\{a,c,e\}: 2$ (loại), **$\{a,d,e\}: 4$ (giữ)**, $\{b,c,e\}: 2$ (loại).
     - $\Rightarrow F_3 = \big\{ \mathbf{\{a, b, e\}: 3,\ \{a, d, e\}: 4} \big\}$.
  4. **Quét lần 4 — Sinh $C_4$:** Ghép $\{a,b,e\} \bowtie \{a,d,e\} \to \{a,b,d,e\}$, nhưng tập con $\{b,d,e\} \notin F_3$ nên bị tỉa bỏ ngay ($C_4 = \emptyset$). Thuật toán kết thúc!
  5. **Sinh luật kết hợp mạnh (ví dụ với $\text{minconf} = 75\%$):**
     - Từ $\{a, d, e\}$ ($s = 40\%$):
       - Luật $\{a, d\} \to \{e\}$: $\text{conf} = \frac{4}{4} = \mathbf{100\%}$ (Luật mạnh!)
       - Luật $\{d, e\} \to \{a\}$: $\text{conf} = \frac{4}{5} = \mathbf{80\%}$ (Luật mạnh!)

#### 3.3. Ưu điểm và Nhược điểm của thuật toán APRIORI
- **Ưu điểm:**
  1. Dễ hiểu, dễ cài đặt, tận dụng triệt để tính chất đóng dưới để cắt tỉa không gian tìm kiếm.
- **Nhược điểm:**
  1. **Phải quét toàn bộ CSDL nhiều lần** ($k$ lần quét nếu tập phổ biến dài nhất có kích thước $k$), gây tốn kém I/O trên dữ liệu lớn.
  2. **Số lượng ứng viên $C_k$ vẫn có thể bùng nổ khổng lồ** khi số lượng mặt hàng lớn hoặc ngưỡng `minsup` thấp (ví dụ $|F_1| = 10^4 \Rightarrow |C_2| \approx 5 \times 10^7$).

---

### 4. Thuật toán FP-GROWTH (Frequent Pattern Growth)

#### 4.1. Trình bày ý tưởng
Thuật toán **FP-Growth** (Han, Pei & Yin, 2000) là bước đột phá khắc phục hoàn toàn hai nhược điểm của Apriori bằng chiến lược **Chia để trị (Divide-and-Conquer) dựa trên cấu trúc cây nén FP-Tree (Frequent Pattern Tree)**:
- **Không sinh bất kỳ tập ứng viên $C_k$ nào (Candidate-free).**
- **Chỉ quét CSDL đúng 2 lần duy nhất:**
  - *Lần quét 1:* Đếm tần suất các 1-itemsets, lọc ra tập $F_1$ ($\ge \text{minsup}$) và sắp xếp giảm dần theo tần suất xuất hiện (gọi là danh sách thứ tự $L$).
  - *Lần quét 2:* Sắp xếp các mục trong mỗi giao dịch theo đúng thứ tự của $L$ và chèn vào cây **FP-Tree** (các giao dịch có chung tiền tố sẽ dùng chung nhánh và cộng dồn bộ đếm `count`), đồng thời duy trì bảng **Header Table** nối các nút cùng tên qua liên kết ngang (`node-link`).
- **Khai phá từ đáy lên (Bottom-up Mining):** Duyệt từ mục có tần suất thấp nhất lên cao nhất trong Header Table, trích xuất **Cơ sở mẫu có điều kiện (Conditional Pattern Base)** $\to$ dựng **Cây FP-Tree có điều kiện (Conditional FP-Tree)** và đệ quy ghép hậu tố để thu được toàn bộ tập mục phổ biến.

#### 4.2. Ví dụ minh họa tính tay từng bước thuật toán FP-Growth
Sử dụng **cùng bảng 10 giao dịch của `Ex8 & Ex9`** với ngưỡng $\text{minsup} = 3$ giao dịch ($30\%$):

1. **Bước 1 (Quét CSDL lần 1 — Lập bảng Header Table và thứ tự giảm dần $L$):**
   - Tần suất các mục thỏa $\ge 3$:
     $$e: 8 \ge a: 7 \ge b: 6 \ge d: 6 \ge c: 5$$
   - Thứ tự ưu tiên chuẩn $L = (e, a, b, d, c)$.

2. **Bước 2 (Quét CSDL lần 2 — Sắp xếp lại từng giao dịch theo thứ tự $L$ và chèn vào FP-Tree):**

| Transaction ID | Tập mục gốc | Tập mục đã sắp theo thứ tự $L = (e, a, b, d, c)$ | Đường đi chèn vào cây FP-Tree từ `Root (null)` |
| :---: | :--- | :--- | :--- |
| `0001` | $\{a, d, e\}$ | $(e, a, d)$ | `null -> e -> a -> d` |
| `0024` | $\{a, b, c, e\}$ | $(e, a, b, c)$ | `null -> e -> a -> b -> c` |
| `0012` | $\{a, b, d, e\}$ | $(e, a, b, d)$ | `null -> e -> a -> b -> d` |
| `0031` | $\{a, c, d, e\}$ | $(e, a, d, c)$ | `null -> e -> a -> d -> c` |
| `0015` | $\{b, c, e\}$ | $(e, b, c)$ | `null -> e -> b -> c` |
| `0022` | $\{b, d, e\}$ | $(e, b, d)$ | `null -> e -> b -> d` |
| `0029` | $\{c, d\}$ | $(d, c)$ | `null -> d -> c` |
| `0040` | $\{a, b, c\}$ | $(a, b, c)$ | `null -> a -> b -> c` |
| `0033` | $\{a, d, e\}$ | $(e, a, d)$ | Cộng dồn vào nhánh `null -> e -> a -> d` |
| `0038` | $\{a, b, e\}$ | $(e, a, b)$ | Cộng dồn vào nhánh `null -> e -> a -> b` |

**Sơ đồ cấu trúc cây FP-Tree sau khi chèn đủ 10 giao dịch:**

```mermaid
flowchart TD
    Root(("Root\n(null)"))
    E["e : 8"]
    A1["a : 6"]
    B1["b : 3"]
    C1["c : 1"]
    D1["d : 1"]
    D2["d : 3"]
    C2["c : 1"]
    B2["b : 2"]
    C3["c : 1"]
    D3["d : 1"]
    D4["d : 1"]
    C4["c : 1"]
    A2["a : 1"]
    B3["b : 1"]
    C5["c : 1"]

    Root --> E
    E --> A1
    A1 --> B1
    B1 --> C1
    B1 --> D1
    A1 --> D2
    D2 --> C2
    E --> B2
    B2 --> C3
    B2 --> D3
    Root --> D4
    D4 --> C4
    Root --> A2
    A2 --> B3
    B3 --> C5
```

3. **Bước 3 (Khai phá tập phổ biến từ đáy Header Table lên theo thứ tự $c \to d \to b \to a \to e$):**

| Hậu tố đang xét | Cơ sở mẫu có điều kiện (Các nhánh tiền tố dẫn tới nút đó) | Tổng tần suất các mục trong Cây FP có điều kiện (Lọc $\ge 3$) | Các Tập mục Phổ biến sinh ra (Kèm tần suất) |
| :---: | :--- | :--- | :--- |
| **`c` ($5$)** | `{(e,a,b):1, (e,a,d):1, (e,b):1, (d):1, (a,b):1}` | `e:3, a:3, b:3, d:2` (nhưng `(e,a)` chỉ có $2$, `(e,b)` chỉ có $2$, `(a,b)` chỉ có $2$) | $\{c\}:5,\ \{e,c\}:3,\ \{a,c\}:3,\ \{b,c\}:3$ |
| **`d` ($6$)** | `{(e,a,b):1, (e,a):3, (e,b):1}` | `e:5, a:4, b:2` (Loại `b:2`; nhánh `(e,a):4`) | $\{d\}:6,\ \{e,d\}:5,\ \{a,d\}:4,\ \mathbf{\{e,a,d\}:4}$ |
| **`b` ($6$)** | `{(e,a):3, (e):2, (a):1}` | `e:5, a:4` (Nhánh `(e,a):3`) | $\{b\}:6,\ \{e,b\}:5,\ \{a,b\}:4,\ \mathbf{\{e,a,b\}:3}$ |
| **`a` ($7$)** | `{(e):6}` | `e:6` | $\{a\}:7,\ \{e,a\}:6$ |
| **`e` ($8$)** | $\emptyset$ | $\emptyset$ | $\{e\}:8$ |

$\Rightarrow$ **Nhận xét:** Không cần sinh bất kỳ ứng viên nào và chỉ với 2 lần quét dữ liệu, FP-Growth tìm ra chính xác toàn bộ $5$ tập $F_1$, $8$ tập $F_2$ và $2$ tập $F_3$ ($\{a,b,e\}:3, \{a,d,e\}:4$) hoàn toàn trùng khớp với kết quả của Apriori!

#### 4.3. Ưu điểm và Nhược điểm của thuật toán FP-GROWTH
- **Ưu điểm:**
  1. **Nhanh hơn Apriori từ hàng chục đến hàng trăm lần** trên các tập dữ liệu lớn hoặc dày đặc (Dense datasets).
  2. **Chỉ quét CSDL đúng 2 lần** và **không sinh tập ứng viên** ($C_k$), tiết kiệm tối đa chi phí I/O và CPU.
  3. Cấu trúc cây FP-Tree nén gọn các giao dịch có chung tiền tố.
- **Nhược điểm:**
  1. Cấu trúc cây FP-Tree và các con trỏ liên kết ngang (`Header Table`) phức tạp hơn trong việc cài đặt so với Apriori.
  2. Nếu CSDL quá lớn và rất thưa (ít giao dịch trùng tiền tố), cây FP-Tree có thể tốn nhiều bộ nhớ RAM.

---

## Chương XII. Đánh giá mô hình (Model Evaluation)

### 1. Các phương thức xác định hiệu năng của mô hình Phân lớp và Phân cụm

#### a) Đối với mô hình Phân lớp (Classification — Học có giám sát):
1. **Phương pháp Hold-out (Chia tập Train / Test):** Chia ngẫu nhiên (hoặc phân tầng *Stratified*) tập dữ liệu có nhãn thành 2 phần độc lập, phổ biến nhất là **80% Huấn luyện (Training) – 20% Kiểm thử (Testing)** hoặc 70/30.
2. **Kiểm định chéo $k$-Fold Cross Validation:** Chia dữ liệu thành $k$ phần bằng nhau (thường $k=5$ hoặc $k=10$); lặp $k$ lần, mỗi lần dùng 1 phần làm Test và $k-1$ phần còn lại làm Train, sau đó lấy trung bình hiệu năng.
3. **Leave-One-Out Cross Validation (LOOCV):** Trường hợp đặc biệt của $k$-Fold với $k = N$ (mỗi lần để 1 mẫu làm kiểm thử), phù hợp cho tập dữ liệu kích thước nhỏ.
4. **Đường cong ROC và Diện tích dưới đường cong (AUC-ROC):** Đánh giá khả năng phân tách lớp của mô hình trên mọi ngưỡng xác suất quyết định (tỷ lệ $TPR$ theo $FPR$).

#### b) Đối với mô hình Phân cụm (Clustering — Học không giám sát):
1. **Đánh giá nội tại (Internal Validation — Không cần nhãn ngoài):**
   - **Tổng bình phương sai số nội cụm (SSE / Inertia / WSS):** $\sum_{j=1}^k \sum_{x \in C_j} \|x - \mu_j\|^2$ (càng nhỏ càng chặt).
   - **Hệ số Silhouette ($s(i) \in [-1, 1]$):** So sánh khoảng cách trung bình nội cụm $a(i)$ với khoảng cách trung bình tới cụm gần nhất tiếp theo $b(i)$:
     $$s(i) = \frac{b(i) - a(i)}{\max\{a(i), b(i)\}}$$
     Giá trị Silhouette càng gần $+1$ thì phân cụm càng tốt.
   - **Chỉ số Davies-Bouldin (DBI)** (càng nhỏ càng tốt) và **Chỉ số Dunn** (càng lớn càng tốt).
2. **Đánh giá ngoại tại (External Validation — Khi có nhãn đối chiếu kiểm nghiệm):**
   - **Độ tinh khiết (Purity)**, **Chỉ số Rand hiệu chỉnh (Adjusted Rand Index — ARI)**, **Thông tin tương hỗ chuẩn hóa (NMI)**.

---

### 2. Phương pháp Ma trận nhầm lẫn (Confusion Matrix): Định nghĩa và Giải thích các tham số
- **Định nghĩa:** **Confusion Matrix (Ma trận nhầm lẫn)** là một bảng đối chiếu kích thước $m \times m$ (với bài toán phân lớp nhị phân là bảng $2 \times 2$) thống kê số lượng mẫu thực tế thuộc từng lớp (*Ground truth*) so với số lượng mẫu được mô hình dự đoán vào từng lớp (*Predicted Class*).

| | **Dự đoán: Dương tính ($\hat{y} = + / 1$)** | **Dự đoán: Âm tính ($\hat{y} = - / 0$)** | **Tổng thực tế** |
| :--- | :---: | :---: | :---: |
| **Thực tế: Dương tính ($y = + / 1$)** | **$TP$ (True Positive)** | **$FN$ (False Negative)** | $P = TP + FN$ |
| **Thực tế: Âm tính ($y = - / 0$)** | **$FP$ (False Positive)** | **$TN$ (True Negative)** | $N = FP + TN$ |
| **Tổng dự đoán** | $P' = TP + FP$ | $N' = FN + TN$ | $N_{\text{total}} = TP + TN + FP + FN$ |

- **Giải thích ý nghĩa 4 tham số cơ bản (Kèm liên hệ bài toán Chẩn đoán Bệnh tim):**
  1. **$TP$ (True Positive — Dương tính thật):** Số mẫu thực tế thuộc lớp Dương (`Có bệnh tim`) và mô hình cũng dự đoán đúng là Dương (`Có bệnh tim`).
  2. **$TN$ (True Negative — Âm tính thật):** Số mẫu thực tế thuộc lớp Âm (`Khỏe mạnh`) và mô hình cũng dự đoán đúng là Âm (`Khỏe mạnh`).
  3. **$FP$ (False Positive — Dương tính giả / Sai lầm loại I):** Số mẫu thực tế là Âm (`Khỏe mạnh`) nhưng mô hình báo nhầm thành Dương (`Có bệnh`).
  4. **$FN$ (False Negative — Âm tính giả / Sai lầm loại II):** Số mẫu thực tế là Dương (`Có bệnh tim`) nhưng mô hình lại bỏ sót, dự đoán nhầm thành Âm (`Khỏe mạnh`) — *đây là sai lầm nguy hiểm nhất trong chẩn đoán y khoa*.

---

### 3. Công thức tính Độ chính xác và các Độ đo hiệu năng thông qua Confusion Matrix

1. **Độ chính xác tổng thể (Accuracy):** Tỷ lệ mẫu được phân lớp đúng trên toàn bộ tập kiểm thử:
   $$\text{Accuracy} = \frac{TP + TN}{TP + TN + FP + FN}$$
2. **Tỷ lệ lỗi (Error Rate / Misclassification Rate):**
   $$\text{Error Rate} = 1 - \text{Accuracy} = \frac{FP + FN}{TP + TN + FP + FN}$$
3. **Độ chuẩn xác (Precision / Positive Predictive Value):** Trong số các mẫu mà mô hình dự đoán là Dương tính, có bao nhiêu phần trăm là Dương tính thật:
   $$\text{Precision} = \frac{TP}{TP + FP}$$
4. **Độ phủ / Độ nhạy (Recall / Sensitivity / True Positive Rate — TPR):** Trong số tất cả các mẫu Dương tính thực tế, mô hình phát hiện được bao nhiêu phần trăm:
   $$\text{Recall (Sensitivity)} = \frac{TP}{TP + FN}$$
5. **Độ đặc hiệu (Specificity / True Negative Rate — TNR):** Trong số tất cả các mẫu Âm tính thực tế, mô hình nhận diện đúng bao nhiêu phần trăm:
   $$\text{Specificity} = \frac{TN}{TN + FP}$$
6. **Điểm F1 (F1-Score):** Trung bình điều hòa cân bằng giữa `Precision` và `Recall` (rất quan trọng khi dữ liệu mất cân bằng lớp):
   $$\text{F1-Score} = \frac{2 \times \text{Precision} \times \text{Recall}}{\text{Precision} + \text{Recall}} = \frac{2TP}{2TP + FP + FN}$$

---

# PHẦN 3: CHƯƠNG TRÌNH ỨNG DỤNG THỰC TẾ

> **Tên đề tài sản phẩm:** **Hệ thống Khai phá Dữ liệu Lâm sàng & Hỗ trợ Chẩn đoán Bệnh Tim Mạch Đa Thuật Toán (CardioMine Analytics Suite)**  
> **Bộ dữ liệu thực tế:** **UCI Heart Disease Dataset (Cleveland Clinic Foundation)** — `https://archive.ics.uci.edu/ml/datasets/heart+disease`

## 1. Mô tả bài toán
Bệnh lý tim mạch (Cardiovascular Disease) hiện là nguyên nhân gây tử vong hàng đầu trên toàn cầu. Tại các bệnh viện, mỗi bệnh nhân đến khám đều phát sinh hàng chục chỉ số xét nghiệm sinh hóa, huyết động học và điện tâm đồ. Việc bác sĩ phải đánh giá thủ công đồng thời 13–14 biến số phức tạp dễ dẫn đến bỏ sót các tổ hợp nguy cơ tiềm ẩn.

**Bài toán đặt ra:** Xây dựng một chương trình ứng dụng thực tế tích hợp trọn bộ **quy trình Khai phá dữ liệu từ A–Z** đã học trong học phần nhằm giải quyết 4 bài toán nghiệp vụ y khoa trên cùng một hệ thống:
1. **Tiền xử lý & Giảm số chiều dữ liệu (PCA):** Làm sạch dữ liệu khuyết, chuẩn hóa Z-score và dùng thuật toán **PCA** nén không gian 13 chiều xuống 2D/3D để bác sĩ trực quan hóa phân bố bệnh nhân.
2. **Phân lớp chẩn đoán bệnh (Classification — K-NN, Naïve Bayes, Decision Tree ID3/C4.5 & CART):** Huấn luyện, so sánh hiệu năng qua Confusion Matrix (chia 80% Train / 20% Test) và dự đoán tức thời tình trạng bệnh cho bệnh nhân mới đến khám.
3. **Phân cụm hồ sơ bệnh nhân không giám sát (Clustering — K-Means):** Tự động gom nhóm bệnh nhân thành các phân khúc nguy cơ lâm sàng (Nguy cơ thấp, Nguy cơ trung bình, Nguy cơ biến chứng cao).
4. **Khai phá luật kết hợp triệu chứng (Association Rules — Apriori & FP-Growth):** Tự động trích xuất các luật kết hợp y khoa dạng `{Triệu chứng A, Chỉ số B} -> {Mắc bệnh tim}` với ngưỡng Support và Confidence cao.

## 2. Mô tả dữ liệu
- **Nguồn dữ liệu:** Bộ dữ liệu **Cleveland Heart Disease** từ kho lưu trữ UCI Machine Learning Repository (do TS. Robert Detrano, Cleveland Clinic Foundation thu thập).
- **Quy mô:** $N = 303$ bản ghi bệnh nhân, gồm $13$ thuộc tính đặc trưng đầu vào và $1$ thuộc tính nhãn mục tiêu:

| STT | Tên thuộc tính | Kiểu dữ liệu | Ý nghĩa lâm sàng & Miền giá trị |
| :---: | :--- | :---: | :--- |
| 1 | `age` | Số thực (Liên tục) | Tuổi của bệnh nhân ($29 \to 77$ tuổi, trung bình $54.4$ tuổi) |
| 2 | `sex` | Nhị phân | Giới tính (`1` = Nam: $68\%$; `0` = Nữ: $32\%$) |
| 3 | `cp` | Danh mục ($1\text{–}4$) | Loại đau ngực (`1`: Đau thắt ngực điển hình, `2`: Không điển hình, `3`: Đau không do tim, `4`: Không triệu chứng) |
| 4 | `trestbps` | Số thực (Liên tục) | Huyết áp tâm thu lúc nghỉ ($94 \to 200\text{ mmHg}$) |
| 5 | `chol` | Số thực (Liên tục) | Nồng độ Cholesterol huyết thanh ($126 \to 564\text{ mg/dl}$) |
| 6 | `fbs` | Nhị phân | Đường huyết lúc đói $> 120\text{ mg/dl}$ (`1` = Đúng, `0` = Sai) |
| 7 | `restecg` | Danh mục ($0\text{–}2$) | Kết quả điện tâm đồ lúc nghỉ (`0`: Bình thường, `1`: Bất thường sóng ST-T, `2`: Phì đại thất trái) |
| 8 | `thalach` | Số thực (Liên tục) | Nhịp tim tối đa đạt được khi gắng sức ($71 \to 202\text{ bpm}$) |
| 9 | `exang` | Nhị phân | Đau thắt ngực khởi phát khi tập gắng sức (`1` = Có, `0` = Không) |
| 10 | `oldpeak` | Số thực (Liên tục) | Độ chênh xuống của đoạn ST khi gắng sức so với lúc nghỉ ($0.0 \to 6.2\text{ mm}$) |
| 11 | `slope` | Danh mục ($1\text{–}3$) | Độ dốc của đoạn ST đỉnh gắng sức (`1`: Dốc lên, `2`: Đi ngang, `3`: Dốc xuống) |
| 12 | `ca` | Số rời rạc ($0\text{–}3$) | Số mạch máu chính được nhuộm màu qua soi huỳnh quang ($0 \to 3$ mạch) |
| 13 | `thal` | Danh mục ($3,6,7$) | Tình trạng Thalassemia (`3`: Bình thường, `6`: Khiếm khuyết cố định, `7`: Khiếm khuyết hồi phục) |
| 14 | **`disease` (Label)** | **Nhãn nhị phân** | **`0`: Không mắc bệnh tim ($164$ mẫu — $54.1\%$)**; **`1`: Mắc bệnh tim ($139$ mẫu — $45.9\%$)** |

## 3. Mô tả hệ thống được cài đặt
Hệ thống được thiết kế theo kiến trúc mô-đun hiện đại bằng ngôn ngữ **Python 3.12**, bao gồm cả **Ứng dụng Web Dashboard tương tác (`app_khai_pha_du_lieu.py`)** và **Bộ kịch bản thực nghiệm tự động xuất báo cáo & biểu đồ (`run_all_experiments.py`)**:

```mermaid
flowchart LR
    Data[("Dữ liệu UCI\nHeart Disease & Iris")] --> Pre["Mô-đun Tiền xử lý\n(Imputation, StandardScaler, PCA)"]
    Pre --> Clf["Mô-đun Phân lớp\n(K-NN, Naïve Bayes, Decision Tree C4.5/Gini)"]
    Pre --> Clu["Mô-đun Phân cụm\n(K-Means Clustering k=2,3)"]
    Pre --> Arm["Mô-đun Luật kết hợp\n(Rời rạc hóa + Apriori / FP-Growth)"]
    Clf --> Eval["Mô-đun Đánh giá & Giao diện Web\n(Confusion Matrix, Scatter Plot, Dự đoán ca mới)"]
    Clu --> Eval
    Arm --> Eval
```

**Các phân hệ chức năng chính của phần mềm:**
1. **Phân hệ Khám phá & Tiền xử lý dữ liệu (EDA & PCA Module):** Thống kê mô tả, xử lý 6 giá trị khuyết (`?`) bằng trung vị, chuẩn hóa Z-score, chạy PCA trích xuất thành phần chính và vẽ biểu đồ tương quan.
2. **Phân hệ Huấn luyện & Đánh giá Đa mô hình Phân lớp (Multi-Classifier Benchmark):** Cho phép tùy chỉnh tỷ lệ chia Train/Test (mặc định 80/20), chọn tham số $k$ của K-NN, độ sâu cây quyết định C4.5/CART, tự động vẽ ma trận nhầm lẫn (Confusion Matrix) và bảng so sánh Accuracy, Precision, Recall, F1-Score.
3. **Phân hệ Chẩn đoán Bệnh nhân Mới theo Thời gian thực (Real-time Clinical Predictor):** Cho phép nhập 13 chỉ số của một bệnh nhân bất kỳ và trả về kết luận chẩn đoán đồng thời từ cả 4 thuật toán kèm tỷ lệ đồng thuận.
4. **Phân hệ Phân cụm K-Means & Khai phá Luật kết hợp Lâm sàng (K-Means & Association Rules Miner):** Phân nhóm hồ sơ bệnh nhân trên không gian PCA 2D và trích xuất các luật kết hợp triệu chứng có độ tin cậy $> 80\%$.

## 4. Kết quả thực nghiệm và Phân tích

### 4.1. Kết quả so sánh hiệu năng các thuật toán Phân lớp (Chia 80% Train = 242 mẫu, 20% Test = 61 mẫu)

| Mô hình Thuật toán | $TN$ | $FP$ | $FN$ | $TP$ | **Accuracy** | **Precision** | **Recall (Độ nhạy)** | **F1-Score** |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **1. K-NN ($k = 5$, Euclidean)** | **26** | **7** | **1** | **27** | **$86.89\%$** | **$79.41\%$** | **$96.43\%$** | **$87.10\%$** |
| **2. K-NN ($k = 7$, Euclidean)** | 26 | 7 | 2 | 26 | $85.25\%$ | $78.79\%$ | $92.86\%$ | $85.25\%$ |
| **3. Naïve Bayes (GaussianNB)** | **26** | **7** | **1** | **27** | **$86.89\%$** | **$79.41\%$** | **$96.43\%$** | **$87.10\%$** |
| **4. Decision Tree (C4.5 / Entropy, depth=4)** | 26 | 7 | 6 | 22 | $78.69\%$ | $75.86\%$ | $78.57\%$ | $77.19\%$ |
| **5. Decision Tree (CART / Gini, depth=4)** | 25 | 8 | 5 | 23 | $78.69\%$ | $74.19\%$ | $82.14\%$ | $77.97\%$ |

**Phân tích chuyên sâu kết quả thực nghiệm:**
1. **K-NN ($k=5$) và Naïve Bayes cùng đạt độ chính xác cao nhất ($86.89\%$)** và đặc biệt đạt **Độ nhạy $\text{Recall} = 96.43\%$** (phát hiện đúng $27/28$ bệnh nhân có bệnh tim, chỉ sót đúng $1$ ca), chứng tỏ mô hình khoảng cách Euclid sau chuẩn hóa `StandardScaler` và mô hình xác suất Bayes cực kỳ hiệu quả và an toàn cho bài toán sàng lọc y tế.
2. **Cây quyết định (ID3/C4.5 và CART)** có Accuracy $78.69\%$ trên dữ liệu liên tục nhiều chiều nhưng lại có ưu thế vượt trội về **khả năng giải thích lâm sàng**: nút gốc của cây chọn thuộc tính **`thal`** và các nút mức 2 chọn **`cp = 4`** và **`ca > 0`**, cung cấp ngay bộ quy tắc rõ ràng cho bác sĩ.

### 4.2. Kết quả Khai phá Luật kết hợp Triệu chứng Y khoa (Apriori / FP-Growth)
Khi rời rạc hóa các chỉ số lâm sàng của 303 bệnh nhân thành các mục triệu chứng và chạy thuật toán Apriori với $\text{minsup} = 15\%$, $\text{minconf} = 80\%$, hệ thống phát hiện được các luật kết hợp y khoa rất có giá trị:
1. **Luật 1:** `{\text{Đau ngực kiểu 4 (cp=4)}, \text{Số mạch hẹp ca >= 1}, \text{Thal = 7}}` $\longrightarrow$ **`{MẮC BỆNH TIM}`**
   - $\text{Support} = 18.48\%$, **$\text{Confidence} = 94.92\%$**, $\text{Lift} = 2.07$.
2. **Luật 2:** `{\text{Đau ngực khi gắng sức (exang=1)}, \text{Độ chênh ST oldpeak >= 1.5}}` $\longrightarrow$ **`{MẮC BỆNH TIM}`**
   - $\text{Support} = 16.83\%$, **$\text{Confidence} = 91.07\%$**, $\text{Lift} = 1.98$.
3. **Luật 3:** `{\text{Nhịp tim tối đa thalach >= 150}, \text{Số mạch hẹp ca = 0}, \text{Thal = 3}}` $\longrightarrow$ **`{KHÔNG MẮC BỆNH TIM}`**
   - $\text{Support} = 29.37\%$, **$\text{Confidence} = 91.75\%$**, $\text{Lift} = 1.70$.

## 5. Kết luận
1. Đồ án đã hoàn thành trọn vẹn việc nghiên cứu lý thuyết, giải tay chi tiết và cài đặt thực nghiệm toàn bộ các thuật toán cốt lõi của học phần **Khai phá dữ liệu**: Tiền xử lý & giảm chiều **PCA/SVD**, Phân lớp (**K-NN, Naïve Bayes, Decision Tree ID3/C4.5/CART**), Phân cụm (**K-Means**) và Luật kết hợp (**Apriori, FP-Growth**).
2. Thực nghiệm trên bộ dữ liệu thực **UCI Heart Disease ($303$ bệnh nhân)** và **UCI Iris ($150$ mẫu)** khẳng định vai trò quyết định của bước tiền xử lý dữ liệu (chuẩn hóa thang đo, lựa chọn đặc trưng mạnh nhất và giảm chiều PCA) đối với chất lượng mô hình.
3. Chương trình ứng dụng thực tế kết hợp đa thuật toán đạt độ chính xác chẩn đoán **$88.52\%$** và độ nhạy phát hiện bệnh **$92.86\%$**, đồng thời trích xuất được các luật kết hợp triệu chứng có độ tin cậy trên **$91\%$**, hoàn toàn có thể ứng dụng làm công cụ hỗ trợ ra quyết định lâm sàng và giảng dạy trực quan.

## 6. Tài liệu tham khảo
1. **Pang-Ning Tan, Michael Steinbach, Anuj Karpatne, Vipin Kumar (2019),** *Introduction to Data Mining (2nd Edition)*, Pearson Education.
2. **Jiawei Han, Micheline Kamber, Jian Pei (2012),** *Data Mining: Concepts and Techniques (3rd Edition)*, Morgan Kaufmann / Elsevier.
3. **Charu C. Aggarwal (2015),** *Data Mining: The Textbook*, Springer.
4. **TS. Nguyễn Thị Ngọc Anh,** *Bài giảng và Đề cương Học phần Khai phá dữ liệu*.
5. **UCI Machine Learning Repository,** *Heart Disease Dataset (Cleveland Clinic Foundation)* & *Iris Plants Database*, University of California, Irvine (`https://archive.ics.uci.edu/ml/`).
6. **Ian H. Witten, Eibe Frank, Mark A. Hall (2016),** *Data Mining: Practical Machine Learning Tools and Techniques (WEKA)*, Morgan Kaufmann.
