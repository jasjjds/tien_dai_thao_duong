# 01. CÂU HỎI LÂM SÀNG (CLINICAL QUESTION TEMPLATE)

**Tên đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Nhóm thực hiện:** Đinh Quang Trung (`Trung.dq2414590@sis.hust.edu.vn`), Nguyễn Gia Bảo (`Bao.ng2414473@sis.hust.edu.vn`)  
**Đơn vị:** Trường Điện – Điện tử, Đại học Bách khoa Hà Nội  
**Môn học:** Phương pháp Thống kê và Nền tảng Khoa học Dữ liệu Y sinh  
**Nguồn dữ liệu:** Khảo sát Kiểm tra Sức khỏe và Dinh dưỡng Quốc gia Hoa Kỳ – NHANES (giai đoạn 2009–2018)

---

## 1. Bối cảnh nghiên cứu (Background)

### 1.1. Thực trạng dịch tễ và gánh nặng y tế
Đái tháo đường tuýp 2 (T2DM) đang trở thành một trong những gánh nặng y tế cộng đồng nghiêm trọng nhất trên toàn cầu:
* Hiện có khoảng **589 triệu người trưởng thành** (từ 20 đến 79 tuổi) mắc bệnh đái tháo đường, tương đương tỷ lệ **1/9 dân số trưởng thành**, và được dự báo sẽ tăng lên **853 triệu người vào năm 2050**.
* Năm 2024, bệnh lý này là nguyên nhân gây ra **3,4 triệu ca tử vong** (trung bình cứ 9 giây có 1 người tử vong) và tạo ra chi phí y tế toàn cầu ít nhất **1 nghìn tỷ USD**, tăng **338%** so với 17 năm trước.
* Đái tháo đường tuýp 2 chiếm khoảng **90%** tổng số ca bệnh, phát triển do suy giảm chức năng tế bào beta tụy tiến triển trên nền tảng đề kháng insulin và là bệnh lý mạn tính **không thể chữa khỏi hoàn toàn** khi đã khởi phát.

### 1.2. Ý nghĩa "cửa sổ vàng" của giai đoạn tiền đái tháo đường
Khác với đái tháo đường tuýp 2, **tiền đái tháo đường (Prediabetes)** là trạng thái tăng đường huyết trung gian (vượt mức bình thường nhưng chưa đạt ngưỡng chẩn đoán đái tháo đường) có thể **phục hồi và đảo ngược** nếu được phát hiện sớm và can thiệp kịp thời thông qua điều chỉnh lối sống, chế độ ăn uống, vận động hoặc sử dụng thuốc. Nếu không được can thiệp, khoảng **5% đến 10%** người tiền đái tháo đường sẽ tiến triển thành đái tháo đường tuýp 2 mỗi năm, kèm theo sự tích tụ sớm của rối loạn lipid máu, tiền tăng huyết áp, stress oxy hóa và nguy cơ biến cố tim mạch.

### 1.3. Khoảng trống tri thức cần giải quyết (Knowledge Gap)
Mặc dù nhiều mô hình học máy đã được đề xuất để dự đoán đái tháo đường, thực tiễn nghiên cứu vẫn còn ba hạn chế cốt lõi:
1. **Bỏ qua bản chất tiến triển thứ bậc của bệnh:** Phần lớn nghiên cứu chỉ thiết lập bài toán phân loại nhị phân (có bệnh / không bệnh) hoặc phân loại đa lớp danh nghĩa, làm mất đi trật tự sinh bệnh học liên tục ($\text{Bình thường} < \text{Tiền đái tháo đường} < \text{Đái tháo đường}$).
2. **Thiếu tính minh bạch lâm sàng:** Các mô hình hộp đen (Random Forest, XGBoost, mạng nơ-ron sâu) khó lượng hóa trực tiếp chiều hướng tác động, Tỷ số chênh (Odds Ratio – OR) và khoảng tin cậy 95% (95% CI) của từng yếu tố nguy cơ để bác sĩ giải thích cho bệnh nhân.
3. **Chưa tối ưu hóa cho mục tiêu điều trị sớm:** Việc tối ưu thuần túy theo độ chính xác tổng thể (Accuracy) thường dẫn đến tỷ lệ bỏ sót (False Negative) cao ở nhóm tiền đái tháo đường, làm mất cơ hội can thiệp dự phòng sớm tại cộng đồng.

---

## 2. Các bên liên quan (Stakeholders)

