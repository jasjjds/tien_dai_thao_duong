# NHẬT KÝ SỬ DỤNG PROMPT VỚI AI (PROMPT LOGS)

**Đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Công cụ AI sử dụng:** Antigravity (mô hình Gemini – Google DeepMind)  
**Liên kết khai báo:** [`docs/AI_USAGE_DECLARATION.md`](../docs/AI_USAGE_DECLARATION.md)  
**Nguyên tắc lưu trữ:** Ghi lại trung thực toàn bộ các nhóm prompt quan trọng đã sử dụng trong suốt vòng đời dự án, kèm **lý do sử dụng (Justification)** và **quá trình con người kiểm chứng / phản biện (Human Verification)**.

---

## Tổng hợp Chuỗi Prompt Chính Theo Giai đoạn

| Mã | Giai đoạn | Thời điểm | Công cụ | Tóm tắt nội dung Prompt | Trạng thái kiểm chứng |
| :---: | :--- | :---: | :---: | :--- | :---: |
| `P01` | Kiểm toán & Làm sạch dữ liệu | 05/11/2026 | Gemini | Khảo sát tệp raw `NHANES_2009_2018.csv` (49.693 × 515) và đề xuất kế hoạch làm sạch | Đã kiểm chứng trên dữ liệu thật |
| `P02` | Định nghĩa nhãn & OOP Cleaning | 05–06/11/2026 | Gemini | Gán nhãn 3 mức theo chuẩn ADA (FPG, HbA1c) và viết lớp OOP `data_cleaner.py` xuất `dataset.csv` | Đã chạy & đối chiếu 0 missing |
| `P03` | Lựa chọn & Xây dựng mô hình OLR | 07/11/2026 | Gemini | Tư vấn triển khai Ordinal Logistic Regression (OLR), tính `β`, `SE`, `OR`, `95% CI`, `p-value` bằng PyTorch | Đã chạy thực nghiệm `main.py` |
| `P04` | Phản biện phương pháp luận (OLR vs BLR) | 09/11/2026 | Gemini | Thử nghiệm nâng độ chính xác bằng MLP/Cascade 2 tầng $\rightarrow$ **Nhóm phản biện bác bỏ Cascade vì bản chất là 2 BLR** | **Con người bác bỏ & điều chỉnh** |
| `P05` | Hiệu chuẩn ngưỡng lâm sàng (Pure OLR) | 10/11/2026 | Gemini | Giữ 100% Pure OLR, áp dụng *Cost-Sensitive Calibration* đẩy Độ nhạy Tiền ĐTĐ > 85% phục vụ điều trị sớm | Đã kiểm chứng trên Test ($N=2.644$) |
| `P06` | Diễn giải thống kê & Sửa lỗi code | 10–12/11/2026 | Gemini | Sửa `KeyError` ở `predict_patient`, giải thích `Std.Err`, `z-score`, `OR`, `Adjacent Accuracy` và lập bảng 7 nhóm biến | Đã kiểm chứng chạy không lỗi |
| `P07` | Trực quan hóa Ma trận tương quan | 13/12/2026 | Gemini | Xây dựng module OOP `visualizer.py` vẽ `correlation_heatmap.png` (300 DPI) bằng `matplotlib` | Đã kiểm tra ảnh & hệ số Pearson |
| `P08` | Soạn thảo & Chỉnh sửa Báo cáo Word | 12–13/12/2026 | Gemini | Soạn Phần II, III, IV theo định dạng 2 cột, Equation OMML, footnotes; sửa lỗi hiển thị ký tự `∈`, bỏ tô nền, sửa Mục II.D | **Con người rà soát & sửa lỗi hiển thị** |
| `P09` | Kiểm chứng trích dẫn & Hoàn thiện `docs/` | 13/12/2026 | Gemini | Tra cứu xác minh DOI thực tế qua web search; hoàn thiện 8 biểu mẫu `docs/01`–`08`, `README.md`, `releases/v1.0/` | Đã xác minh 100% DOI hoạt động |

---

## Chi tiết từng Prompt & Giải thích Lý do Sử dụng (Justification)

### `P01` – Khảo sát dữ liệu thô & Đề xuất quy trình làm sạch
* **Prompt gốc:** *"Hiện tại, tôi đã có 1 file raw_data tên là 'NHANES_2009_2018.csv'. Bộ dữ liệu này hoàn toàn là dữ liệu thô, tôi tải từ NHANES về. Hiện tại, tôi cần dùng nó để train 1 mô hình hồi quy đa biến. Tuy nhiên, chúng ta không thể sử dụng thẳng bộ dữ liệu thô này mà sẽ cần phải làm sạch nó. Trước hết, hãy xem qua dataset đưa ra cách làm sạch cho tôi."*
* **Lý do sử dụng (Justification):** Tập dữ liệu thô NHANES có tới 515 cột và gần 50.000 bản ghi. Dùng AI chạy lệnh khảo sát nhanh cấu trúc, tỷ lệ khuyết và bất thường giúp tiết kiệm thời gian kiểm toán ban đầu và không bỏ sót đặc thù dữ liệu CDC.
* **Kiểm chứng của con người:** Nhóm đối chiếu lại tỷ lệ khuyết thiếu, xác nhận đúng 5 chu kỳ (2009–2018) và cơ chế *Fasting Subsample* theo tài liệu Codebook chính thức của CDC.

