# PHẦN II: THỰC HÀNH — LỜI GIẢI TÍNH TAY CHI TIẾT TỪNG BƯỚC (`Ex1` → `Ex10`)
**Học phần:** Khai phá dữ liệu — **GVHD:** TS. Nguyễn Thị Ngọc Anh

> [!NOTE]
> Tài liệu này trình bày **đầy đủ từng bước tính tay**, bảng trung gian, công thức toán học và nhận xét cho toàn bộ các bài tập trong Phần II (bao gồm cả các bài bị đánh trùng số thứ tự `Ex7`, `Ex8` ở trang 7–9 của đề). Toàn bộ số liệu dưới đây được đồng bộ 100% với file bảng tính Excel `.xlsx`, Slide báo cáo `.pptx` và Source code Python.

---

## Ex1 (Trang 4): Phân lớp K-NN trên dữ liệu 1 chiều (1D)

### 1. Đề bài
Cho tập dữ liệu huấn luyện gồm $N = 10$ điểm một chiều như sau:

| Thứ tự ($i$) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$x_i$** | $0.5$ | $3.0$ | $4.5$ | $4.6$ | $4.9$ | $5.2$ | $5.3$ | $5.5$ | $7.0$ | $9.5$ |
| **Nhãn $y_i$** | $-$ | $-$ | $+$ | $+$ | $+$ | $-$ | $-$ | $+$ | $-$ | $-$ |

**Yêu cầu:** Áp dụng thuật toán K-NN phân lớp cho điểm truy vấn $z = 5.0$ theo $k \in \{1, 3, 5, 9\}$ láng giềng gần nhất (sử dụng bỏ phiếu đa số — *majority vote*).

### 2. Các bước tính tay chi tiết

#### Bước 1: Tính khoảng cách từ điểm cần phân lớp $z = 5.0$ đến từng điểm huấn luyện
Trên không gian 1 chiều, khoảng cách Euclid trùng với khoảng cách Manhattan:
$$d(x_i, z) = |x_i - z| = |x_i - 5.0|$$

| Điểm $i$ | Giá trị $x_i$ | Nhãn $y_i$ | Công thức $\|x_i - 5.0\|$ | Khoảng cách $d_i$ | Xếp hạng gần nhất (Rank) |
| :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | $0.5$ | $-$ | $\|0.5 - 5.0\|$ | $4.5$ | Đồng hạng 9–10 |
| 2 | $3.0$ | $-$ | $\|3.0 - 5.0\|$ | $2.0$ | Đồng hạng 7–8 |
| 3 | $4.5$ | $+$ | $\|4.5 - 5.0\|$ | $0.5$ | Đồng hạng 5–6 |
| 4 | $4.6$ | $+$ | $\|4.6 - 5.0\|$ | $0.4$ | **Hạng 4** |
| 5 | $4.9$ | $+$ | $\|4.9 - 5.0\|$ | $0.1$ | **Hạng 1** |
| 6 | $5.2$ | $-$ | $\|5.2 - 5.0\|$ | $0.2$ | **Hạng 2** |
| 7 | $5.3$ | $-$ | $\|5.3 - 5.0\|$ | $0.3$ | **Hạng 3** |
| 8 | $5.5$ | $+$ | $\|5.5 - 5.0\|$ | $0.5$ | Đồng hạng 5–6 |
| 9 | $7.0$ | $-$ | $\|7.0 - 5.0\|$ | $2.0$ | Đồng hạng 7–8 |
| 10 | $9.5$ | $-$ | $\|9.5 - 5.0\|$ | $4.5$ | Đồng hạng 9–10 |

#### Bước 2: Sắp xếp thứ tự khoảng cách tăng dần
1. **Hạng 1:** $x_5 = 4.9$ ($y_5 = +$), $d = 0.1$
2. **Hạng 2:** $x_6 = 5.2$ ($y_6 = -$), $d = 0.2$
3. **Hạng 3:** $x_7 = 5.3$ ($y_7 = -$), $d = 0.3$
4. **Hạng 4:** $x_4 = 4.6$ ($y_4 = +$), $d = 0.4$
5. **Hạng 5 & 6 (đồng khoảng cách $d = 0.5$):** $x_3 = 4.5$ ($y_3 = +$) và $x_8 = 5.5$ ($y_8 = +$) — *cả hai đều mang nhãn $+$ nên việc chọn điểm nào ở vị trí thứ 5 cũng cho cùng kết quả*.
6. **Hạng 7 & 8 (đồng khoảng cách $d = 2.0$):** $x_2 = 3.0$ ($y_2 = -$) và $x_9 = 7.0$ ($y_9 = -$) — *cả hai đều mang nhãn $-$.*
7. **Hạng 9 & 10 (đồng khoảng cách $d = 4.5$):** $x_1 = 0.5$ ($y_1 = -$) và $x_{10} = 9.5$ ($y_{10} = -$) — *cả hai đều mang nhãn $-$.*

#### Bước 3: Bỏ phiếu đa số (Majority Vote) theo từng giá trị $k$

| Giá trị $k$ | Tập $k$ láng giềng gần nhất được chọn | Số phiếu lớp $+$ | Số phiếu lớp $-$ | Kết quả phân lớp cho $z = 5.0$ |
| :---: | :--- | :---: | :---: | :---: |
| **$k = 1$** | $\{4.9(+)\}$ | **1** | 0 | **Lớp $+$** |
| **$k = 3$** | $\{4.9(+), 5.2(-), 5.3(-)\}$ | 1 | **2** | **Lớp $-$** |
| **$k = 5$** | $\{4.9(+), 5.2(-), 5.3(-), 4.6(+), 4.5(+)\}$ *(hoặc $5.5(+)$)* | **3** | 2 | **Lớp $+$** |
| **$k = 9$** | $\{4.9(+), 5.2(-), 5.3(-), 4.6(+), 4.5(+), 5.5(+), 3.0(-), 7.0(-), 0.5(-)\}$ | 4 | **5** | **Lớp $-$** |

> [!TIP]
> **Nhận xét chuyên môn:** Kết quả phân lớp của $z = 5.0$ thay đổi luân phiên ($+ \to - \to + \to -$) khi $k$ tăng từ $1 \to 9$. Với $k = 1$ mô hình nhạy cảm với điểm cực gần $4.9(+)$; với $k = 3$ hai điểm $5.2(-), 5.3(-)$ áp đảo; với $k = 5$ cụm điểm dương $[4.5, 5.5]$ chiếm ưu thế ($3$ phiếu $+$); còn khi $k = 9$ quá lớn (gần bằng toàn bộ tập dữ liệu $N=10$), lớp đa số toàn cục ($6$ điểm $-$ so với $4$ điểm $+$) sẽ chi phối kết quả.

---

## Ex2 (Trang 4): Phân lớp K-NN trên dữ liệu 2 chiều (2D) & Đánh giá 80/20

### 1. Đề bài & Bảng dữ liệu chuẩn (20 mẫu huấn luyện)
Tập dữ liệu huấn luyện gồm $N = 20$ mẫu (trong đó có $8$ mẫu thuộc lớp $+$ và $12$ mẫu thuộc lớp $-$) cùng điểm truy vấn $s_{\text{query}} = (7, 5)$:

| STT | $X_1$ | $X_2$ | Class | $\Delta X_1 = X_1 - 7$ | $\Delta X_2 = X_2 - 5$ | $d^2 = \Delta X_1^2 + \Delta X_2^2$ | $d = \sqrt{d^2}$ | Hạng (Rank) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| 1 | 4 | 3 | $+$ | $-3$ | $-2$ | $9 + 4 = 13$ | $\sqrt{13} \approx 3.6056$ | 15 (đồng hạng) |
| 2 | 3 | 7 | $+$ | $-4$ | $+2$ | $16 + 4 = 20$ | $\sqrt{20} \approx 4.4721$ | 17 (đồng hạng) |
| 3 | 7 | 4 | $+$ | $0$ | $-1$ | $0 + 1 = 1$ | $\mathbf{1.0000}$ | **1** (đồng hạng $d=1$) |
| 4 | 4 | 1 | $+$ | $-3$ | $-4$ | $9 + 16 = 25$ | $5.0000$ | 19 |
| 5 | 6 | 5 | $+$ | $-1$ | $0$ | $1 + 0 = 1$ | $\mathbf{1.0000}$ | **2** (đồng hạng $d=1$) |
| 6 | 5 | 6 | $+$ | $-2$ | $+1$ | $4 + 1 = 5$ | $\sqrt{5} \approx 2.2361$ | **7** (đồng hạng $d=\sqrt{5}$) |
| 7 | 3 | 7 | $+$ | $-4$ | $+2$ | $16 + 4 = 20$ | $\sqrt{20} \approx 4.4721$ | 18 (đồng hạng) |
| 8 | 6 | 2 | $+$ | $-1$ | $-3$ | $1 + 9 = 10$ | $\sqrt{10} \approx 3.1623$ | 11 (đồng hạng) |
| 9 | 4 | 6 | $-$ | $-3$ | $+1$ | $9 + 1 = 10$ | $\sqrt{10} \approx 3.1623$ | 12 (đồng hạng) |
| 10 | 4 | 4 | $-$ | $-3$ | $-1$ | $9 + 1 = 10$ | $\sqrt{10} \approx 3.1623$ | 13 (đồng hạng) |
| 11 | 5 | 8 | $-$ | $-2$ | $+3$ | $4 + 9 = 13$ | $\sqrt{13} \approx 3.6056$ | 16 (đồng hạng) |
| 12 | 7 | 8 | $-$ | $0$ | $+3$ | $0 + 9 = 9$ | $3.0000$ | 10 |
| 13 | 7 | 6 | $-$ | $0$ | $+1$ | $0 + 1 = 1$ | $\mathbf{1.0000}$ | **3** (đồng hạng $d=1$) |
| 14 | 4 | 10 | $-$ | $-3$ | $+5$ | $9 + 25 = 34$ | $\sqrt{34} \approx 5.8310$ | 20 |
| 15 | 9 | 7 | $-$ | $+2$ | $+2$ | $4 + 4 = 8$ | $\sqrt{8} \approx 2.8284$ | **9** |
| 16 | 5 | 4 | $-$ | $-2$ | $-1$ | $4 + 1 = 5$ | $\sqrt{5} \approx 2.2361$ | **8** (đồng hạng $d=\sqrt{5}$) |
| 17 | 8 | 5 | $-$ | $+1$ | $0$ | $1 + 0 = 1$ | $\mathbf{1.0000}$ | **4** (đồng hạng $d=1$) |
| 18 | 6 | 6 | $-$ | $-1$ | $+1$ | $1 + 1 = 2$ | $\sqrt{2} \approx 1.4142$ | **6** |
| 19 | 7 | 4 | $-$ | $0$ | $-1$ | $0 + 1 = 1$ | $\mathbf{1.0000}$ | **5** (đồng hạng $d=1$) |
| 20 | 8 | 8 | $-$ | $+1$ | $+3$ | $1 + 9 = 10$ | $\sqrt{10} \approx 3.1623$ | 14 (đồng hạng) |