| Nhóm đối tượng | Vai trò & Mối quan tâm chính | Lợi ích kỳ vọng từ nghiên cứu |
| :--- | :--- | :--- |
| **Bác sĩ lâm sàng & Bác sĩ tuyến cơ sở** | Sàng lọc, phân tầng nguy cơ và tư vấn dự phòng cho người đến khám tổng quát. | Có công cụ hỗ trợ ra quyết định lâm sàng (CDSS) minh bạch; định lượng được mức độ nguy cơ của từng yếu tố (OR, 95% CI) để giải thích rõ ràng cho bệnh nhân. |
| **Người dân & Nhóm nguy cơ cao** | Phát hiện sớm bất thường chuyển hóa trước khi chuyển sang đái tháo đường mạn tính. | Được cảnh báo sớm dựa trên các chỉ số nhân trắc, huyết áp, lối sống và xét nghiệm mỡ máu thường quy; chủ động điều chỉnh lối sống để đảo ngược tiền đái tháo đường. |
| **Nhà quản lý y tế & Bệnh viện** | Phân bổ nguồn lực xét nghiệm chuyên sâu (FPG, HbA1c) hiệu quả, giảm gánh nặng chi phí điều trị biến chứng. | Ưu tiên chỉ định xét nghiệm khẳng định đúng nhóm nguy cơ cao (độ nhạy sàng lọc cao), giảm thiểu chi phí dài hạn cho hệ thống y tế. |
| **Kỹ sư & Nhà nghiên cứu Khoa học Dữ liệu Y sinh** | Thiết kế quy trình tiền xử lý dữ liệu y sinh chuẩn hóa, tái lập và chống rò rỉ dữ liệu. | Tham khảo pipeline chuẩn mực từ dữ liệu thô NHANES, phương pháp mô hình hóa Hồi quy Logistic Thứ bậc thuần túy (Pure OLR) và kỹ thuật hiệu chuẩn ngưỡng theo chi phí lâm sàng. |

---

## 3. Khung cấu trúc câu hỏi lâm sàng (PECO Framework)

Do nghiên cứu sử dụng dữ liệu khảo sát quan sát cắt ngang (cross-sectional survey) từ NHANES, khung **PECO** (Population – Exposure – Comparator – Outcome) được áp dụng:

* **P – Quần thể nghiên cứu (Population):**
  * Người trưởng thành từ **18 tuổi trở lên** (`RIDAGEYR >= 18`) tham gia 5 chu kỳ khảo sát NHANES giai đoạn 2009–2018.
  * Loại trừ phụ nữ đang mang thai (`RIDEXPRG == 1`) do sinh lý chuyển hóa glucose thai kỳ có tiêu chuẩn chẩn đoán khác biệt.
  * Có đầy đủ kết quả hai xét nghiệm chuẩn chẩn đoán đường huyết là đường huyết lúc đói (**FPG**, `LBDGLUSI`, mmol/L) và **HbA1c** (`LBXGH`, %), tạo thành quần thể nghiên cứu gồm **$N = 13.219$ đối tượng**.

* **E – Biến phơi nhiễm / Đặc trưng đầu vào (Exposures / Predictors):**
  * Tập hợp **30 đặc trưng lâm sàng độc lập** chia thành **7 nhóm**:
    1. *Nhân khẩu học & Kinh tế xã hội (5 biến):* `Age`, `Gender`, `Race_Ethnicity`, `Education_Level`, `PIR`.
    2. *Nhân trắc học & Hình thể (5 biến):* `Weight`, `Height`, `BMI`, `Waist_Circumference`, `Waist_Height_Ratio` (`WHtR`).
    3. *Huyết áp & Tim mạch (4 biến):* `Systolic_BP`, `Diastolic_BP`, `Pulse_Rate`, `Pulse_Pressure`.
    4. *Mỡ máu & Chuyển hóa Lipid (4 biến):* `HDL_Cholesterol`, `Triglycerides`, `LDL_Cholesterol`, `TG_to_HDL_Ratio`.
    5. *Tiền sử bệnh lý bản thân & Gia đình (4 biến):* `Family_History_Diabetes`, `High_BP_History`, `High_Cholesterol_History`, `Overweight_History`.
    6. *Lối sống & Thói quen sinh hoạt (4 biến):* `Smoking_Status`, `Alcohol_Per_Day`, `Sedentary_Minutes`, `Physical_Activity`.
    7. *Biến tương tác sinh lý bậc cao (4 biến):* `Age_x_BMI`, `MAP`, `Lipid_Metabolic_Index`, `WHtR_x_Age`.
  * *(Lưu ý chống rò rỉ dữ liệu: Toàn bộ biến xét nghiệm đường huyết FPG, HbA1c và tiền sử dùng thuốc đái tháo đường được loại bỏ hoàn toàn khỏi tập phơi nhiễm $X$.)*

