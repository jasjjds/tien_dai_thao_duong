# Phân tích Hồi quy Logistic Thứ bậc về Các Yếu tố Nguy cơ Giai đoạn Tiền Đái tháo đường

> **Môn học:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh *(Biomedical Statistics and Data Science Foundations)*  
> **Đơn vị:** Trường Điện – Điện tử, Đại học Bách khoa Hà Nội (HUST)  
> **Nhóm thực hiện:** Đinh Quang Trung (`Trung.dq2414590@sis.hust.edu.vn`) & Nguyễn Gia Bảo (`Bao.ng2414473@sis.hust.edu.vn`)  
> **Phiên bản phát hành:** `v1.0.0` (xem tại [`releases/v1.0/`](releases/v1.0/))

---

## 1. Mục tiêu Dự án (Objectives)

Đái tháo đường tuýp 2 (T2DM) là bệnh lý rối loạn chuyển hóa mạn tính không thể chữa khỏi hoàn toàn khi đã khởi phát, hiện ảnh hưởng tới hơn 589 triệu người trưởng thành trên toàn cầu. Ngược lại, **tiền đái tháo đường (Prediabetes)** là giai đoạn trung gian có thể phục hồi và đảo ngược nếu được phát hiện sớm và can thiệp kịp thời.

Dự án này giải quyết bài toán y sinh cốt lõi thông qua 4 mục tiêu chính:
1. **Định danh & phân loại thứ bậc chuẩn lâm sàng:** Xây dựng quần thể nghiên cứu sạch từ dữ liệu khảo sát y tế quốc gia Hoa Kỳ (**NHANES 2009–2018**) và phân loại 3 giai đoạn tiến triển đường huyết (`0`: Bình thường, `1`: Tiền đái tháo đường, `2`: Đái tháo đường) theo tiêu chuẩn của Hiệp hội Đái tháo đường Hoa Kỳ (**ADA**).
2. **Suy luận dịch tễ học minh bạch:** Sử dụng mô hình **Hồi quy Logistic Thứ bậc Thuần túy (Pure Ordinal Logistic Regression – OLR)** để lượng hóa tác động độc lập của 30 đặc trưng lâm sàng (nhân khẩu học, nhân trắc, huyết áp, lipid máu, tiền sử bệnh lý, lối sống và biến tương tác bậc cao) thông qua hệ số $\beta$, sai số chuẩn (`SE`), kiểm định Wald ($z, p$), **Tỷ số chênh tích lũy (`OR`)** và **Khoảng tin cậy 95% (`95% CI`)**.
3. **Tối ưu hóa sàng lọc điều trị sớm:** Áp dụng kỹ thuật **Hiệu chuẩn Ngưỡng Chi phí Lâm sàng (*Cost-Sensitive Calibration*)** nhằm đẩy Độ nhạy phát hiện tiền đái tháo đường vượt mốc **85%** và khống chế tỷ lệ sai số cực đoan dưới **1%** mà không sử dụng trực tiếp chỉ số đường huyết đầu vào (tránh *Data Leakage*).
4. **Đảm bảo tính tái lập khoa học mở:** Đóng gói toàn bộ quy trình theo hướng lập trình hướng đối tượng (OOP), cố định hạt giống ngẫu nhiên (`random_state = 42`) và tuân thủ đầy đủ 8 biểu mẫu kiểm toán – thiết kế nghiên cứu trong thư mục [`docs/`](docs/).

---

## 2. Mô tả Dữ liệu (Dataset Description)

* **Nguồn gốc (Provenance):** Tổng hợp từ 5 chu kỳ khảo sát hai năm liên tiếp (2009–2010 đến 2017–2018) của chương trình **NHANES** do Trung tâm Thống kê Y tế Quốc gia (**NCHS**) trực thuộc **CDC** Hoa Kỳ thực hiện (`https://wwwn.cdc.gov/nchs/nhanes/`).
* **Quy mô dữ liệu:**
  * *Dữ liệu thô (`dataset/NHANES_2009_2018.csv`):* **49.693 bản ghi** × **515 biến** (47,14 MB).
  * *Dữ liệu sạch (`dataset/dataset.csv`):* **13.219 người trưởng thành** ($\ge 18$ tuổi, không mang thai, có đầy đủ xét nghiệm FPG và HbA1c), **0 giá trị khuyết thiếu**, gồm **25 đặc trưng gốc** mở rộng thành **30 đặc trưng lâm sàng** (chia 7 nhóm) và **1 biến mục tiêu thứ bậc** `Diabetes_Status`:
    * `0` – **Bình thường:** 5.241 mẫu (**39,65%**)
    * `1` – **Tiền đái tháo đường:** 5.425 mẫu (**41,04%**)
    * `2` – **Đái tháo đường:** 2.553 mẫu (**19,31%**)
