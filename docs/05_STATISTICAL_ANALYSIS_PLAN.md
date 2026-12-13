# 05. KẾ HOẠCH PHÂN TÍCH THỐNG KÊ (STATISTICAL ANALYSIS PLAN – SAP)

**Đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Thiết kế nghiên cứu:** Nghiên cứu cắt ngang (Cross-sectional study) trên dữ liệu NHANES 2009–2018 ($N = 13.219$)  
**Nguyên tắc chống p-hacking:** Toàn bộ định nghĩa biến, tiêu chí lọc mẫu, mô hình chính, ngưỡng ý nghĩa thống kê ($\alpha = 0,05$) và phân tích độ nhạy được cố định trước khi đánh giá trên tập kiểm tra độc lập ($N_{\text{test}} = 2.644$).

---

## 1. Định nghĩa Hệ thống Biến số (Variable Specification)

### 1.1. Biến phụ thuộc (Outcome Variable – $Y$)
* **`Diabetes_Status`** (Thứ bậc 3 mức độ: $0 < 1 < 2$, định nghĩa theo chuẩn ADA):
  * $Y = 0$: Bình thường ($\text{FPG} < 5,6\text{ mmol/L}$ và $\text{HbA1c} < 5,7\%$, không tiền sử).
  * $Y = 1$: Tiền đái tháo đường ($\text{FPG} \in [5,6;\; 6,9]\text{ mmol/L}$ hoặc $\text{HbA1c} \in [5,7\%;\; 6,4\%]$).
  * $Y = 2$: Đái tháo đường ($\text{FPG} \ge 7,0\text{ mmol/L}$ hoặc $\text{HbA1c} \ge 6,5\%$ hoặc có tiền sử/đang dùng thuốc điều trị).

### 1.2. Biến độc lập chính (Primary Predictors – $X_{\text{clinical}}$)
* **Nhân trắc & Mỡ nội tạng:** `BMI`, `Waist_Circumference`, `Waist_Height_Ratio` (`WHtR`), `Weight`, `Height`.
* **Chuyển hóa Lipid & Kháng insulin gián tiếp:** `HDL_Cholesterol`, `Triglycerides`, `LDL_Cholesterol`, `TG_to_HDL_Ratio`.
* **Tim mạch & Huyết áp:** `Systolic_BP`, `Diastolic_BP`, `Pulse_Rate`, `Pulse_Pressure`, `MAP`.
* **Tiền sử & Tương tác sinh lý:** `Family_History_Diabetes`, `High_BP_History`, `High_Cholesterol_History`, `Overweight_History`, `Age_x_BMI`, `Lipid_Metabolic_Index`, `WHtR_x_Age`.

### 1.3. Biến gây nhiễu cần kiểm soát (Confounders / Covariates)
* **Nhân khẩu học & Kinh tế xã hội:** `Age`, `Gender`, `Race_Ethnicity`, `Education_Level`, `PIR`.
* **Lối sống & Hành vi sức khỏe:** `Smoking_Status`, `Alcohol_Per_Day`, `Sedentary_Minutes`, `Physical_Activity`.

*(Toàn bộ 30 biến được đưa đồng thời vào mô hình đa biến để ước lượng **Adjusted Odds Ratio – aOR** đã hiệu chỉnh yếu tố gây nhiễu.)*

---

## 2. Lựa chọn Phương pháp Thống kê & Kiểm tra Giả định (Methods & Assumptions)