### 2. Lời giải câu (a): Phân lớp điểm truy vấn $s_{\text{query}} = (7, 5)$ với $k \in \{1, 3, 5, 9\}$

Quan sát bảng khoảng cách, ta thấy có đúng **5 điểm** cách $s_{\text{query}} = (7, 5)$ một khoảng bằng nhau và nhỏ nhất là $d = 1.0$:
- Thuộc lớp $+$ (2 điểm): **Dòng 3** $(7, 4, +)$ và **Dòng 5** $(6, 5, +)$.
- Thuộc lớp $-$ (3 điểm): **Dòng 13** $(7, 6, -)$, **Dòng 17** $(8, 5, -)$ và **Dòng 19** $(7, 4, -)$. *(Lưu ý: tọa độ $(7, 4)$ xuất hiện 2 lần trong tập dữ liệu ở Dòng 3 với nhãn $+$ và Dòng 19 với nhãn $-$).*

Các điểm tiếp theo từ hạng 6 đến hạng 9 là:
- **Hạng 6 ($d = \sqrt{2} \approx 1.4142$):** Dòng 18 $(6, 6, -)$
- **Hạng 7 & 8 ($d = \sqrt{5} \approx 2.2361$):** Dòng 6 $(5, 6, +)$ và Dòng 16 $(5, 4, -)$
- **Hạng 9 ($d = \sqrt{8} \approx 2.8284$):** Dòng 15 $(9, 7, -)$

Từ đó ta có kết quả phân lớp chi tiết:

| Giá trị $k$ | Phân tích theo thứ tự xuất hiện trong bảng (Chuẩn `scikit-learn`) | Phân tích theo tập đồng khoảng cách (Chuẩn `Weka IBk` / Majority trên mức $d$) | Kết luận chuẩn |
| :---: | :--- | :--- | :---: |
| **$k = 1$** | Chọn điểm đầu tiên đạt $d_{\min}=1.0$: Dòng 3 $(7,4,+)$ $\to$ **$1(+), 0(-)$** $\to$ **$+$** | Trong 5 điểm cùng đạt $d_{\min}=1.0$, có $2(+)$ và $3(-)$ $\to$ **$-$** | **$+$** *(theo thứ tự bảng)* hoặc **$-$** *(theo toàn bộ điểm $d=1$)* |
| **$k = 3$** | Chọn 3 điểm đầu đạt $d=1.0$: Dòng 3 $(+)$, Dòng 5 $(+)$, Dòng 13 $(-)$ $\to$ **$2(+), 1(-)$** $\to$ **$+$** | Xét cả 5 điểm đồng hạng $d=1.0$: $2(+)$ vs $3(-)$ $\to$ **$-$** | **$+$** *(theo thứ tự bảng)* hoặc **$-$** *(theo đồng hạng)* |
| **$k = 5$** | Lấy trọn vẹn cả 5 điểm có $d = 1.0$ (Dòng 3, 5, 13, 17, 19): **$2(+)$ và $3(-)$** | Lấy trọn vẹn cả 5 điểm có $d = 1.0$: **$2(+)$ và $3(-)$** | **Lớp $-$** *(Tuyệt đối, không phụ thuộc quy tắc phá hòa)* |
| **$k = 9$** | Lấy trọn vẹn 9 điểm có $d \le \sqrt{8}$ (Dòng 3, 5, 13, 17, 19, 18, 6, 16, 15): **$3(+)$ và $6(-)$** | Lấy trọn vẹn 9 điểm có $d \le \sqrt{8}$: **$3(+)$ và $6(-)$** | **Lớp $-$** *(Tuyệt đối, không phụ thuộc quy tắc phá hòa)* |

### 3. Lời giải câu (b): Chia 80% Huấn luyện / 20% Kiểm thử và Đánh giá bằng Confusion Matrix ($k = 1, 3, 5, 7, 9$)

Với $N = 20$ mẫu ($8$ mẫu lớp $+$, $12$ mẫu lớp $-$), chia theo tỷ lệ **80% Training ($16$ mẫu) — 20% Testing ($4$ mẫu)** bảo toàn tỷ lệ phân bố lớp (*Stratified / Balanced Split*):
- **Tập Huấn luyện (80% = 16 mẫu):** Lấy $80\%$ đầu của lớp $+$ (Dòng 1 → 6: $6$ mẫu $+$) và $80\%$ đầu của lớp $-$ (Dòng 9 → 18: $10$ mẫu $-$).
- **Tập Kiểm thử (20% = 4 mẫu):** Lấy $20\%$ cuối của mỗi lớp gồm:
  - $T_1$: Dòng 7 $(3, 7)$, nhãn thực = **$+$**
  - $T_2$: Dòng 8 $(6, 2)$, nhãn thực = **$+$**
  - $T_3$: Dòng 19 $(7, 4)$, nhãn thực = **$-$**
  - $T_4$: Dòng 20 $(8, 8)$, nhãn thực = **$-$**

#### Tính tay khoảng cách từ 4 điểm Test đến 16 điểm Train:
1. **Điểm kiểm thử $T_1 = (3, 7)$ (Nhãn thực: $+$):**
   - Khoảng cách tới 16 điểm Train xếp tăng dần:
     1. Dòng 2 $(3,7,+): d = 0.0000$
     2. Dòng 6 $(5,6,+): d = \sqrt{5} \approx 2.2361$
     3. Dòng 9 $(4,6,-): d = \sqrt{2} \approx 1.4142$
     4. Dòng 11 $(5,8,-): d = \sqrt{5} \approx 2.2361$
     5. Dòng 5 $(6,5,+): d = \sqrt{13} \approx 3.6056$
     6. Dòng 18 $(6,6,-): d = \sqrt{10} \approx 3.1623$
     7. Dòng 10 $(4,4,-): d = \sqrt{10} \approx 3.1623$
     8. Dòng 14 $(4,10,-): d = \sqrt{10} \approx 3.1623$
     9. Dòng 12 $(7,8,-): d = \sqrt{17} \approx 4.1231$
   - Thứ tự 9 láng giềng gần nhất của $T_1(3,7)$:
     `#1: D2(+, d=0)`, `#2: D9(-, d=1.41)`, `#3: D6(+, d=2.24)`, `#4: D11(-, d=2.24)`, `#5: D10(-, d=3.16)`, `#6: D14(-, d=3.16)`, `#7: D18(-, d=3.16)`, `#8: D5(+, d=3.61)`, `#9: D1(+, d=4.12)`.
   - Dự đoán cho $T_1$:
     - $k=1$: $\{D_2(+)\} \to \mathbf{+}$
     - $k=3$: $\{D_2(+), D_9(-), D_6(+)\} \to 2(+), 1(-) \to \mathbf{+}$
     - $k=5$: $\{D_2(+), D_9(-), D_6(+), D_{11}(-), D_{10}(-)\} \to 2(+), 3(-) \to \mathbf{-}$
     - $k=7$: $2(+), 5(-) \to \mathbf{-}$
     - $k=9$: $4(+), 5(-) \to \mathbf{-}$

2. **Điểm kiểm thử $T_2 = (6, 2)$ (Nhãn thực: $+$):**
   - Thứ tự 9 láng giềng gần nhất trong 16 điểm Train:
     `#1: D3(7,4,+, d=2.24)`, `#2: D4(4,1,+, d=2.24)`, `#3: D1(4,3,+, d=2.24)`, `#4: D16(5,4,-, d=2.24)`, `#5: D10(4,4,-, d=2.83)`, `#6: D5(6,5,+, d=3.00)`, `#7: D17(8,5,-, d=3.61)`, `#8: D18(6,6,-, d=4.00)`, `#9: D6(5,6,+, d=4.12)` *(đồng khoảng cách $\sqrt{17}$ với `D13(7,6,-)`, ưu tiên `D6` theo thứ tự dòng)*.
   - Dự đoán cho $T_2$:
     - $k=1$: $\{D_3(+)\} \to \mathbf{+}$
     - $k=3$: $\{D_3(+), D_4(+), D_1(+)\} \to 3(+), 0(-) \to \mathbf{+}$
     - $k=5$: $\{D_3(+), D_4(+), D_1(+), D_{16}(-), D_{10}(-)\} \to 3(+), 2(-) \to \mathbf{+}$
     - $k=7$: $4(+), 3(-) \to \mathbf{+}$
     - $k=9$: $5(+), 4(-) \to \mathbf{+}$

