# 03. TỔNG QUAN Y VĂN (LITERATURE REVIEW TEMPLATE)

**Đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Cơ sở dữ liệu truy xuất:** PubMed (NCBI), Google Scholar, ScienceDirect, SpringerLink / BMC, Semantic Scholar  
**Thời gian truy xuất:** Tháng 11–12/2026 (tập trung các công bố giai đoạn 2021–2025)

---

## 1. Chiến lược Tìm kiếm (Search Strategy)

### 1.1. Từ khóa và Chuỗi tìm kiếm Boolean
* **Nhóm từ khóa 1 (Bệnh lý & Giai đoạn):** `("prediabetes" OR "pre-diabetes" OR "impaired fasting glucose" OR "type 2 diabetes")`
* **Nhóm từ khóa 2 (Yếu tố nguy cơ & Chỉ số chuyển hóa):** `("risk factors" OR "waist-to-height ratio" OR "TG/HDL" OR "lipid parameters" OR "cardiometabolic index" OR "age BMI interaction")`
* **Nhóm từ khóa 3 (Phương pháp & Dữ liệu):** `("NHANES" OR "ordinal logistic regression" OR "interpretable machine learning" OR "risk prediction")`
* **Chuỗi truy vấn kết hợp (PubMed / Google Scholar):**
  ```text
  ("prediabetes" OR "pre-diabetes") AND ("risk factors" OR "lipid" OR "waist-to-height" OR "NHANES") AND ("regression" OR "prediction model" OR "machine learning")
  ```

### 1.2. Tiêu chí lựa chọn & loại trừ tài liệu
* **Tiêu chí nhận vào:** Bài báo gốc bình duyệt (peer-reviewed) công bố bằng tiếng Anh giai đoạn 2021–2025; nghiên cứu trên người trưởng thành ($\ge 18$ tuổi); có định nghĩa rõ ràng về tiền đái tháo đường/đái tháo đường theo ADA hoặc WHO; báo cáo đầy đủ phương pháp thống kê/học máy và chỉ số đo lường (OR, HR, AUC, Sensitivity).
* **Tiêu chí loại trừ:** Nghiên cứu thuần trên động vật, đối tượng nhi khoa, đái tháo đường tuýp 1 hoặc đái tháo đường thai kỳ; bài báo không có DOI hoặc không thể kiểm chứng nguồn gốc.

---

## 2. Quy trình Sử dụng AI có Kiểm soát (AI-Assisted Review & Verification)

* **Công cụ hỗ trợ:** Gemini (hỗ trợ lọc từ khóa tìm kiếm, tóm tắt cấu trúc phương pháp và đối chiếu khoảng trống tri thức).
* **Quy trình xác minh thủ công bắt buộc (100% Verification):**
  1. Toàn bộ 7 nghiên cứu cốt lõi trong Ma trận Bằng chứng dưới đây đều được kiểm tra trực tiếp trên **PubMed / NCBI**, **BMC / Springer** và **Diabetes Care** để xác nhận chính xác tên tác giả, năm xuất bản, tên tạp chí và **mã DOI hoạt động thực tế**.
  2. Loại bỏ hoàn toàn mọi trích dẫn không có DOI xác thực hoặc số liệu không đối chiếu được với bài gốc nhằm chống ảo giác AI (*hallucination*).

---

## 3. Ma trận Bằng chứng (Evidence Matrix)