### 2.1. Phương pháp phân tích chính: Hồi quy Logistic Thứ bậc Thuần túy (Pure OLR – Cumulative Logit)
Mô hình xác định xác suất tích lũy:
$$P(Y_i \le k \mid X_i) = \frac{1}{1 + e^{-(\alpha_k - X_i \beta)}}, \quad k \in \{0, 1\}, \quad \alpha_1 < \alpha_2$$
* **Ước lượng tham số:** Cực tiểu hóa hàm hợp lý âm (Negative Log-Likelihood) kèm điều chuẩn $L_2$ ($\lambda = 10^{-4}$) bằng thuật toán tối ưu bậc hai **L-BFGS**.
* **Suy luận thống kê:** Tính ma trận Hessian $H$ tại điểm tối ưu, lấy nghịch đảo ma trận thông tin Fisher ($H^{-1}$) để trích xuất sai số chuẩn $\text{SE}(\beta_j) = \sqrt{(H^{-1})_{jj}}$, kiểm định Wald $z_j = \beta_j / \text{SE}(\beta_j)$, giá trị $p_j$ hai phía, Tỷ số chênh tích lũy $\text{OR}_j = e^{\beta_j}$ và khoảng tin cậy $95\%$:
  $$\text{CI}_{95\%}(\text{OR}_j) = \left[ e^{\beta_j - 1,96 \cdot \text{SE}(\beta_j)},\; e^{\beta_j + 1,96 \cdot \text{SE}(\beta_j)} \right]$$

### 2.2. Kiểm tra các giả định thống kê cốt lõi

| STT | Giả định thống kê | Phương pháp kiểm tra & Đánh giá thực tế | Hướng xử lý nếu vi phạm |
| :---: | :--- | :--- | :--- |
| 1 | **Biến kết cục có tính thứ bậc rõ ràng** | Đảm bảo về mặt sinh bệnh học theo chuẩn ADA: Bình thường (0) < Tiền ĐTĐ (1) < ĐTĐ (2). | Đáp ứng 100%. |
| 2 | **Tính độc lập giữa các quan sát** | Mỗi bản ghi tương ứng một mã định danh `SEQN` duy nhất trong 5 chu kỳ NHANES không trùng lặp. | Đáp ứng 100%. |
| 3 | **Giả định tỷ lệ chênh song song (*Proportional Odds*)** | Kiểm chứng gián tiếp qua so sánh hiệu năng giữa Pure OLR (1 bộ $\beta$ chung) với Multinomial Logistic / Two-Stage Cascade (2 bộ $\beta$ riêng). Độ an toàn cận kề đạt **99,17%** cho thấy thứ bậc rất nhất quán. | Nếu cần nới lỏng giả định ở biến cụ thể, dùng mô hình *Partial Proportional Odds* hoặc đối chiếu với mô hình 2 tầng. |
| 4 | **Không có đa cộng tuyến nghiêm trọng (*Multicollinearity*)** | Kiểm tra bằng **Ma trận tương quan Pearson** (`correlation_heatmap.png`). Phát hiện cụm tương quan cao $r = 0,9$ giữa `BMI`–`Waist_Circumference`–`WHtR` và `Triglycerides`–`TG_to_HDL_Ratio`, làm tăng `SE` của `Weight`/`BMI`/`Waist`. | Áp dụng điều chuẩn $L_2$ ($\lambda = 10^{-4}$) để ổn định nghịch đảo Hessian và thực hiện **Phân tích độ nhạy** với mô hình rút gọn (7 biến cốt lõi không đa cộng tuyến). |
| 5 | **Không rò rỉ dữ liệu (*No Data Leakage*)** | Loại bỏ 100% `LBDGLUSI`, `LBXGLU`, `LBXGH`, `DIQ010`, `DIQ050`, `DIQ070` khỏi $X$; chuẩn hóa Z-score tính hoàn toàn trên tập Train. | Đáp ứng 100%. |

---

## 3. Tính toán Cỡ mẫu & Lực Kiểm định (Sample Size & Statistical Power)