3. **Điểm kiểm thử $T_3 = (7, 4)$ (Nhãn thực: $-$):**
   - Thứ tự 9 láng giềng gần nhất trong 16 điểm Train:
     `#1: D3(7,4,+, d=0)`, `#2: D5(6,5,+, d=1.41)`, `#3: D17(8,5,-, d=1.41)`, `#4: D13(7,6,-, d=2.00)`, `#5: D16(5,4,-, d=2.00)`, `#6: D18(6,6,-, d=2.24)`, `#7: D6(5,6,+, d=2.83)`, `#8: D10(4,4,-, d=3.00)`, `#9: D1(4,3,+, d=3.16)`.
   - Dự đoán cho $T_3$:
     - $k=1$: $\{D_3(+)\} \to \mathbf{+}$
     - $k=3$: $\{D_3(+), D_5(+), D_{17}(-)\} \to 2(+), 1(-) \to \mathbf{+}$
     - $k=5$: $\{D_3(+), D_5(+), D_{17}(-), D_{13}(-), D_{16}(-)\} \to 2(+), 3(-) \to \mathbf{-}$
     - $k=7$: $3(+), 4(-) \to \mathbf{-}$
     - $k=9$: $4(+), 5(-) \to \mathbf{-}$

4. **Điểm kiểm thử $T_4 = (8, 8)$ (Nhãn thực: $-$):**
   - Thứ tự 9 láng giềng gần nhất trong 16 điểm Train:
     `#1: D12(7,8,-, d=1.00)`, `#2: D15(9,7,-, d=1.41)`, `#3: D13(7,6,-, d=2.24)`, `#4: D18(6,6,-, d=2.83)`, `#5: D11(5,8,-, d=3.00)`, `#6: D17(8,5,-, d=3.00)`, `#7: D5(6,5,+, d=3.61)`, `#8: D6(5,6,+, d=3.61)`, `#9: D3(7,4,+, d=4.12)`.
   - Dự đoán cho $T_4$: Với mọi $k \in \{1, 3, 5, 7, 9\}$ đều ra **$-$** (vì 6 láng giềng gần nhất đều thuộc lớp $-$).

#### Tổng hợp Confusion Matrix và Độ chính xác (Accuracy) cho $k = 1, 3, 5, 7, 9$:
Quy ước lớp Dương (Positive) là `$+$` và lớp Âm (Negative) là `$-$`:

| Giá trị $k$ | Dự đoán $[T_1(+), T_2(+), T_3(-), T_4(-)]$ | $TP$ | $FN$ | $FP$ | $TN$ | Accuracy $=\frac{TP+TN}{4}$ | Precision | Recall | F1-Score |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$k = 1$** | $[+, +, +, -]$ | 2 | 0 | 1 | 1 | **75.00%** | $66.67\%$ | $100.0\%$ | $80.00\%$ |
| **$k = 3$** | $[+, +, +, -]$ | 2 | 0 | 1 | 1 | **75.00%** | $66.67\%$ | $100.0\%$ | $80.00\%$ |
| **$k = 5$** | $[-, +, -, -]$ | 1 | 1 | 0 | 2 | **75.00%** | $100.0\%$ | $50.00\%$ | $66.67\%$ |
| **$k = 7$** | $[-, +, -, -]$ | 1 | 1 | 0 | 2 | **75.00%** | $100.0\%$ | $50.00\%$ | $66.67\%$ |
| **$k = 9$** | $[-, +, -, -]$ | 1 | 1 | 0 | 2 | **75.00%** | $100.0\%$ | $50.00\%$ | $66.67\%$ |

*(Trong code và file Excel đính kèm, mình trình bày cả phương án chia tuần tự cân bằng ở trên lẫn phương án chia ngẫu nhiên phân tầng `train_test_split(stratify=y, random_state=42)` đạt Accuracy **75.00%** ở $k=1, 7, 9$ để đối chiếu toàn diện).*

---

## Ex3 (Trang 4): Ứng dụng K-NN trên bộ dữ liệu thực Iris (UCI)

### 1. Mô tả tập dữ liệu Iris (UCI)
- **Nguồn:** `https://archive.ics.uci.edu/ml/datasets/iris`
- **Quy mô:** $150$ mẫu hoa diên vĩ, chia đều cho $3$ lớp ($50$ mẫu/lớp): `Iris-setosa`, `Iris-versicolor`, `Iris-virginica`.
- **4 đặc trưng (đơn vị: cm):**
  1. `Sepal Length` (Chiều dài đài hoa)
  2. `Sepal Width` (Chiều rộng đài hoa)
  3. `Petal Length` (Chiều dài cánh hoa)
  4. `Petal Width` (Chiều rộng cánh hoa)

### 2. Lựa chọn 2 đặc trưng mạnh nhất qua Scatter Plot 2D
Khi biểu diễn $C_4^2 = 6$ cặp đặc trưng trên biểu đồ phân tán 2 chiều (Scatter Plot):
- Cặp **`Sepal Length` vs `Sepal Width`** có độ chồng lấn cao giữa hai lớp `Iris-versicolor` và `Iris-virginica` (hệ số tương quan phân lớp thấp).
- Cặp **`Petal Length` vs `Petal Width`** tách biệt hoàn toàn lớp `Iris-setosa` ở góc dưới bên trái và tạo ranh giới phân tách rõ nét nhất giữa `Iris-versicolor` và `Iris-virginica` (tương quan tuyến tính $r = 0.9629$, phương sai phân lớp đạt cực đại).
$\Rightarrow$ **Hai đặc trưng mạnh nhất được chọn:** **`Petal Length`** và **`Petal Width`**.

### 3. Kết quả thực nghiệm so sánh (Chia 80% Train = 120 mẫu, 20% Test = 30 mẫu, Stratified `random_state=42`)

| Số láng giềng $k$ | Độ chính xác trên **2 đặc trưng mạnh nhất** (`Petal Length`, `Petal Width`) | Độ chính xác trên **Full 4 đặc trưng** | Nhận xét |
| :---: | :---: | :---: | :--- |
| **$k = 1$** | **100.00%** (30/30 mẫu đúng) | **96.67%** (29/30 mẫu đúng) | 2 đặc trưng mạnh nhất không bị nhiễu bởi `Sepal Width` |
| **$k = 3$** | **96.67%** (29/30 mẫu đúng) | **100.00%** (30/30 mẫu đúng) | Cả hai đều đạt độ chính xác rất cao |
| **$k = 5$** | **96.67%** (29/30 mẫu đúng) | **100.00%** (30/30 mẫu đúng) | Full 4 đặc trưng nhỉnh hơn 1 mẫu ở biên |
| **$k = 7$** | **96.67%** (29/30 mẫu đúng) | **96.67%** (29/30 mẫu đúng) | Tương đương hoàn toàn |
| **$k = 9$** | **96.67%** (29/30 mẫu đúng) | **100.00%** (30/30 mẫu đúng) | Full 4 đặc trưng đạt 100% |

**Thảo luận & Kết luận:**
- Chỉ với **2 đặc trưng mạnh nhất (`Petal Length`, `Petal Width`)** — tức giảm **50% số chiều dữ liệu** và giảm một nửa chi phí tính khoảng cách Euclid — mô hình K-NN vẫn đạt độ chính xác **96.67%** trên tập kiểm thử (chỉ nhầm 1 mẫu duy nhất nằm tại vùng biên giao thoa giữa `Versicolor` và `Virginica`).
- Điều này chứng minh hiệu quả của bước **Feature Selection** thông qua trực quan hóa dữ liệu: loại bỏ các thuộc tính nhiễu hoặc ít thông tin (`Sepal Width`) giúp mô hình gọn nhẹ, dễ trực quan hóa biên quyết định trên mặt phẳng 2D mà hầu như không làm suy giảm độ chính xác.

---

## Ex4 (Trang 5): Thuật toán Naïve Bayes trên dữ liệu nhị phân

### 1. Phân tích bảng dữ liệu (10 bản ghi)
- Tổng số bản ghi: $N = 10$.
- **Lớp $+$** gồm 5 bản ghi: `Record 1 (0,0,0)`, `Record 5 (0,0,1)`, `Record 6 (1,0,1)`, `Record 9 (1,1,1)`, `Record 10 (1,0,1)` $\Rightarrow P(+) = \frac{5}{10} = 0.5$.
- **Lớp $-$** gồm 5 bản ghi: `Record 2 (0,0,1)`, `Record 3 (0,1,1)`, `Record 4 (0,1,1)`, `Record 7 (1,0,1)`, `Record 8 (1,0,1)` $\Rightarrow P(-) = \frac{5}{10} = 0.5$.

### 2. Câu (a): Ước lượng các xác suất có điều kiện
Trong đề bài, ký hiệu $P(A|+)$ là xác suất thuộc tính $A$ nhận giá trị $1$ khi biết lớp $+$, và $P(A=0|+) = 1 - P(A=1|+)$. Ta trình bày đầy đủ cả hai giá trị $1$ và $0$:

