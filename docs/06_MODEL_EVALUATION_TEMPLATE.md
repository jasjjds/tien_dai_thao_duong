# 06. ĐÁNH GIÁ MÔ HÌNH (MODEL EVALUATION TEMPLATE)

**Mô hình chính:** Hồi quy Logistic Thứ bậc Thuần túy (`PureOrdinalLogisticRegression`, Cumulative Logit + Cost-Sensitive Calibration)  
**Tập kiểm thử độc lập (Hold-out Test Set):** $N_{\text{test}} = 2.644$ mẫu (20% dữ liệu, chưa từng được dùng để tính tham số chuẩn hóa Z-score, trọng số $\beta$ hay ngưỡng cắt $\alpha_1$)

---

## 1. Hệ thống Chỉ số Hiệu năng Đa chiều (Performance Metrics)

### 1.1. Ma trận Nhầm lẫn trên Tập Kiểm thử Độc lập ($N = 2.644$, sau Hiệu chuẩn Ngưỡng)

| Thực tế \ Dự đoán | 0: Bình thường | 1: Tiền đái tháo đường | 2: Đái tháo đường | Tổng thực tế |
| :--- | :---: | :---: | :---: | :---: |
| **0: Bình thường** | **456** | 539 | 17 | **1.012** |
| **1: Tiền đái tháo đường** | 166 | **868** | 80 | **1.114** |
| **2: Đái tháo đường** | 5 | 350 | **163** | **518** |
| **Tổng dự đoán** | **627** | **1.757** | **260** | **2.644** |

### 1.2. Đối chiếu Hiệu năng Lâm sàng: Ngưỡng Mặc định vs Ngưỡng Hiệu chuẩn

| Chỉ số đánh giá lâm sàng | Ngưỡng mặc định ($\alpha_1 = -0,6021$) | Ngưỡng hiệu chuẩn ($\alpha_1 = -1,2054$) | Đánh giá cải thiện |
| :--- | :---: | :---: | :--- |
| **Độ nhạy phát hiện Tiền ĐTĐ** ($Y=1 \rightarrow \hat{Y} \ge 1$) | 72,98% | **85,10%** | **+12,12%** (Vượt mục tiêu sàng lọc $>85\%$) |
| **Tỷ lệ bỏ sót bệnh nhân Tiền ĐTĐ (FNR)** | 27,02% | **14,90%** | **−12,12%** (Giảm gần một nửa ca bỏ sót) |
| **Độ nhạy sàng lọc chung người có nguy cơ** ($Y \ge 1$) | 80,70% | **89,52%** | **+8,82%** (Bắt trúng 1.461 / 1.632 ca có bất thường) |
| **Độ an toàn lâm sàng (*Adjacent Accuracy*, $\|Y - \hat{Y}\| \le 1$)** | 98,83% | **99,17%** | **+0,34%** (2.622 / 2.644 ca đúng hoặc lệch tối đa 1 bậc) |
| **Tỷ lệ sai số cực đoan ($\|Y - \hat{Y}\| = 2$)** | 1,17% | **0,83%** | **−0,34%** (Cực thấp $< 1\%$; chỉ 5/518 ca ĐTĐ bị đoán nhầm thành Bình thường) |

### 1.3. Bảng Chỉ số Chi tiết Theo Từng Lớp & Sàng lọc Nhị phân (Sau Hiệu chuẩn)

| Phân lớp / Góc độ đánh giá | Sensitivity (Recall) | Specificity | Precision (PPV) | F1-Score |
| :--- | :---: | :---: | :---: | :---: |
| **Lớp 0: Bình thường** | 45,06% | **89,52%** | **72,73%** | 55,64% |
| **Lớp 1: Tiền đái tháo đường** | **77,92%** *(gộp cảnh báo $\ge 1$: **85,10%**)* | 41,90% | 49,40% | **60,47%** |
| **Lớp 2: Đái tháo đường** | 31,47% | **95,44%** | **62,69%** | 41,90% |
| **Sàng lọc Lâm sàng (Bình thường vs Có nguy cơ `[1+2]`)** | **89,52%** | 45,06% | **72,43%** | **80,08%** *(Screening Accuracy: **72,50%**)* |

---

## 2. Đánh giá Độ bất định & Hiệu chuẩn (Uncertainty & Calibration)

### 2.1. Định lượng độ bất định qua Ma trận Hessian và Khoảng tin cậy 95% (95% CI)
Thay vì chỉ báo cáo ước lượng điểm, mô hình sử dụng nghịch đảo ma trận Hessian ($H^{-1}$) tại điểm cực tiểu Negative Log-Likelihood để ước lượng sai số chuẩn (`SE`) và khoảng tin cậy `95% CI` cho từng hệ số $\beta_j$ và `OR`:
* **Nhóm yếu tố có độ chắc chắn cực cao (CI hẹp, $p < 0,001$):**
  * `Family_History_Diabetes`: $\text{OR} = 1,348$, `SE = 0,020`, `95% CI [1,30 – 1,40]`.
  * `Gender (Nam)`: $\text{OR} = 1,439$, `SE = 0,031`, `95% CI [1,36 – 1,53]`.
  * `HDL_Cholesterol`: $\text{OR} = 0,791$, `SE = 0,026`, `95% CI [0,75 – 0,83]`.
  * `High_Cholesterol_History`: $\text{OR} = 1,168$, `SE = 0,022`, `95% CI [1,12 – 1,22]`.
  * `High_BP_History`: $\text{OR} = 1,146$, `SE = 0,024`, `95% CI [1,09 – 1,20]`.