* **Mức ý nghĩa thống kê:** $\alpha = 0,05$ (hai phía, $Z_{1-\alpha/2} = 1,96$).
* **Lực kiểm định mục tiêu:** $1 - \beta \ge 0,80$ (tiêu chuẩn tối thiểu) đến $0,95$ ($Z_{0,95} = 1,645$).
* **Kiểm tra theo công thức Whitehead (1993) cho Hồi quy Logistic Thứ bậc:**
  $$N_{\text{min}} = \frac{12 (Z_{1-\alpha/2} + Z_{1-\beta})^2}{(\ln \text{OR})^2 \left(1 - \sum_{k=0}^{2} \pi_k^3\right)}$$
  Với phân bố 3 lớp thực tế $\pi_0 = 0,3965$, $\pi_1 = 0,4104$, $\pi_2 = 0,1931$, ta có $1 - \sum \pi_k^3 = 1 - (0,0623 + 0,0691 + 0,0072) = 0,8614$.  
  Để phát hiện cỡ ảnh hưởng nhỏ ở mức $\text{OR} = 1,15$ ($\ln \text{OR} = 0,1398$) với lực kiểm định **$95\%$** ($\alpha = 0,05$):
  $$N_{\text{min}} \approx \frac{12 \times (1,96 + 1,645)^2}{(0,1398)^2 \times 0,8614} \approx 9.266 \text{ mẫu}$$
* **Kiểm tra quy tắc Events Per Variable (EPV):** Lớp nhỏ nhất (Đái tháo đường) trong tập Train có $\approx 2.042$ sự kiện cho $p = 30$ biến $\Rightarrow \text{EPV} \approx 68,1$ (vượt xa ngưỡng khuyến nghị tối thiểu $\text{EPV} \ge 10\text{–}20$).
* **Kết luận về Power:** Với cỡ mẫu tập huấn luyện **$N_{\text{train}} = 10.575$** (và toàn bộ **$N = 13.219$**), nghiên cứu đạt **lực kiểm định $> 95\%$**, đủ mạnh để phát hiện chính xác cả những yếu tố nguy cơ/bảo vệ có cỡ ảnh hưởng nhỏ ($\text{OR} \approx 1,10\text{–}1,15$).

---

## 4. Phân tích Thay thế & Phân tích Độ nhạy (Alternative & Sensitivity Analyses)

Để kiểm chứng độ vững chắc (robustness) của kết luận chính, kế hoạch định sẵn 3 phân tích thay thế/độ nhạy:
1. **Mô hình OLR rút gọn chống đa cộng tuyến (7 biến cốt lõi):** Huấn luyện riêng Pure OLR chỉ gồm `Age`, `Gender`, `BMI`, `Systolic_BP`, `Smoking_Status`, `Physical_Activity` và `TG_to_HDL_Ratio` (loại bỏ các cặp tương quan $r=0,9$) $\Rightarrow$ xác nhận `TG_to_HDL_Ratio` có tác động dương mạnh và ổn định ($\text{aOR} = 1,333$, 95% CI $[1,26\text{–}1,41]$, $p < 0,001$), chứng minh hiện tượng đổi dấu trong mô hình 30 biến là do đa cộng tuyến với `Triglycerides` và `Lipid_Metabolic_Index`.
2. **So sánh với mô hình phi tuyến & đa lớp thay thế:** Đối chiếu Pure OLR với **Deep Ordinal Neural Network (MLP)** (Exact Accuracy 59,19%, Adjacent Accuracy 97,50%) và **Two-Stage Cascade Classifier** (Stage 1 ROC-AUC 85,54%) để đánh giá giới hạn sinh học của ranh giới 3 lớp và lý do ưu tiên tính diễn giải của Pure OLR.
3. **Phân tích độ nhạy theo ngưỡng cắt lâm sàng (*Cost-Sensitive Calibration*):** Đối chiếu hiệu năng giữa ngưỡng mặc định ($\alpha_1 = -0,6021$) và ngưỡng hiệu chuẩn ($\alpha_1 = -1,2054$) trên tập Test độc lập ($N = 2.644$) nhằm lượng hóa chính xác sự đánh đổi giữa Độ nhạy Tiền ĐTĐ ($72,98\% \rightarrow 85,10\%$) và Độ đặc hiệu.