* **7 nhóm biến đầu vào ($X$):**
  1. *Nhân khẩu học & Kinh tế xã hội (5):* `Age`, `Gender`, `Race_Ethnicity`, `Education_Level`, `PIR`.
  2. *Nhân trắc học & Hình thể (5):* `Weight`, `Height`, `BMI`, `Waist_Circumference`, `Waist_Height_Ratio`.
  3. *Huyết áp & Tim mạch (4):* `Systolic_BP`, `Diastolic_BP`, `Pulse_Rate`, `Pulse_Pressure`.
  4. *Mỡ máu & Chuyển hóa Lipid (4):* `HDL_Cholesterol`, `Triglycerides`, `LDL_Cholesterol`, `TG_to_HDL_Ratio`.
  5. *Tiền sử bệnh lý & Gia đình (4):* `Family_History_Diabetes`, `High_BP_History`, `High_Cholesterol_History`, `Overweight_History`.
  6. *Lối sống & Sinh hoạt (4):* `Smoking_Status`, `Alcohol_Per_Day`, `Sedentary_Minutes`, `Physical_Activity`.
  7. *Biến tương tác sinh lý bậc cao (4):* `Age_x_BMI`, `MAP`, `Lipid_Metabolic_Index`, `WHtR_x_Age`.
  *(Chi tiết đầy đủ từng biến, đơn vị và khoảng giá trị xem tại Từ điển dữ liệu trong [`docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md`](docs/04_REPRODUCIBILITY_PLAN_TEMPLATE.md).)*
* **Bản quyền & Ẩn danh hóa (Licensing & Privacy):** Dữ liệu công khai NHANES thuộc phạm vi **Public Domain (U.S. Government Work – 17 U.S.C. § 105)**, được phép tái sử dụng miễn phí cho nghiên cứu và giáo dục với trích dẫn nguồn NCHS/CDC. Dữ liệu đã được ẩn danh hoàn toàn theo chuẩn **HIPAA Safe Harbor** (chỉ giữ mã `SEQN`, gộp trần tuổi 80, không chứa PII/PHI).

---

## 3. Quy trình Làm việc (Workflow)

```text
[NHANES 2009–2018 thô: 49.693 × 515]
                │
                ▼  (data_cleaner.py — NHANESDataCleaner)
  1. Lọc quần thể (Age >= 18, không mang thai, đủ FPG & HbA1c -> 13.219 mẫu)
  2. Gán nhãn chuẩn ADA (0 / 1 / 2) & Loại bỏ 100% biến gây Data Leakage
  3. Khử mã CDC (7, 9, 77, 99), đồng nhất ALQ101/ALQ111, giải mã skip-pattern
  4. Xử lý ngoại lai sinh lý & Điền khuyết phân tầng (Grouped Median / Mode)
                │
                ▼  (dataset/dataset.csv — 13.219 × 27, 0 missing)
                │
                ▼  (visualizer.py — CorrelationVisualizer)
  5. Tạo 5 biến tương tác sinh lý (tổng 30 đặc trưng) & Xuất correlation_heatmap.png
                │
                ▼  (ordinal_model.py — PureOrdinalLogisticRegression)
  6. Chia Train/Test (80:20, random_state=42) & Chuẩn hóa Z-score trên Train
  7. Huấn luyện Pure OLR (L-BFGS) + Tính ma trận Hessian -> SE, z, p-value, OR, 95% CI
  8. Hiệu chuẩn ngưỡng lâm sàng (α₁: -0,6021 -> -1,2054) tối ưu Độ nhạy Tiền ĐTĐ
                │
                ▼
[Kết quả kiểm chứng trên Tập Test độc lập (N = 2.644)]
  • Độ nhạy phát hiện Tiền ĐTĐ : 85,10%  (Tỷ lệ bỏ sót: 14,90%)
  • Độ nhạy sàng lọc nguy cơ   : 89,52%
  • Adjacent Accuracy (|Y-Ŷ|≤1): 99,17%
  • Sai số cực đoan (|Y-Ŷ|=2)  :  0,83%
```