* **C – Nhóm đối chứng (Comparator):**
  * Nhóm người trưởng thành có tình trạng đường huyết **Bình thường (`Diabetes_Status = 0`)**: $\text{FPG} < 5,6\text{ mmol/L}$ **và** $\text{HbA1c} < 5,7\%$, không có tiền sử bác sĩ chẩn đoán hoặc sử dụng thuốc hạ đường huyết.

* **O – Biến kết cục (Outcome):**
  * Biến phân loại **thứ bậc 3 mức độ** `Diabetes_Status` ($0 < 1 < 2$) được gán nhãn theo tiêu chuẩn của Hiệp hội Đái tháo đường Hoa Kỳ (**ADA**):
    * `0` – **Bình thường (Normal):** $\text{FPG} < 5,6\text{ mmol/L}$ và $\text{HbA1c} < 5,7\%$.
    * `1` – **Tiền đái tháo đường (Prediabetes):** $\text{FPG}$ từ $5,6\text{–}6,9\text{ mmol/L}$ hoặc $\text{HbA1c}$ từ $5,7\%\text{–}6,4\%$ (không thuộc nhóm 2).
    * `2` – **Đái tháo đường (Diabetes):** $\text{FPG} \ge 7,0\text{ mmol/L}$ hoặc $\text{HbA1c} \ge 6,5\%$ hoặc có tiền sử bác sĩ chẩn đoán / đang dùng thuốc điều trị đái tháo đường.

### 3.1. Câu hỏi nghiên cứu chính (Primary Clinical Question)
> *"Trên quần thể người trưởng thành không mang thai tham gia khảo sát NHANES (2009–2018), các yếu tố nhân khẩu học, nhân trắc học, tim mạch, rối loạn lipid máu, tiền sử bệnh lý, lối sống và các chỉ số tương tác chuyển hóa có mối liên hệ độc lập như thế nào với nguy cơ tiến triển theo thứ bậc từ Bình thường → Tiền đái tháo đường → Đái tháo đường; và mô hình Hồi quy Logistic Thứ bậc thuần túy (Pure OLR) kết hợp hiệu chuẩn ngưỡng lâm sàng có thể đạt độ nhạy sàng lọc sớm tiền đái tháo đường trên 85% mà không cần sử dụng trực tiếp chỉ số đường huyết đầu vào hay không?"*

### 3.2. Các câu hỏi nghiên cứu phụ (Secondary Questions)
1. Tỷ lệ hiện mắc của ba nhóm trạng thái đường huyết (Bình thường, Tiền đái tháo đường, Đái tháo đường) theo tiêu chuẩn ADA trong quần thể nghiên cứu là bao nhiêu?
2. Những chỉ số nào đóng vai trò là yếu tố nguy cơ độc lập ($\text{OR} > 1, p < 0,05$) và những chỉ số nào đóng vai trò là yếu tố bảo vệ ($\text{OR} < 1, p < 0,05$) sau khi đã hiệu chỉnh đồng thời các yếu tố gây nhiễu?
3. Các biến tương tác sinh lý bậc cao (như `Age_x_BMI`, `Lipid_Metabolic_Index`) có đóng góp ý nghĩa thống kê vào việc giải thích tiến triển bệnh hay không?
4. Kỹ thuật hiệu chuẩn ngưỡng theo chi phí lâm sàng (*Cost-Sensitive Calibration*) cải thiện như thế nào đối với Độ nhạy phát hiện tiền đái tháo đường, tỷ lệ bỏ sót ca bệnh và độ an toàn lâm sàng (*Adjacent Accuracy*)?

---

## 4. Giả thuyết nghiên cứu (Research Hypotheses)

Mức ý nghĩa thống kê chuẩn được thiết lập là $\alpha = 0,05$ (kiểm định hai phía, tương ứng $|z| > 1,96$ và khoảng tin cậy 95% của OR không chứa giá trị $1,0$).