### `P02` – Gán nhãn chuẩn ADA & Xây dựng pipeline làm sạch hướng đối tượng (OOP)
* **Prompt gốc:** *"Vì đây là mô hình về đề tài tiền đái tháo đường, tôi cũng sẽ cần bạn chia ra thành bình thường, tiền đái tháo đường, đái tháo đường với các chỉ số (đường huyết lúc đói, HbA1c) lần lượt là (< 5.6 mmol/L, < 5.7%); (5.6 - 6.9 mmol/L, 5.7% - 6.4%) và (>= 7.0 mmol/L, >= 6.5%)... Tạo 1 script python theo hướng OOP để gọi trong main.py và xuất ra file dataset.csv."*
* **Lý do sử dụng (Justification):** Chuẩn hóa logic gán nhãn y khoa theo hướng dẫn ADA và đóng gói toàn bộ bước tiền xử lý (khử mã `7, 9, 77, 99`, đồng nhất `ALQ101`/`ALQ111`, điền khuyết phân tầng) thành lớp `NHANESDataCleaner` dễ tái lập.
* **Kiểm chứng của con người:** Chạy thực tế `data_cleaner.py`, kiểm tra kích thước `dataset.csv` ($13.219 \times 27$), xác nhận 0 giá trị khuyết thiếu và xác nhận không còn biến đường huyết (`LBDGLUSI`, `LBXGH`) trong $X$.

### `P03` – Tư vấn & Cài đặt mô hình Ordinal Logistic Regression (OLR)
* **Prompt gốc:** *"Tôi sẽ sử dụng Ordinal Logistic Regression để phân chia 3 nhóm bệnh. Hiện tại tôi chưa có quá nhiều ý tưởng về cái này. Hãy gợi ý cho tôi... Tôi muốn thêm 1 chỉ số xét nghiệm và dự đoán mối quan hệ với bệnh, ngoài ra dự đoán được bệnh đái tháo đường."*
* **Lý do sử dụng (Justification):** Do môi trường máy không có sẵn `statsmodels` và `scikit-learn`, nhóm nhờ AI cài đặt thuật toán Cumulative Logit tối ưu bằng L-BFGS trong PyTorch (đã có sẵn) và tính ma trận Hessian để suy luận `SE`, `z-score`, `p-value`, `OR`, `95% CI`.
* **Kiểm chứng của con người:** Chạy `main.py`, kiểm tra tính hội tụ của hàm mất mát và đối chiếu dấu/chiều hướng của các yếu tố nguy cơ kinh điển (`Age`, `BMI`, `HDL_Cholesterol`, `Family_History_Diabetes`).

### `P04` – Phản biện mô hình (Bác bỏ đề xuất Cascade 2 tầng của AI)
* **Prompt gốc:** *"Khi sử dụng giải pháp này [Kiến trúc Sàng lọc 2 tầng] thì giống như đang sử dụng 2 mô hình BLR thay vì dùng OLR... Tôi không muốn sử dụng BLR."*
* **Lý do sử dụng (Justification):** Trước đó AI đề xuất Kiến trúc Cascade 2 tầng để đẩy ROC-AUC lên >85%. Nhóm nhận ra phương án này vi phạm tính nhất quán phương pháp luận (trở thành 2 mô hình BLR tách rời thay vì 1 mô hình OLR duy nhất) nên yêu cầu loại bỏ.
* **Kiểm chứng của con người:** Đây là bước kiểm soát chất lượng quan trọng do con người quyết định, giữ đề tài trung thành 100% với **Pure OLR**.

### `P05` – Áp dụng Hiệu chuẩn Ngưỡng Lâm sàng (*Cost-Sensitive Calibration*) trên Pure OLR
* **Prompt gốc:** *"Nếu tôi vẫn muốn dùng mô hình OLR nhưng không để sai sót ảnh hưởng đến việc điều trị sớm tiền đái tháo đường... Hãy dùng giải pháp 1 [Hiệu chuẩn ngưỡng lâm sàng] thử đi. Tôi không muốn sử dụng BLR."*
* **Lý do sử dụng (Justification):** Tìm giải pháp toán học chuẩn y khoa để tăng Độ nhạy phát hiện tiền đái tháo đường mà vẫn giữ nguyên 1 bộ hệ số $\beta$ duy nhất của Pure OLR.
* **Kiểm chứng của con người:** Kiểm chứng độc lập trên tập Test ($N=2.644$): Độ nhạy Tiền ĐTĐ tăng từ 72,98% lên **85,10%**, tỷ lệ bỏ sót giảm còn **14,90%**, *Adjacent Accuracy* đạt **99,17%**, sai số cực đoan chỉ **0,83%**.

### `P06` – Sửa lỗi thực thi & Giải thích chuyên sâu các tham số thống kê
* **Prompt gốc:** *"KeyError: 'Điểm số nguy cơ tiềm ẩn (eta)' fix chỗ này cho tôi... Feature, Coef (Beta), Std.Err, z-score, p-value, Odds Ratio, 95% CI giải thích các tham số này... 3 chỉ số Độ nhạy sàng lọc, Độ an toàn lâm sàng, Tỷ lệ sai số cực đoan là gì."*
* **Lý do sử dụng (Justification):** Gỡ lỗi đồng bộ khóa từ điển giữa `ordinal_model.py` và `main.py`, đồng thời hệ thống hóa kiến thức giải thích bảng kết quả dịch tễ phục vụ thuyết trình và phản biện với giảng viên.
* **Kiểm chứng của con người:** Chạy lại `main.py` xác nhận thoát mã `0` (không lỗi) và kiểm tra lại công thức tính thủ công từ ma trận nhầm lẫn.