### Cấu trúc Kho lưu trữ (Repository Structure)
```text
PPTK/
├── docs/                 # 8 biểu mẫu chuẩn (01–08) theo Sổ tay Hướng dẫn Dự án
├── dataset/              # Dữ liệu thô NHANES & dữ liệu sạch dataset.csv
├── claims/               # Tài liệu tham khảo / bằng chứng khoa học (PDF)
├── reports/              # Báo cáo tổng kết cuối kỳ (PDF)
├── releases/v1.0/        # Bản phát hành chính thức v1.0.0 kèm mã nguồn đóng băng & SHA-256
├── data_cleaner.py       # Module OOP tiền xử lý dữ liệu NHANES
├── ordinal_model.py      # Module OOP mô hình Pure OLR & tính Hessian/CI 95%
├── visualizer.py         # Module OOP vẽ biểu đồ Ma trận tương quan
├── main.py               # Script chính chạy toàn bộ pipeline đầu–cuối
├── requirements.txt      # Danh sách phiên bản thư viện cố định
└── README.md             # Tài liệu hướng dẫn tổng quan dự án
```

---

## 4. Hướng dẫn Cài đặt & Thực thi (Setup Instructions)

### 4.1. Yêu cầu môi trường
* **Ngôn ngữ:** Python `3.12.0` (tương thích Python `3.10+`)
* **Thư viện lõi** (được cố định trong [`requirements.txt`](requirements.txt)):
  * `numpy==2.5.2`
  * `pandas==3.0.6`
  * `torch==2.13.0`
  * `matplotlib==3.11.2`

### 4.2. Các bước cài đặt và chạy lại 100% kết quả
```bash
# 1. Tạo và kích hoạt môi trường ảo
python -m venv .venv
# Trên Windows (PowerShell):
.\.venv\Scripts\Activate.ps1
# Trên macOS / Linux:
# source .venv/bin/activate

# 2. Cài đặt thư viện phụ thuộc
pip install -r requirements.txt

# 3. (Tùy chọn) Chạy lại quy trình làm sạch từ dữ liệu thô NHANES_2009_2018.csv
python data_cleaner.py

# 4. Chạy toàn bộ pipeline: vẽ ma trận tương quan, huấn luyện Pure OLR, hiệu chuẩn ngưỡng & đánh giá Test
python main.py
```

*Sau khi chạy `python main.py`, hệ thống sẽ tự động xuất:*
1. Ảnh biểu đồ ma trận tương quan [`correlation_heatmap.png`](correlation_heatmap.png) (300 DPI).
2. Bảng hệ số hồi quy `β`, `Std.Err`, `z-score`, `p-value`, `Odds Ratio` và `95% CI` cho 30 đặc trưng.
3. Kết quả đánh giá lâm sàng trên tập Test độc lập ($N = 2.644$) và ví dụ dự đoán cá nhân hóa.

---

## 5. Giới hạn của Nghiên cứu (Limitations)

1. **Thiết kế nghiên cứu cắt ngang (Cross-sectional):** Dữ liệu NHANES ghi nhận các đặc trưng và tình trạng đường huyết tại cùng một thời điểm nên các giá trị `OR` phản ánh mối liên hệ dịch tễ, chưa đủ căn cứ khẳng định quan hệ nhân quả theo thời gian như nghiên cứu thuần tập dọc (*longitudinal cohort*).
2. **Trần sinh học của độ chính xác tuyệt đối 3 lớp:** Do loại bỏ hoàn toàn chỉ số đường huyết (`FPG`, `HbA1c`) khỏi đầu vào $X$ để tránh *Data Leakage*, vùng chồng lấn sinh học quanh ranh giới $\text{HbA1c} = 5,6\%\text{–}5,7\%$ giới hạn độ chính xác tuyệt đối 3 lớp; việc hiệu chuẩn ngưỡng ưu tiên Độ nhạy ($85,10\%$) cũng chấp nhận tăng số ca cảnh báo giả ở nhóm Bình thường (Độ đặc hiệu $45,06\%$).
3. **Đa cộng tuyến trong cụm biến cùng nhóm:** Một số cụm biến nhân trắc (`BMI`–`Waist_Circumference`–`WHtR`) và lipid (`Triglycerides`–`TG_to_HDL_Ratio`) có tương quan cao ($r = 0,9$), làm mở rộng sai số chuẩn của từng biến riêng lẻ trong mô hình đầy đủ 30 biến.
4. **Dữ liệu khuyết có khả năng MNAR:** Các biến nhạy cảm như tỷ lệ thu nhập (`PIR`, khuyết 9,9%) và mức tiêu thụ rượu bia (`Alcohol_Per_Day`, khuyết 21,4%) có thể tồn tại cơ chế khuyết không ngẫu nhiên.
5. **Phạm vi áp dụng lâm sàng & Chuyển giao quần thể:** Mô hình đóng vai trò là **công cụ hỗ trợ sàng lọc ban đầu (CDSS)**, không thay thế xét nghiệm chẩn đoán và quyết định của bác sĩ; **không áp dụng cho phụ nữ mang thai** và cần hiệu chuẩn lại điểm cắt $\alpha_1, \alpha_2$ nếu triển khai trên quần thể người Việt Nam/Châu Á.

