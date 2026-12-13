# 07. ĐÁNH GIÁ ĐẠO ĐỨC NGHIÊN CỨU (ETHICAL REVIEW TEMPLATE)

**Đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Chuẩn tham chiếu đạo đức:** Tuyên ngôn Helsinki, HIPAA Safe Harbor, GDPR (Nguyên tắc tối thiểu hóa dữ liệu), Khung đạo đức AI y tế của WHO (2021)

---

## 1. Quyền Riêng tư & Bảo mật Dữ liệu (Privacy & Data Governance)

* **Nguồn dữ liệu ẩn danh công khai:** Nghiên cứu sử dụng hoàn toàn dữ liệu công khai thứ cấp từ chương trình **NHANES (2009–2018)** do NCHS/CDC Hoa Kỳ phát hành. Quy trình thu thập gốc đã được Hội đồng Đạo đức Nghiên cứu của NCHS (NCHS Research Ethics Review Board – ERB) phê duyệt và có sự đồng thuận tham gia (informed consent) của toàn bộ đối tượng.
* **Loại bỏ thông tin định danh cá nhân (PII/PHI):**
  * Dữ liệu hoàn toàn không chứa họ tên, số định danh cá nhân, địa chỉ, số điện thoại, ngày sinh chi tiết hay thông tin sinh trắc học nhận dạng.
  * Mã `SEQN` chỉ là khóa nối giả định danh giữa các bảng dữ liệu; các cá nhân trên 80 tuổi đã được gộp trần về mốc `80` nhằm chống tái định danh.
* **Bảo mật kho lưu trữ mã nguồn:** Không lưu trữ bất kỳ khóa API, mật khẩu, thông tin bệnh nhân thực tế hay dữ liệu chưa ẩn danh nào trong kho lưu trữ GitHub.

---

## 2. Công bằng Y tế & Kiểm soát Thiên kiến (Fairness & Bias Assessment)

Mô hình y sinh có thể vô tình tạo ra bất công y tế nếu hoạt động kém trên một số phân nhóm nhân khẩu học. Nghiên cứu nhận diện và phân tích 4 trục thiên kiến chính:

| Phân nhóm nhạy cảm | Nguy cơ thiên kiến tiềm ẩn trong dữ liệu NHANES | Biện pháp kiểm soát & Khuyến nghị công bằng |
| :--- | :--- | :--- |
| **Giới tính (`Gender`)** | Kết quả OLR cho thấy nam giới có $\text{OR} = 1,439$ ($p < 0,001$); phụ nữ mang thai (`RIDEXPRG == 1`) đã bị loại trừ do tiêu chuẩn đái tháo đường thai kỳ khác biệt. | Ghi rõ phạm vi áp dụng **không dùng cho phụ nữ mang thai**; khuyến nghị theo dõi riêng độ nhạy của cả hai giới khi triển khai thực tế để tránh bỏ sót nhóm nữ có nguy cơ. |
| **Độ tuổi (`Age`)** | Tuổi có tác động rất mạnh ($\text{OR} = 1,883$, `Age_x_BMI` $\text{OR} = 1,669$). Nhóm người trẻ ($18\text{–}35$ tuổi) có tỷ lệ mắc thấp hơn nên dễ bị chấm điểm $\eta$ thấp và bỏ sót nếu mắc tiền đái tháo đường sớm. | Việc hạ ngưỡng cắt $\alpha_1$ (*Cost-Sensitive Calibration*) giúp tăng cơ hội phát hiện sớm các trường hợp béo phì/rối loạn mỡ máu ở người trẻ tuổi. |
| **Chủng tộc & Dân tộc (`Race_Ethnicity`)** | NHANES lấy mẫu trên dân số Hoa Kỳ (gồm Mexican American, Other Hispanic, Non-Hispanic White, Non-Hispanic Black, Other); biến `Race_Ethnicity` có $\text{OR} = 1,103$ ($p < 0,001$). Đặc biệt, nhóm người Châu Á có xu hướng kháng insulin ở mức BMI thấp hơn người Da trắng. | **Cảnh báo chuyển giao quần thể:** Không áp dụng trực tiếp ngưỡng cắt của dữ liệu Hoa Kỳ sang quần thể Việt Nam/Châu Á mà chưa thực hiện bước hiệu chuẩn lại (*re-calibration*) trên dữ liệu bệnh viện địa phương. |
| **Địa vị kinh tế – Học vấn (`PIR`, `Education_Level`)** | `PIR` có tỷ lệ khuyết 9,9% (nguy cơ MNAR); học vấn thấp liên quan đến nguy cơ bệnh cao hơn (`Education_Level` có $\text{OR} = 0,859 < 1$). | Sử dụng điền khuyết phân tầng theo nhóm tuổi × giới tính thay vì loại bỏ mẫu (tránh loại bỏ nhóm thu nhập thấp khỏi tập huấn luyện, gây thiên kiến chọn mẫu). |

---

## 3. An toàn Triển khai & Giám sát Con người (Safety & Deployment Risks)

* **Vai trò pháp lý & lâm sàng (CDSS – Clinical Decision Support System):**
  * Mô hình OLR trong nghiên cứu này được xác định nghiêm ngặt là **công cụ hỗ trợ sàng lọc nguy cơ ban đầu (Decision Support Tool)**, **TUYỆT ĐỐI KHÔNG** phải thiết bị chẩn đoán y khoa tự động và **KHÔNG** thay thế xét nghiệm máu tiêu chuẩn vàng (FPG, HbA1c, OGTT) hay phán đoán của bác sĩ chuyên khoa Nội tiết.
* **Cơ chế Con người trong vòng lặp (*Human-in-the-loop*):**
  * Mọi cảnh báo "Tiền đái tháo đường" hoặc "Đái tháo đường" từ mô hình đều phải được bác sĩ/nhân viên y tế rà soát kèm bối cảnh lâm sàng và chỉ định xét nghiệm đường huyết khẳng định trước khi đưa ra bất kỳ quyết định kê đơn hay can thiệp điều trị nào.
* **Quản trị rủi ro tâm lý từ Dương tính giả (FP):**
  * Do ưu tiên độ nhạy cao ($85,10\%\text{–}89,52\%$), mô hình chấp nhận một tỷ lệ cảnh báo nhầm ở nhóm Bình thường. Giao diện truyền đạt kết quả cần sử dụng ngôn ngữ tư vấn thận trọng (*"Khuyến nghị kiểm tra đường huyết định kỳ"* thay vì khẳng định *"Mắc bệnh"*), tránh gây hoang mang tâm lý không cần thiết cho người dân.