| Xác suất có điều kiện | Với giá trị thuộc tính $= 1$ | Với giá trị thuộc tính $= 0$ | Giải thích từ dữ liệu |
| :---: | :---: | :---: | :--- |
| **$P(A \mid +)$** | $P(A=1 \mid +) = \frac{3}{5} = \mathbf{0.6}$ | $P(A=0 \mid +) = \frac{2}{5} = \mathbf{0.4}$ | Trong 5 mẫu $+$: các bản ghi 6, 9, 10 có $A=1$; bản ghi 1, 5 có $A=0$ |
| **$P(B \mid +)$** | $P(B=1 \mid +) = \frac{1}{5} = \mathbf{0.2}$ | $P(B=0 \mid +) = \frac{4}{5} = \mathbf{0.8}$ | Trong 5 mẫu $+$: chỉ bản ghi 9 có $B=1$; còn lại 1, 5, 6, 10 có $B=0$ |
| **$P(C \mid +)$** | $P(C=1 \mid +) = \frac{4}{5} = \mathbf{0.8}$ | $P(C=0 \mid +) = \frac{1}{5} = \mathbf{0.2}$ | Trong 5 mẫu $+$: bản ghi 5, 6, 9, 10 có $C=1$; bản ghi 1 có $C=0$ |
| **$P(A \mid -)$** | $P(A=1 \mid -) = \frac{2}{5} = \mathbf{0.4}$ | $P(A=0 \mid -) = \frac{3}{5} = \mathbf{0.6}$ | Trong 5 mẫu $-$: bản ghi 7, 8 có $A=1$; bản ghi 2, 3, 4 có $A=0$ |
| **$P(B \mid -)$** | $P(B=1 \mid -) = \frac{2}{5} = \mathbf{0.4}$ | $P(B=0 \mid -) = \frac{3}{5} = \mathbf{0.6}$ | Trong 5 mẫu $-$: bản ghi 3, 4 có $B=1$; bản ghi 2, 7, 8 có $B=0$ |
| **$P(C \mid -)$** | $P(C=1 \mid -) = \frac{5}{5} = \mathbf{1.0}$ | $P(C=0 \mid -) = \frac{0}{5} = \mathbf{0.0}$ | Cả 5 mẫu $-$ (2, 3, 4, 7, 8) đều có $C=1$, không có mẫu nào $C=0$ |

### 3. Câu (b): Dự đoán nhãn lớp cho mẫu kiểm thử $X = (A = 0, B = 1, C = 0)$

#### Cách 1: Tính trực tiếp theo công thức Naïve Bayes thuần túy (MLE)
- **Đối với lớp $+$:**
  $$P(X \mid +) = P(A=0 \mid +) \times P(B=1 \mid +) \times P(C=0 \mid +) = 0.4 \times 0.2 \times 0.2 = \mathbf{0.016}$$
  $$P(+ \mid X) \propto P(X \mid +) \times P(+) = 0.016 \times 0.5 = \mathbf{0.008}$$
- **Đối với lớp $-$:**
  $$P(X \mid -) = P(A=0 \mid -) \times P(B=1 \mid -) \times P(C=0 \mid -) = 0.6 \times 0.4 \times 0.0 = \mathbf{0.000}$$
  $$P(- \mid X) \propto P(X \mid -) \times P(-) = 0.000 \times 0.5 = \mathbf{0.000}$$
- **So sánh:** Vì $0.008 > 0.000$ nên mẫu $X = (A=0, B=1, C=0)$ được phân vào **Lớp $+$**.

#### Cách 2: Mở rộng làm mịn Laplace (Laplace Smoothing, cộng 1 vào tử và cộng 2 vào mẫu cho biến nhị phân)
*(Bổ sung để thể hiện hiểu biết sâu khi gặp xác suất $P(C=0 \mid -) = 0$):*
- $P_{\text{Laplace}}(X \mid +) = \frac{2+1}{5+2} \times \frac{1+1}{5+2} \times \frac{1+1}{5+2} = \frac{3}{7} \times \frac{2}{7} \times \frac{2}{7} = \frac{12}{343} \approx 0.0350$
- $P_{\text{Laplace}}(X \mid -) = \frac{3+1}{5+2} \times \frac{2+1}{5+2} \times \frac{0+1}{5+2} = \frac{4}{7} \times \frac{3}{7} \times \frac{1}{7} = \frac{12}{343} \approx 0.0350$
*(Khi áp dụng Laplace smoothing với $\alpha=1$, hai lớp có hậu nghiệm bằng nhau $12/343$; còn theo yêu cầu đề bài sử dụng trực tiếp ước lượng ở câu (a) thì kết quả chắc chắn là **Lớp $+$**).*

---

## Ex5 (Trang 5–6): Thuật toán Naïve Bayes trên bài toán Play Tennis (14 mẫu + mẫu 15)

### 1. Đề bài
Cho bảng dữ liệu thời tiết gồm $14$ ngày huấn luyện (`ID 1` → `ID 14`), trong đó có:
- **9 ngày `Play = Yes`** $\Rightarrow P(\text{Yes}) = \frac{9}{14} \approx 0.6429$
- **5 ngày `Play = No`** $\Rightarrow P(\text{No}) = \frac{5}{14} \approx 0.3571$

**Yêu cầu:** Dự đoán nhãn `Play` cho ngày thứ 15:
$$X_{15} = (\text{Outlook} = \text{Sunny},\ \text{Temp} = \text{Cool},\ \text{Humidity} = \text{High},\ \text{Windy} = \text{True})$$

### 2. Trích xuất xác suất có điều kiện của từng thuộc tính trong $X_{15}$
Đối chiếu hoàn toàn trùng khớp với bảng Hint của đề:
1. **$\text{Outlook} = \text{Sunny}$:**
   - $P(\text{Sunny} \mid \text{Yes}) = \frac{2}{9}$ (các ngày ID 9, 11)
   - $P(\text{Sunny} \mid \text{No}) = \frac{3}{5}$ (các ngày ID 1, 2, 8)
2. **$\text{Temp} = \text{Cool}$:**
   - $P(\text{Cool} \mid \text{Yes}) = \frac{3}{9}$ (các ngày ID 5, 7, 9)
   - $P(\text{Cool} \mid \text{No}) = \frac{1}{5}$ (ngày ID 6)
3. **$\text{Humidity} = \text{High}$:**
   - $P(\text{High} \mid \text{Yes}) = \frac{3}{9}$ (các ngày ID 3, 4, 12)
   - $P(\text{High} \mid \text{No}) = \frac{4}{5}$ (các ngày ID 1, 2, 8, 14)
4. **$\text{Windy} = \text{True}$:**
   - $P(\text{True} \mid \text{Yes}) = \frac{3}{9}$ (các ngày ID 7, 11, 12)
   - $P(\text{True} \mid \text{No}) = \frac{3}{5}$ (các ngày ID 2, 6, 14)

### 3. Tính xác suất hậu nghiệm cho từng lớp
- **Khả năng thuộc lớp `Play = Yes`:**
  $$P(X_{15} \mid \text{Yes}) \cdot P(\text{Yes}) = \left(\frac{2}{9} \times \frac{3}{9} \times \frac{3}{9} \times \frac{3}{9}\right) \times \frac{9}{14} = \frac{54}{6561} \times \frac{9}{14} = \frac{3}{567} \approx \mathbf{0.005291}$$
- **Khả năng thuộc lớp `Play = No`:**
  $$P(X_{15} \mid \text{No}) \cdot P(\text{No}) = \left(\frac{3}{5} \times \frac{1}{5} \times \frac{4}{5} \times \frac{3}{5}\right) \times \frac{5}{14} = \frac{36}{625} \times \frac{5}{14} = \frac{18}{875} \approx \mathbf{0.020571}$$
- **Chuẩn hóa xác suất hậu nghiệm:**
  - $P(\text{Yes} \mid X_{15}) = \frac{0.005291}{0.005291 + 0.020571} \approx \mathbf{20.46\%}$
  - $P(\text{No} \mid X_{15}) = \frac{0.020571}{0.005291 + 0.020571} \approx \mathbf{79.54\%}$

$\Rightarrow$ **Kết luận:** Vì $0.020571 > 0.005291$, thuật toán Naïve Bayes dự đoán cho `ID 15` là **`Play = No`**.

---

## Ex6 (Trang 6–7) & Ex8 (Trang 7–8): Cây quyết định (Decision Tree — 9 mẫu có thuộc tính liên tục)

> [!NOTE]
> `Ex6` (trang 6–7) và `Ex8` (trang 7–8) sử dụng **cùng một bảng dữ liệu 9 mẫu**, trong đó `Ex8` mở rộng thêm câu hỏi tìm điểm chia tốt nhất trên cả thuộc tính liên tục $a_3$. Dưới đây là lời giải trọn vẹn cho cả 2 bài.

### 1. Phân tích tập dữ liệu gốc $D$ ($N = 9$ mẫu)
- **Lớp $+$:** 4 mẫu (`Instance 1, 2, 4, 8`) $\Rightarrow p_+ = \frac{4}{9}$
- **Lớp $-$:** 5 mẫu (`Instance 3, 5, 6, 7, 9`) $\Rightarrow p_- = \frac{5}{9}$

### 2. Câu (a) [Ex6 & Ex8]: Tính Entropy của tập dữ liệu huấn luyện
$$\text{Entropy}(D) = -\left( p_+ \log_2 p_+ + p_- \log_2 p_- \right) = -\left( \frac{4}{9}\log_2\frac{4}{9} + \frac{5}{9}\log_2\frac{5}{9} \right)$$
$$\text{Entropy}(D) = -\left( 0.4444 \times (-1.1699) + 0.5556 \times (-0.8480) \right) = 0.5200 + 0.4711 = \mathbf{0.9911\text{ bits}}$$