### 4.1. Giả thuyết về mối liên hệ của các yếu tố nguy cơ và yếu tố bảo vệ (OLR)
* **Giả thuyết không ($H_{01}$):** Không tồn tại mối liên hệ độc lập có ý nghĩa thống kê giữa các đặc trưng lâm sàng $X_j$ (nhân khẩu học, béo phì trung tâm, huyết áp, lipid máu, tiền sử gia đình, lối sống và biến tương tác) với xác suất tiến triển lên giai đoạn đường huyết nặng hơn:
  $$H_{01}: \beta_j = 0 \quad (\text{tương đương } \text{OR}_j = e^{\beta_j} = 1) \quad \forall j \in \{1, \dots, 30\}$$
* **Giả thuyết đối ($H_{a1}$):** Tồn tại ít nhất một đặc trưng lâm sàng $X_j$ có tác động độc lập và có ý nghĩa thống kê lên nguy cơ tiến triển bệnh theo thứ bậc:
  $$H_{a1}: \exists j \text{ sao cho } \beta_j \ne 0 \quad (\text{OR}_j \ne 1,\; p_j < 0,05)$$
  Cụ thể:
  * Các yếu tố tuổi tác (`Age`), béo phì trung tâm (`WHtR`), tương tác tuổi–BMI (`Age_x_BMI`), rối loạn lipid (`Triglycerides`, `Lipid_Metabolic_Index`), tiền sử gia đình (`Family_History_Diabetes`) và tiền sử bệnh chuyển hóa (`High_BP_History`, `High_Cholesterol_History`) có $\beta_j > 0$ ($\text{OR}_j > 1$, làm tăng nguy cơ tiến triển bệnh).
  * Các yếu tố `HDL_Cholesterol`, `Physical_Activity` và `Education_Level` có $\beta_j < 0$ ($\text{OR}_j < 1$, đóng vai trò bảo vệ làm giảm nguy cơ tiến triển bệnh).

### 4.2. Giả thuyết về hiệu năng sàng lọc và hiệu chuẩn ngưỡng lâm sàng
* **Giả thuyết không ($H_{02}$):** Việc hiệu chuẩn ngưỡng cắt $\alpha_1$ theo chi phí lâm sàng trên mô hình OLR không giúp nâng Độ nhạy phát hiện nhóm Tiền đái tháo đường vượt ngưỡng mục tiêu sàng lọc $85\%$ hoặc làm tăng tỷ lệ sai số cực đoan ($|Y - \hat{Y}| = 2$) lên mức không an toàn ($\ge 5\%$).
* **Giả thuyết đối ($H_{a2}$):** Mô hình OLR thuần túy sau hiệu chuẩn ngưỡng lâm sàng đạt Độ nhạy phát hiện tiền đái tháo đường $> 85\%$, Độ nhạy sàng lọc chung người có nguy cơ $> 85\%$, đồng thời duy trì Độ an toàn lâm sàng (*Adjacent Accuracy*) $> 95\%$ và tỷ lệ sai số cực đoan $< 2\%$.

---

## 5. Tác động kỳ vọng (Expected Impact)

1. **Hỗ trợ phát hiện sớm và can thiệp đảo ngược bệnh:** Cung cấp một công cụ sàng lọc ban đầu chi phí thấp, thân thiện với người dùng và tuyến y tế cơ sở, giúp nhận diện sớm phần lớn đối tượng tiền đái tháo đường (mục tiêu độ nhạy $> 85\%$) để kịp thời chỉ định xét nghiệm khẳng định và can thiệp thay đổi lối sống.
2. **Nâng cao tính minh bạch trong hỗ trợ ra quyết định lâm sàng (CDSS):** Thông qua bảng hệ số $\beta$, Tỷ số chênh tích lũy (`OR`), sai số chuẩn (`SE`) và khoảng tin cậy `95% CI` của mô hình OLR thuần túy, bác sĩ có thể giải thích định lượng và thuyết phục cho bệnh nhân hiểu rõ yếu tố nào đang thúc đẩy nguy cơ của họ (ví dụ: vòng eo/chiều cao, mỡ máu, tuổi tác) và yếu tố nào giúp bảo vệ (tăng HDL-C, tăng vận động thể lực).
3. **Đảm bảo tính an toàn y khoa và tính tái lập khoa học:** Khống chế sai số cực đoan giữa người khỏe mạnh và người đái tháo đường thực sự ở mức cực thấp ($< 1\%$), đồng thời thiết lập một quy trình xử lý dữ liệu và mô hình hóa chuẩn hóa, đóng gói hướng đối tượng (OOP), hoàn toàn có thể kiểm chứng và tái lập trên cộng đồng nghiên cứu mở.