* **Nhóm yếu tố có khoảng tin cậy rộng hơn do đa cộng tuyến:** `Waist_Height_Ratio` (`95% CI [1,10 – 4,57]`), `Age_x_BMI` (`95% CI [1,08 – 2,59]`) — vẫn hoàn toàn nằm phía trên mốc $1,0$ ($p < 0,05$), nhưng cần lưu ý sự phân tán do tương quan $r = 0,9$ với `BMI` và `Waist_Circumference`.

### 2.2. Hiệu chuẩn Ngưỡng Lâm sàng (*Cost-Sensitive Calibration*)
* Bản chất hàm liên kết Cumulative Logit đảm bảo tổng xác suất dự đoán 3 lớp luôn bằng $1,0$ và tuân thủ thứ tự đơn điệu theo điểm nguy cơ tiềm ẩn $\eta_i = X_i \beta$.
* Điểm cắt thống kê mặc định ($\alpha_1 = -0,6021, \alpha_2 = 1,9402$) cân bằng chi phí lỗi 1:1 giữa False Negative và False Positive, dẫn đến bỏ sót tới 27,02% ca tiền đái tháo đường.
* Bằng cách hiệu chuẩn $\alpha_1 \rightarrow -1,2054$ hoàn toàn trên tập Train (nhắm phân vị 12% của điểm $\eta$ nhóm tiền đái tháo đường), mô hình đẩy độ nhạy trên tập Test độc lập lên **85,10%**, phù hợp với mục tiêu dự phòng sớm.

---

## 3. Đánh giá Rủi ro Lâm sàng & Giới hạn (Risk Assessment & Limitations)

### 3.1. Phân tích hậu quả lâm sàng của Âm tính giả (FN) vs Dương tính giả (FP)
* **Âm tính giả (False Negative – Bỏ sót ca bệnh) [Rủi ro cao]:**
  * Bỏ sót người tiền đái tháo đường (166 ca / 1.114 ca = 14,90%) làm chậm cơ hội điều chỉnh lối sống; bỏ sót người đái tháo đường thực sự là nguy hiểm nhất vì có thể dẫn đến biến chứng vi mạch/tim mạch không được kiểm soát.
  * *Mức kiểm soát của mô hình:* Chỉ có **5 / 518 ca ĐTĐ (0,97%)** bị phân nhầm thành Bình thường — mức rủi ro cực thấp.
* **Dương tính giả (False Positive – Cảnh báo nhầm người khỏe) [Rủi ro thấp, chấp nhận được]:**
  * Có 539 người bình thường bị xếp vào diện nghi ngờ tiền đái tháo đường (khiến Specificity nhóm Bình thường là 45,06%).
  * *Ý nghĩa y tế:* Trong sàng lọc bước 1 tại cộng đồng, hậu quả của FP chỉ là khuyến nghị người dân làm thêm xét nghiệm đường huyết mao mạch/FPG/HbA1c chi phí thấp để khẳng định — hoàn toàn chấp nhận được để đổi lấy việc phát hiện gần **90%** người có rối loạn đường huyết.

### 3.2. Các giới hạn kỹ thuật cần lưu ý
1. **Giới hạn trần sinh học của Exact 3-Class Accuracy (~56%–59%):** Do loại bỏ hoàn toàn FPG và HbA1c khỏi $X$, vùng chồng lấn sinh học giữa ranh giới $\text{HbA1c} = 5,6\%$ và $5,7\%$ không thể phân tách tuyệt đối chỉ bằng chỉ số nhân trắc và mỡ máu.
2. **Thiết kế dữ liệu cắt ngang (Cross-sectional):** Các giá trị `OR` phản ánh mối liên hệ đồng thời tại thời điểm khảo sát, chưa đủ căn cứ khẳng định quan hệ nhân quả theo thời gian như nghiên cứu thuần tập dọc (longitudinal cohort).
3. **Tính khái quát hóa ngoài quần thể Hoa Kỳ:** Dữ liệu NHANES đại diện cho dân số Hoa Kỳ; khi triển khai tại Việt Nam hoặc Châu Á (nơi ngưỡng BMI béo phì thấp hơn, $\ge 23\text{–}25\text{ kg/m}^2$), cần hiệu chuẩn lại điểm cắt $\alpha_1, \alpha_2$ trên dữ liệu địa phương.