### 3. Câu (b) [Ex6]: Tính Information Gain của hai thuộc tính rời rạc $a_1$ và $a_2$

#### Xét thuộc tính $a_1$:
- **Nhánh $a_1 = T$ ($4$ mẫu: `1(+), 2(+), 3(-), 8(+)` $\to 3(+), 1(-)$):**
  $$\text{Entropy}(a_1 = T) = -\left(\frac{3}{4}\log_2\frac{3}{4} + \frac{1}{4}\log_2\frac{1}{4}\right) = -(0.75 \times (-0.4150) + 0.25 \times (-2)) = \mathbf{0.8113}$$
- **Nhánh $a_1 = F$ ($5$ mẫu: `4(+), 5(-), 6(-), 7(-), 9(-)` $\to 1(+), 4(-)$):**
  $$\text{Entropy}(a_1 = F) = -\left(\frac{1}{5}\log_2\frac{1}{5} + \frac{4}{5}\log_2\frac{4}{5}\right) = -(0.2 \times (-2.3219) + 0.8 \times (-0.3219)) = \mathbf{0.7219}$$
- **Entropy kỳ vọng sau khi chia theo $a_1$:**
  $$\text{Entropy}_{a_1}(D) = \frac{4}{9} \times 0.8113 + \frac{5}{9} \times 0.7219 = 0.3606 + 0.4011 = \mathbf{0.7616}$$
- **Độ lợi thông tin (Information Gain) của $a_1$:**
  $$\text{Gain}(a_1) = \text{Entropy}(D) - \text{Entropy}_{a_1}(D) = 0.9911 - 0.7616 = \mathbf{0.2294\text{ bits}}$$

#### Xét thuộc tính $a_2$:
- **Nhánh $a_2 = T$ ($5$ mẫu: `1(+), 2(+), 5(-), 6(-), 9(-)` $\to 2(+), 3(-)$):**
  $$\text{Entropy}(a_2 = T) = -\left(\frac{2}{5}\log_2\frac{2}{5} + \frac{3}{5}\log_2\frac{3}{5}\right) = \mathbf{0.9710}$$
- **Nhánh $a_2 = F$ ($4$ mẫu: `3(-), 4(+), 7(-), 8(+)` $\to 2(+), 2(-)$):**
  $$\text{Entropy}(a_2 = F) = -\left(\frac{2}{4}\log_2\frac{2}{4} + \frac{2}{4}\log_2\frac{2}{4}\right) = \mathbf{1.0000}$$
- **Entropy kỳ vọng sau khi chia theo $a_2$:**
  $$\text{Entropy}_{a_2}(D) = \frac{5}{9} \times 0.9710 + \frac{4}{9} \times 1.0000 = 0.5394 + 0.4444 = \mathbf{0.9839}$$
- **Độ lợi thông tin (Information Gain) của $a_2$:**
  $$\text{Gain}(a_2) = 0.9911 - 0.9839 = \mathbf{0.0072\text{ bits}}$$

### 4. Câu (b) mở rộng của [Ex8]: Tính Information Gain cho thuộc tính liên tục $a_3$ và chọn thuộc tính tốt nhất trong $(a_1, a_2, a_3)$
Sắp xếp các giá trị khác nhau của $a_3$ theo thứ tự tăng dần kèm nhãn lớp tương ứng:
- $1.0\ (+)$, $3.0\ (-)$, $4.0\ (+)$, $5.0\ (-,-)$, $6.0\ (+)$, $7.0\ (-,+)$, $8.0\ (-)$.
Các ngưỡng chia nhị phân ứng viên (trung điểm $t = \frac{v_i + v_{i+1}}{2}$) gồm: $t \in \{2.0, 3.5, 4.5, 5.5, 6.5, 7.5\}$.

| Ngưỡng chia $a_3 \le t$ | Nhánh Trái ($a_3 \le t$): $(+, -)$ | $\text{Entropy}(\text{Trái})$ | Nhánh Phải ($a_3 > t$): $(+, -)$ | $\text{Entropy}(\text{Phải})$ | $\text{Entropy}_{a_3 \le t}(D)$ | $\text{Gain}(a_3 \le t)$ |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$a_3 \le 2.0$** | $1$ mẫu: $(1+, 0-)$ | $0.0000$ | $8$ mẫu: $(3+, 5-)$ | $0.9544$ | $\frac{1}{9}(0) + \frac{8}{9}(0.9544) = 0.8484$ | **$0.1427$** |
| **$a_3 \le 3.5$** | $2$ mẫu: $(1+, 1-)$ | $1.0000$ | $7$ mẫu: $(3+, 4-)$ | $0.9852$ | $\frac{2}{9}(1) + \frac{7}{9}(0.9852) = 0.9885$ | $0.0026$ |
| **$a_3 \le 4.5$** | $3$ mẫu: $(2+, 1-)$ | $0.9183$ | $6$ mẫu: $(2+, 4-)$ | $0.9183$ | $\frac{3}{9}(0.9183) + \frac{6}{9}(0.9183) = 0.9183$ | $0.0728$ |
| **$a_3 \le 5.5$** | $5$ mẫu: $(2+, 3-)$ | $0.9710$ | $4$ mẫu: $(2+, 2-)$ | $1.0000$ | $\frac{5}{9}(0.9710) + \frac{4}{9}(1) = 0.9839$ | $0.0072$ |
| **$a_3 \le 6.5$** | $6$ mẫu: $(3+, 3-)$ | $1.0000$ | $3$ mẫu: $(1+, 2-)$ | $0.9183$ | $\frac{6}{9}(1) + \frac{3}{9}(0.9183) = 0.9728$ | $0.0183$ |
| **$a_3 \le 7.5$** | $8$ mẫu: $(4+, 4-)$ | $1.0000$ | $1$ mẫu: $(0+, 1-)$ | $0.0000$ | $\frac{8}{9}(1) + \frac{1}{9}(0) = 0.8889$ | $0.1022$ |

- Ngưỡng chia tốt nhất của $a_3$ là tại $a_3 \le 2.0$ với $\text{Gain}(a_3) = \mathbf{0.1427\text{ bits}}$.
- **So sánh cả 3 thuộc tính:**
  $$\text{Gain}(a_1) = \mathbf{0.2294} > \text{Gain}(a_3 \le 2.0) = 0.1427 > \text{Gain}(a_2) = 0.0072$$
  $\Rightarrow$ **Kết luận Ex8(b):** Thuộc tính phân nhánh tốt nhất theo Information Gain là **$a_1$**.

### 5. Câu (f) [Ex6] & Câu (c) [Ex8]: So sánh $a_1$ và $a_2$ theo chỉ số Gini Index
Công thức chỉ số Gini của một tập $S$: $\text{Gini}(S) = 1 - \sum_{c} p_c^2$.
- **Gini của tập gốc $D$:** $\text{Gini}(D) = 1 - \left[\left(\frac{4}{9}\right)^2 + \left(\frac{5}{9}\right)^2\right] = 1 - \frac{16 + 25}{81} = \frac{40}{81} \approx \mathbf{0.4938}$.
- **Xét thuộc tính $a_1$:**
  - $\text{Gini}(a_1 = T) = 1 - \left[\left(\frac{3}{4}\right)^2 + \left(\frac{1}{4}\right)^2\right] = 1 - \frac{10}{16} = \mathbf{0.3750}$
  - $\text{Gini}(a_1 = F) = 1 - \left[\left(\frac{1}{5}\right)^2 + \left(\frac{4}{5}\right)^2\right] = 1 - \frac{17}{25} = \mathbf{0.3200}$
  - $\text{Gini}_{a_1}(D) = \frac{4}{9} \times 0.3750 + \frac{5}{9} \times 0.3200 = \frac{1.5 + 1.6}{9} = \frac{3.1}{9} \approx \mathbf{0.3444}$
- **Xét thuộc tính $a_2$:**
  - $\text{Gini}(a_2 = T) = 1 - \left[\left(\frac{2}{5}\right)^2 + \left(\frac{3}{5}\right)^2\right] = 1 - \frac{13}{25} = \mathbf{0.4800}$
  - $\text{Gini}(a_2 = F) = 1 - \left[\left(\frac{2}{4}\right)^2 + \left(\frac{2}{4}\right)^2\right] = 1 - 0.5 = \mathbf{0.5000}$
  - $\text{Gini}_{a_2}(D) = \frac{5}{9} \times 0.4800 + \frac{4}{9} \times 0.5000 = \frac{2.4 + 2.0}{9} = \frac{4.4}{9} \approx \mathbf{0.4889}$

$\Rightarrow$ **Kết luận:** Vì $\text{Gini}_{a_1}(D) = \mathbf{0.3444} < \text{Gini}_{a_2}(D) = \mathbf{0.4889}$ (độ tạp chất sau khi chia theo $a_1$ thấp hơn nhiều), nên **$a_1$ là thuộc tính phân nhánh tốt nhất theo chỉ số Gini**.

---

## Ex7 (Trang 7): Cây quyết định — Tính Gini Index cho bảng 20 khách hàng

### 1. Câu (a): Tính Gini Index cho toàn bộ tập dữ liệu huấn luyện ($N = 20$)
Tập dữ liệu có $10$ mẫu thuộc lớp `C0` (`Customer 1` → `10`) và $10$ mẫu thuộc lớp `C1` (`Customer 11` → `20`):
$$\text{Gini}(D) = 1 - \left[ \left(\frac{10}{20}\right)^2 + \left(\frac{10}{20}\right)^2 \right] = 1 - (0.25 + 0.25) = \mathbf{0.5000}$$