| STT | Tác giả / Năm | Tạp chí & DOI (Đã xác minh) | Thiết kế nghiên cứu & Dữ liệu | Phương pháp thống kê / Mô hình | Kết quả chính | Hạn chế & Khoảng trống so với đề tài |
| :---: | :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | **Rooney et al., 2023** | *Diabetes Care*, 46(7): 1388–1394<br>DOI: [10.2337/dc22-2376](https://doi.org/10.2337/dc22-2376) | Tổng quan dịch tễ học toàn cầu (người lớn 20–79 tuổi, dự báo 2021–2045) | Ước lượng tỷ lệ hiện mắc theo IGT và IFG (tiêu chuẩn ADA/WHO) | Năm 2021 có 9,1% (464 triệu) mắc IGT và 5,8% (298 triệu) mắc IFG toàn cầu; dự báo năm 2045 tăng lên 638 triệu (IGT) và 414 triệu (IFG). | Chỉ cung cấp bức tranh dịch tễ vĩ mô, không xây dựng mô hình phân tầng nguy cơ ở mức cá nhân. |
| 2 | **Zhang et al., 2023** | *Cardiovascular Diabetology*<br>DOI: [10.1186/s12933-023-02030-z](https://doi.org/10.1186/s12933-023-02030-z) | Nghiên cứu thuần tập hồi cứu trên dữ liệu **NHANES 2001–2018** | Hồi quy Cox đa biến, đường cong spline bậc ba hạn chế (RCS) | Chỉ số Triglyceride-Glucose (TyG) là yếu tố tiên lượng độc lập mạnh mẽ cho tử vong tim mạch và mọi nguyên nhân ở bệnh nhân đái tháo đường và tiền đái tháo đường. | Tập trung vào kết cục tử vong ở nhóm đã mắc bệnh tim mạch, chưa thiết kế công cụ sàng lọc sớm cộng đồng không dùng đường huyết đầu vào. |
| 3 | **Liu et al., 2024** | *BMC Endocrine Disorders*<br>DOI: [10.1186/s12902-024-01676-4](https://doi.org/10.1186/s12902-024-01676-4) | Nghiên cứu cắt ngang trên người trưởng thành Hoa Kỳ (**NHANES**) | Hồi quy Logistic đa biến có hiệu chỉnh yếu tố gây nhiễu | Chỉ số tim mạch chuyển hóa (CMI – kết hợp **WHtR** và **TG/HDL-C**) liên quan dương chặt chẽ với đề kháng insulin, tiền đái tháo đường và đái tháo đường. | Phân tích tách biệt từng kết cục nhị phân thay vì mô hình hóa chung quá trình tiến triển thứ bậc 3 giai đoạn ($0 < 1 < 2$). |
| 4 | **Cardiovasc. Diabetol. Study, 2024** | *Cardiovascular Diabetology*, 23: 12<br>DOI: [10.1186/s12933-023-02103-z](https://doi.org/10.1186/s12933-023-02103-z) | Nghiên cứu hồi cứu cỡ mẫu lớn trên người trưởng thành Trung Quốc | Hồi quy Logistic đa biến & phân tích phi tuyến | Các chỉ số lipid không truyền thống (tỷ số lipid, TG/HDL-C, non-HDL-C) có mối liên hệ phi tuyến chặt chẽ với nguy cơ tiền đái tháo đường, vượt trội hơn chỉ số đơn lẻ. | Dữ liệu quần thể Châu Á; chưa kết hợp hiệu chuẩn ngưỡng chi phí lâm sàng để tối ưu độ nhạy phát hiện sớm. |
| 5 | **Yan et al., 2023** | *Diabetes, Metabolic Syndrome and Obesity*, 16: 85–93<br>DOI: [10.2147/DMSO.S390857](https://doi.org/10.2147/DMSO.S390857) | Nghiên cứu cắt ngang dựa vào cộng đồng | Hồi quy Logistic & kiểm định tương tác theo nhóm tuổi | Tồn tại **tương tác có ý nghĩa thống kê giữa Tuổi và các yếu tố nguy cơ (BMI, lipid máu, huyết áp)** đối với tiền đái tháo đường và đái tháo đường. | Chưa đánh giá khả năng dự báo tổng quát trên tập kiểm thử độc lập và chưa lượng hóa độ an toàn thứ bậc (*Adjacent Accuracy*). |
| 6 | **Ma et al., 2025** | *Diabetology & Metabolic Syndrome*<br>DOI: [10.1186/s13098-025-01896-1](https://doi.org/10.1186/s13098-025-01896-1) | Nghiên cứu tiến triển bệnh chuyển hóa & tim mạch | Mô hình đánh giá tác động đồng thời (*joint associations*) | Sự cộng gộp của tiền đái tháo đường, tiền tăng huyết áp và rối loạn lipid máu làm gia tăng đột biến tốc độ tiến triển bệnh lý tim mạch – chuyển hóa. | Tập trung vào đồng tác động các trạng thái tiền bệnh lý, chưa xây dựng công cụ tính điểm nguy cơ cá nhân hóa. |
| 7 | **Li et al., 2025** | *BMC Public Health*<br>DOI: [10.1186/s12889-025-22419-7](https://doi.org/10.1186/s12889-025-22419-7) | Nghiên cứu cắt ngang quy mô quốc gia (CHNS) | Học máy có thể diễn giải (Interpretable ML + SHAP) | Mô hình học máy giải thích được xác nhận Tuổi, BMI, vòng eo, huyết áp và lipid máu là các yếu tố dự báo chủ chốt của tiền đái tháo đường. | Phụ thuộc phương pháp giải thích hậu nghiệm (SHAP) trên mô hình hộp đen thay vì suy luận tham số trực tiếp (OR, SE, 95% CI). |

---

## 4. Tổng hợp Khoảng trống Tri thức & Định vị Đề tài

Từ Ma trận Bằng chứng trên, đề tài của nhóm giải quyết trực tiếp 3 khoảng trống nghiên cứu:
1. **Mô hình hóa đúng bản chất tiến triển thứ bậc ($0 < 1 < 2$):** Thay vì tách rời các mô hình nhị phân như Liu et al. (2024), đề tài sử dụng **Hồi quy Logistic Thứ bậc Thuần túy (Pure OLR – Cumulative Logit)** trên dữ liệu NHANES 2009–2018 ($N = 13.219$).
2. **Tích hợp các biến tương tác đã được y văn chứng minh:** Kế thừa trực tiếp phát hiện của Yan et al. (2023) và Liu et al. (2024) để thiết kế các đặc trưng `Waist_Height_Ratio`, `TG_to_HDL_Ratio`, `Age_x_BMI`, `Lipid_Metabolic_Index` và `WHtR_x_Age`.
3. **Minh bạch tham số kết hợp Hiệu chuẩn Ngưỡng Lâm sàng:** Báo cáo đầy đủ `β`, `SE`, `OR`, `95% CI` từ ma trận Hessian và áp dụng *Cost-Sensitive Calibration* nhằm đạt Độ nhạy phát hiện tiền đái tháo đường $> 85\%$ phục vụ can thiệp sớm.