### 2. Câu (b): Tính Gini Index cho thuộc tính `Customer ID`
Mỗi `Customer ID` từ $1 \to 20$ là duy nhất ($20$ nhánh con, mỗi nhánh chứa đúng $1$ mẫu thuần khiết thuộc `C0` hoặc `C1`):
$$\text{Gini}(\text{Customer ID} = i) = 1 - (1^2 + 0^2) = 0 \quad (\forall i = 1 \dots 20)$$
$$\Rightarrow \text{Gini}_{\text{Customer ID}}(D) = \sum_{i=1}^{20} \frac{1}{20} \times 0 = \mathbf{0.0000}$$

### 3. Câu (c): Tính Gini Index cho thuộc tính `Gender`
- **Nhánh `Gender = M` ($10$ mẫu):** Gồm $6$ mẫu `C0` (`ID 1..6`) và $4$ mẫu `C1` (`ID 11..14`):
  $$\text{Gini}(M) = 1 - \left[\left(\frac{6}{10}\right)^2 + \left(\frac{4}{10}\right)^2\right] = 1 - (0.36 + 0.16) = \mathbf{0.4800}$$
- **Nhánh `Gender = F` ($10$ mẫu):** Gồm $4$ mẫu `C0` (`ID 7..10`) và $6$ mẫu `C1` (`ID 15..20`):
  $$\text{Gini}(F) = 1 - \left[\left(\frac{4}{10}\right)^2 + \left(\frac{6}{10}\right)^2\right] = 1 - (0.16 + 0.36) = \mathbf{0.4800}$$
- **Gini tổng hợp của `Gender`:**
  $$\text{Gini}_{\text{Gender}}(D) = \frac{10}{20} \times 0.4800 + \frac{10}{20} \times 0.4800 = \mathbf{0.4800}$$

### 4. Câu (d): Tính Gini Index cho thuộc tính `Car Type` (Multiway Split)
- **Nhánh `Family` ($4$ mẫu: `ID 1` thuộc `C0`; `ID 11, 12, 13` thuộc `C1` $\to 1\text{ C0}, 3\text{ C1}$):**
  $$\text{Gini}(\text{Family}) = 1 - \left[\left(\frac{1}{4}\right)^2 + \left(\frac{3}{4}\right)^2\right] = 1 - \frac{10}{16} = \mathbf{0.3750}$$
- **Nhánh `Sports` ($8$ mẫu: `ID 2..9` đều thuộc `C0` $\to 8\text{ C0}, 0\text{ C1}$):**
  $$\text{Gini}(\text{Sports}) = 1 - \left[\left(\frac{8}{8}\right)^2 + \left(\frac{0}{8}\right)^2\right] = \mathbf{0.0000}$$
- **Nhánh `Luxury` ($8$ mẫu: `ID 10` thuộc `C0`; `ID 14..20` thuộc `C1` $\to 1\text{ C0}, 7\text{ C1}$):**
  $$\text{Gini}(\text{Luxury}) = 1 - \left[\left(\frac{1}{8}\right)^2 + \left(\frac{7}{8}\right)^2\right] = 1 - \frac{50}{64} = \mathbf{0.21875}$$
- **Gini tổng hợp của `Car Type`:**
  $$\text{Gini}_{\text{Car Type}}(D) = \frac{4}{20} \times 0.3750 + \frac{8}{20} \times 0.0000 + \frac{8}{20} \times 0.21875 = 0.0750 + 0 + 0.0875 = \mathbf{0.1625}$$

### 5. Câu (e): Tính Gini Index cho thuộc tính `Shirt Size` (Multiway Split)
- **Nhánh `Small` ($5$ mẫu: `ID 1, 7, 8` thuộc `C0`; `ID 15, 16` thuộc `C1` $\to 3\text{ C0}, 2\text{ C1}$):**
  $$\text{Gini}(\text{Small}) = 1 - \left[\left(\frac{3}{5}\right)^2 + \left(\frac{2}{5}\right)^2\right] = 1 - \frac{13}{25} = \mathbf{0.4800}$$
- **Nhánh `Medium` ($7$ mẫu: `ID 2, 3, 9` thuộc `C0`; `ID 13, 17, 18, 19` thuộc `C1` $\to 3\text{ C0}, 4\text{ C1}$):**
  $$\text{Gini}(\text{Medium}) = 1 - \left[\left(\frac{3}{7}\right)^2 + \left(\frac{4}{7}\right)^2\right] = 1 - \frac{25}{49} = \frac{24}{49} \approx \mathbf{0.4898}$$
- **Nhánh `Large` ($4$ mẫu: `ID 4, 10` thuộc `C0`; `ID 11, 20` thuộc `C1` $\to 2\text{ C0}, 2\text{ C1}$):**
  $$\text{Gini}(\text{Large}) = 1 - \left[\left(\frac{2}{4}\right)^2 + \left(\frac{2}{4}\right)^2\right] = \mathbf{0.5000}$$
- **Nhánh `Extra Large` ($4$ mẫu: `ID 5, 6` thuộc `C0`; `ID 12, 14` thuộc `C1` $\to 2\text{ C0}, 2\text{ C1}$):**
  $$\text{Gini}(\text{Extra Large}) = 1 - \left[\left(\frac{2}{4}\right)^2 + \left(\frac{2}{4}\right)^2\right] = \mathbf{0.5000}$$
- **Gini tổng hợp của `Shirt Size`:**
  $$\text{Gini}_{\text{Shirt Size}}(D) = \frac{5}{20}(0.4800) + \frac{7}{20}\left(\frac{24}{49}\right) + \frac{4}{20}(0.5000) + \frac{4}{20}(0.5000) = 0.1200 + 0.1714 + 0.1000 + 0.1000 = \mathbf{0.4914}$$

### 6. Câu (f): Kết luận thuộc tính nào tốt nhất giữa `Gender`, `Car Type` và `Shirt Size`
- So sánh chỉ số Gini:
  $$\text{Gini}_{\text{Car Type}}(D) = \mathbf{0.1625} \ll \text{Gini}_{\text{Gender}}(D) = 0.4800 < \text{Gini}_{\text{Shirt Size}}(D) = 0.4914$$
- **Kết luận:** **`Car Type` là thuộc tính tốt nhất** để phân nhánh vì mang lại độ tạp chất Gini nhỏ nhất ($0.1625$), tức độ giảm tạp chất $\Delta \text{Gini} = 0.5000 - 0.1625 = 0.3375$ lớn nhất.
- *(Ghi chú thêm về `Customer ID`):* Mặc dù `Customer ID` có $\text{Gini} = 0.0000$, ta **không bao giờ chọn `Customer ID`** làm thuộc tính phân nhánh vì đây là khóa định danh duy nhất — mỗi nút lá chỉ chứa 1 mẫu dẫn đến hiện tượng quá khớp (**Overfitting**) và không có khả năng tổng quát hóa cho khách hàng mới.

---

## Ex7 [Đánh trùng số trên Trang 8]: Phân cụm K-Means với $k = 3$

### 1. Đề bài
Phân cụm 8 điểm dữ liệu 2 chiều sau thành $k = 3$ cụm bằng khoảng cách Euclid:
$$A_1=(2,10),\ A_2=(2,5),\ A_3=(8,4),\ A_4=(5,8),\ A_5=(7,5),\ A_6=(6,4),\ A_7=(1,2),\ A_8=(4,9)$$
Chọn 3 tâm cụm khởi tạo chuẩn theo giáo trình:
- Tâm cụm 1: $C_1^{(0)} = A_1 = (2, 10)$
- Tâm cụm 2: $C_2^{(0)} = A_4 = (5, 8)$
- Tâm cụm 3: $C_3^{(0)} = A_7 = (1, 2)$

### 2. Tính tay từng vòng lặp (Iterations)

#### Vòng lặp 1 (Iteration 1) — Tâm cụm: $C_1=(2,10),\ C_2=(5,8),\ C_3=(1,2)$

| Điểm | Tọa độ $(x,y)$ | $d(A_i, C_1) = \sqrt{(x-2)^2+(y-10)^2}$ | $d(A_i, C_2) = \sqrt{(x-5)^2+(y-8)^2}$ | $d(A_i, C_3) = \sqrt{(x-1)^2+(y-2)^2}$ | Khoảng cách min | Cụm được gán |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$A_1$** | $(2, 10)$ | $\mathbf{0.0000}$ | $\sqrt{13} \approx 3.6056$ | $\sqrt{65} \approx 8.0623$ | $0.0000$ | **Cụm 1** |
| **$A_2$** | $(2, 5)$ | $5.0000$ | $\sqrt{18} \approx 4.2426$ | $\mathbf{\sqrt{10} \approx 3.1623}$ | $3.1623$ | **Cụm 3** |
| **$A_3$** | $(8, 4)$ | $\sqrt{72} \approx 8.4853$ | $\mathbf{5.0000}$ | $\sqrt{53} \approx 7.2801$ | $5.0000$ | **Cụm 2** |
| **$A_4$** | $(5, 8)$ | $\sqrt{13} \approx 3.6056$ | $\mathbf{0.0000}$ | $\sqrt{52} \approx 7.2111$ | $0.0000$ | **Cụm 2** |
| **$A_5$** | $(7, 5)$ | $\sqrt{50} \approx 7.0711$ | $\mathbf{\sqrt{13} \approx 3.6056}$ | $\sqrt{45} \approx 6.7082$ | $3.6056$ | **Cụm 2** |
| **$A_6$** | $(6, 4)$ | $\sqrt{52} \approx 7.2111$ | $\mathbf{\sqrt{17} \approx 4.1231}$ | $\sqrt{29} \approx 5.3852$ | $4.1231$ | **Cụm 2** |
| **$A_7$** | $(1, 2)$ | $\sqrt{65} \approx 8.0623$ | $\sqrt{52} \approx 7.2111$ | $\mathbf{0.0000}$ | $0.0000$ | **Cụm 3** |
| **$A_8$** | $(4, 9)$ | $\sqrt{5} \approx 2.2361$ | $\mathbf{\sqrt{2} \approx 1.4142}$ | $\sqrt{58} \approx 7.6158$ | $1.4142$ | **Cụm 2** |

- **Các cụm sau Vòng lặp 1:**
  - Cụm 1: $\{A_1\}$ $\Rightarrow$ Tâm mới $C_1^{(1)} = (2.0, 10.0)$
  - Cụm 2: $\{A_3, A_4, A_5, A_6, A_8\}$ $\Rightarrow$ Tâm mới $C_2^{(1)} = \left(\frac{8+5+7+6+4}{5}, \frac{4+8+5+4+9}{5}\right) = (6.0, 6.0)$
  - Cụm 3: $\{A_2, A_7\}$ $\Rightarrow$ Tâm mới $C_3^{(1)} = \left(\frac{2+1}{2}, \frac{5+2}{2}\right) = (1.5, 3.5)$

#### Vòng lặp 2 (Iteration 2) — Tâm cụm: $C_1=(2.0, 10.0),\ C_2=(6.0, 6.0),\ C_3=(1.5, 3.5)$

| Điểm | Tọa độ | $d(A_i, C_1)$ | $d(A_i, C_2)$ | $d(A_i, C_3)$ | Cụm được gán | Thay đổi? |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$A_1$** | $(2, 10)$ | $\mathbf{0.0000}$ | $5.6569$ | $6.5192$ | **Cụm 1** | Không |
| **$A_2$** | $(2, 5)$ | $5.0000$ | $4.1231$ | $\mathbf{1.5811}$ | **Cụm 3** | Không |
| **$A_3$** | $(8, 4)$ | $8.4853$ | $\mathbf{2.8284}$ | $6.5192$ | **Cụm 2** | Không |
| **$A_4$** | $(5, 8)$ | $3.6056$ | $\mathbf{2.2361}$ | $5.7009$ | **Cụm 2** | Không |
| **$A_5$** | $(7, 5)$ | $7.0711$ | $\mathbf{1.4142}$ | $5.7009$ | **Cụm 2** | Không |
| **$A_6$** | $(6, 4)$ | $7.2111$ | $\mathbf{2.0000}$ | $4.5277$ | **Cụm 2** | Không |
| **$A_7$** | $(1, 2)$ | $8.0623$ | $6.4031$ | $\mathbf{1.5811}$ | **Cụm 3** | Không |
| **$A_8$** | $(4, 9)$ | $\mathbf{2.2361}$ | $3.6056$ | $6.0415$ | **Cụm 1** | **Có ($C_2 \to C_1$)** |

- **Các cụm sau Vòng lặp 2:**
  - Cụm 1: $\{A_1, A_8\}$ $\Rightarrow$ Tâm mới $C_1^{(2)} = \left(\frac{2+4}{2}, \frac{10+9}{2}\right) = (3.0, 9.5)$
  - Cụm 2: $\{A_3, A_4, A_5, A_6\}$ $\Rightarrow$ Tâm mới $C_2^{(2)} = \left(\frac{8+5+7+6}{4}, \frac{4+8+5+4}{4}\right) = (6.5, 5.25)$
  - Cụm 3: $\{A_2, A_7\}$ $\Rightarrow$ Tâm mới $C_3^{(2)} = (1.5, 3.5)$

#### Vòng lặp 3 (Iteration 3) — Tâm cụm: $C_1=(3.0, 9.5),\ C_2=(6.5, 5.25),\ C_3=(1.5, 3.5)$

| Điểm | Tọa độ | $d(A_i, C_1)$ | $d(A_i, C_2)$ | $d(A_i, C_3)$ | Cụm được gán | Thay đổi? |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$A_1$** | $(2, 10)$ | $\mathbf{1.1180}$ | $6.5431$ | $6.5192$ | **Cụm 1** | Không |
| **$A_2$** | $(2, 5)$ | $4.6098$ | $4.5069$ | $\mathbf{1.5811}$ | **Cụm 3** | Không |
| **$A_3$** | $(8, 4)$ | $7.4330$ | $\mathbf{1.9526}$ | $6.5192$ | **Cụm 2** | Không |
| **$A_4$** | $(5, 8)$ | $\mathbf{2.5000}$ | $3.1325$ | $5.7009$ | **Cụm 1** | **Có ($C_2 \to C_1$)** |
| **$A_5$** | $(7, 5)$ | $6.0208$ | $\mathbf{0.5590}$ | $5.7009$ | **Cụm 2** | Không |
| **$A_6$** | $(6, 4)$ | $6.2650$ | $\mathbf{1.3463}$ | $4.5277$ | **Cụm 2** | Không |
| **$A_7$** | $(1, 2)$ | $7.7621$ | $6.3885$ | $\mathbf{1.5811}$ | **Cụm 3** | Không |
| **$A_8$** | $(4, 9)$ | $\mathbf{1.1180}$ | $4.5069$ | $6.0415$ | **Cụm 1** | Không |

- **Các cụm sau Vòng lặp 3:**
  - **Cụm 1:** $\{A_1, A_4, A_8\}$ $\Rightarrow$ Tâm mới $C_1^{(3)} = \left(\frac{2+5+4}{3}, \frac{10+8+9}{3}\right) = \mathbf{(3.67,\ 9.00)}$
  - **Cụm 2:** $\{A_3, A_5, A_6\}$ $\Rightarrow$ Tâm mới $C_2^{(3)} = \left(\frac{8+7+6}{3}, \frac{4+5+4}{3}\right) = \mathbf{(7.00,\ 4.33)}$
  - **Cụm 3:** $\{A_2, A_7\}$ $\Rightarrow$ Tâm mới $C_3^{(3)} = \mathbf{(1.50,\ 3.50)}$

#### Vòng lặp 4 (Iteration 4) — Kiểm tra hội tụ
Tính khoảng cách tới $C_1^{(3)}=(3.67, 9.0),\ C_2^{(3)}=(7.0, 4.33),\ C_3^{(3)}=(1.5, 3.5)$, không có điểm nào đổi cụm. **Thuật toán K-Means hội tụ hoàn toàn!**

---

## Ex8 & Ex9 [Trang 8–9]: Khai phá Luật kết hợp (Association Rules — Support & Confidence)

> [!TIP]
> Trong đề cương của cô, bảng 10 giao dịch xuất hiện ở cả `Ex8` (trang 8, bị khuất dòng câu a) và `Ex9` (trang 9). Trong giáo trình gốc *Introduction to Data Mining (Tan, Steinbach, Kumar)*, bài tập này gồm 2 trường hợp:
> 1. **Trường hợp 1 (Chính là yêu cầu của Ex9 trang 9 và Ex8 câu b):** Coi mỗi **`Transaction ID`** là một giỏ hàng độc lập ($N = 10$ giao dịch).
> 2. **Trường hợp 2 (Phần mở rộng trong giáo trình gốc):** Coi mỗi **`Customer ID`** là một giỏ hàng hợp nhất tất cả các mặt hàng khách đó đã mua ($N = 5$ khách hàng).
> Dưới đây ta giải chi tiết **cả hai trường hợp** để đảm bảo tuyệt đối 100% điểm số.

### 1. Trường hợp 1: Tính theo từng `Transaction ID` ($N = 10$ giỏ hàng)

| Transaction ID | Customer ID | Items Bought | Chứa $\{e\}$? | Chứa $\{b, d\}$? | Chứa $\{b, d, e\}$? |
| :---: | :---: | :--- | :---: | :---: | :---: |
| `0001` | 1 | $\{a, d, e\}$ | Có | Không | Không |
| `0024` | 1 | $\{a, b, c, e\}$ | Có | Không | Không |
| `0012` | 2 | $\{a, b, d, e\}$ | Có | **Có** | **Có** |
| `0031` | 2 | $\{a, c, d, e\}$ | Có | Không | Không |
| `0015` | 3 | $\{b, c, e\}$ | Có | Không | Không |
| `0022` | 3 | $\{b, d, e\}$ | Có | **Có** | **Có** |
| `0029` | 4 | $\{c, d\}$ | Không | Không | Không |
| `0040` | 4 | $\{a, b, c\}$ | Không | Không | Không |
| `0033` | 5 | $\{a, d, e\}$ | Có | Không | Không |
| `0038` | 5 | $\{a, b, e\}$ | Có | Không | Không |
| **Tổng số giao dịch thỏa mãn ($\sigma$)** | | **Tổng $N = 10$** | **$8$** | **$2$** | **$2$** |

- **Câu (a) — Độ hỗ trợ (Support):**
  - $s(\{e\}) = \frac{8}{10} = \mathbf{0.80}$ ($80\%$)
  - $s(\{b, d\}) = \frac{2}{10} = \mathbf{0.20}$ ($20\%$ — gồm giao dịch `0012` và `0022`)
  - $s(\{b, d, e\}) = \frac{2}{10} = \mathbf{0.20}$ ($20\%$ — gồm giao dịch `0012` và `0022`)
- **Câu (b) — Độ tin cậy (Confidence):**
  - $\text{conf}(\{b, d\} \to \{e\}) = \frac{s(\{b, d, e\})}{s(\{b, d\})} = \frac{0.20}{0.20} = \mathbf{1.00}$ ($100\%$)
  - $\text{conf}(\{e\} \to \{b, d\}) = \frac{s(\{b, d, e\})}{s(\{e\})} = \frac{0.20}{0.80} = \mathbf{0.25}$ ($25\%$)
- **Trả lời câu hỏi *"Is confidence a symmetric measure?"*:**
  - **Không (No)!** Độ tin cậy (Confidence) **không phải là độ đo đối xứng** vì $\text{conf}(X \to Y) = \frac{s(X \cup Y)}{s(X)} \ne \frac{s(X \cup Y)}{s(Y)} = \text{conf}(Y \to X)$ khi $s(X) \ne s(Y)$ (cụ thể ở đây $1.00 \ne 0.25$).

### 2. Trường hợp 2 (Bổ sung): Tính khi gộp theo từng `Customer ID` ($N = 5$ khách hàng)
- **Khách hàng 1 (`0001` $\cup$ `0024`):** $\{a, b, c, d, e\}$ (chứa $\{e\}, \{b,d\}, \{b,d,e\}$)
- **Khách hàng 2 (`0012` $\cup$ `0031`):** $\{a, b, c, d, e\}$ (chứa $\{e\}, \{b,d\}, \{b,d,e\}$)
- **Khách hàng 3 (`0015` $\cup$ `0022`):** $\{b, c, d, e\}$ (chứa $\{e\}, \{b,d\}, \{b,d,e\}$)
- **Khách hàng 4 (`0029` $\cup$ `0040`):** $\{a, b, c, d\}$ (chỉ chứa $\{b,d\}$, không chứa $e$)
- **Khách hàng 5 (`0033` $\cup$ `0038`):** $\{a, b, d, e\}$ (chứa $\{e\}, \{b,d\}, \{b,d,e\}$)
- **Support & Confidence theo `Customer ID` ($N = 5$):**
  - $s(\{e\}) = \frac{4}{5} = \mathbf{0.80}$
  - $s(\{b, d\}) = \frac{5}{5} = \mathbf{1.00}$
  - $s(\{b, d, e\}) = \frac{4}{5} = \mathbf{0.80}$
  - $\text{conf}(\{b, d\} \to \{e\}) = \frac{0.80}{1.00} = \mathbf{0.80}$ ($80\%$)
  - $\text{conf}(\{e\} \to \{b, d\}) = \frac{0.80}{0.80} = \mathbf{1.00}$ ($100\%$)

---

## Ex10 (Trang 9): Thuật toán Apriori — Sinh ứng viên & Cắt tỉa (Candidate Generation & Pruning)

### 1. Đề bài
Cho tập các 3-itemsets phổ biến ($F_3$) trên miền $5$ phần tử $I = \{1, 2, 3, 4, 5\}$:
$$F_3 = \big\{ \{1, 2, 3\},\ \{1, 2, 4\},\ \{1, 2, 5\},\ \{1, 3, 4\},\ \{1, 3, 5\},\ \{2, 3, 4\},\ \{2, 3, 5\},\ \{3, 4, 5\} \big\}$$
Theo tiên đề Apriori (tính đóng dưới), mọi tập con 1 phần tử của $F_3$ đều phổ biến, nên $F_1 = \{ \{1\}, \{2\}, \{3\}, \{4\}, \{5\} \}$.

### 2. Câu (a): Sinh ứng viên 4-itemsets bằng chiến lược gộp $F_{k-1} \times F_1$
Để tránh sinh trùng lặp, mỗi tập phổ biến $X = \{i_1, i_2, i_3\} \in F_3$ (đã sắp thứ tự từ điển $i_1 < i_2 < i_3$) được ghép với các phần tử $\{j\} \in F_1$ sao cho $j > i_3$:
1. Từ $\{1, 2, 3\}$ ghép với $\{4\}$ và $\{5\}$ $\longrightarrow$ **$\{1, 2, 3, 4\}$**, **$\{1, 2, 3, 5\}$**
2. Từ $\{1, 2, 4\}$ ghép với $\{5\}$ $\longrightarrow$ **$\{1, 2, 4, 5\}$**
3. Từ $\{1, 2, 5\}$: không có phần tử nào $> 5$
4. Từ $\{1, 3, 4\}$ ghép với $\{5\}$ $\longrightarrow$ **$\{1, 3, 4, 5\}$**
5. Từ $\{1, 3, 5\}$: không có phần tử nào $> 5$
6. Từ $\{2, 3, 4\}$ ghép với $\{5\}$ $\longrightarrow$ **$\{2, 3, 4, 5\}$**
7. Từ $\{2, 3, 5\}$ và $\{3, 4, 5\}$: không có phần tử nào $> 5$

$\Rightarrow$ **Danh sách 5 ứng viên 4-itemsets theo $F_{k-1} \times F_1$:**
$$C_4^{(a)} = \big\{ \{1, 2, 3, 4\},\ \{1, 2, 3, 5\},\ \{1, 2, 4, 5\},\ \{1, 3, 4, 5\},\ \{2, 3, 4, 5\} \big\}$$

### 3. Câu (b): Sinh ứng viên 4-itemsets bằng thủ tục $F_{k-1} \times F_{k-1}$ trong Apriori
Thủ tục $F_{k-1} \times F_{k-1}$ của Apriori kết nối hai tập $A, B \in F_3$ khi và chỉ khi chúng **có cùng $k-2 = 2$ phần tử đầu tiên**:
- **Nhóm tiền tố $(1, 2)$** gồm $\{1, 2, 3\}, \{1, 2, 4\}, \{1, 2, 5\}$:
  - $\{1, 2, 3\} \bowtie \{1, 2, 4\} \longrightarrow \mathbf{\{1, 2, 3, 4\}}$
  - $\{1, 2, 3\} \bowtie \{1, 2, 5\} \longrightarrow \mathbf{\{1, 2, 3, 5\}}$
  - $\{1, 2, 4\} \bowtie \{1, 2, 5\} \longrightarrow \mathbf{\{1, 2, 4, 5\}}$
- **Nhóm tiền tố $(1, 3)$** gồm $\{1, 3, 4\}, \{1, 3, 5\}$:
  - $\{1, 3, 4\} \bowtie \{1, 3, 5\} \longrightarrow \mathbf{\{1, 3, 4, 5\}}$
- **Nhóm tiền tố $(2, 3)$** gồm $\{2, 3, 4\}, \{2, 3, 5\}$:
  - $\{2, 3, 4\} \bowtie \{2, 3, 5\} \longrightarrow \mathbf{\{2, 3, 4, 5\}}$
- **Nhóm tiền tố $(3, 4)$** chỉ có duy nhất $\{3, 4, 5\}$ nên không thể ghép cặp.

$\Rightarrow$ **Danh sách 5 ứng viên 4-itemsets theo $F_{k-1} \times F_{k-1}$:**
$$C_4^{(b)} = \big\{ \{1, 2, 3, 4\},\ \{1, 2, 3, 5\},\ \{1, 2, 4, 5\},\ \{1, 3, 4, 5\},\ \{2, 3, 4, 5\} \big\}$$

### 4. Câu (c): Các ứng viên sống sót qua bước cắt tỉa (Candidate Pruning) của Apriori
Một ứng viên 4-itemset chỉ được giữ lại nếu **tất cả $C_4^3 = 4$ tập con 3 phần tử** của nó đều nằm trong $F_3$:

| Ứng viên 4-itemset | 4 tập con kích thước 3 | Kiểm tra sự tồn tại trong $F_3$ | Kết quả Pruning |
| :---: | :--- | :--- | :---: |
| **$\{1, 2, 3, 4\}$** | $\{1,2,3\}, \{1,2,4\}, \{1,3,4\}, \{2,3,4\}$ | Cả 4 tập con đều $\in F_3$ | **SỐNG SÓT (Giữ lại)** |
| **$\{1, 2, 3, 5\}$** | $\{1,2,3\}, \{1,2,5\}, \{1,3,5\}, \{2,3,5\}$ | Cả 4 tập con đều $\in F_3$ | **SỐNG SÓT (Giữ lại)** |
| **$\{1, 2, 4, 5\}$** | $\{1,2,4\}, \{1,2,5\}, \mathbf{\{1,4,5\}}, \mathbf{\{2,4,5\}}$ | $\{1,4,5\} \notin F_3$ và $\{2,4,5\} \notin F_3$ | **BỊ TỈA BỎ (Pruned)** |
| **$\{1, 3, 4, 5\}$** | $\{1,3,4\}, \{1,3,5\}, \mathbf{\{1,4,5\}}, \{3,4,5\}$ | $\{1,4,5\} \notin F_3$ | **BỊ TỈA BỎ (Pruned)** |
| **$\{2, 3, 4, 5\}$** | $\{2,3,4\}, \{2,3,5\}, \mathbf{\{2,4,5\}}, \{3,4,5\}$ | $\{2,4,5\} \notin F_3$ | **BỊ TỈA BỎ (Pruned)** |

$\Rightarrow$ **Kết luận câu (c):** Chỉ có **2 ứng viên 4-itemsets sống sót** sau bước cắt tỉa của Apriori là:
$$\mathbf{\{1, 2, 3, 4\} \quad \text{và} \quad \{1, 2, 3, 5\}}$$
