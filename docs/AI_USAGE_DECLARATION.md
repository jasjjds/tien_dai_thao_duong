# TUYÊN BỐ SỬ DỤNG TRÍ TUỆ NHÂN TẠO (AI USAGE DECLARATION)

**Đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Nhóm thực hiện:** Đinh Quang Trung, Nguyễn Gia Bảo – Trường Điện – Điện tử, Đại học Bách khoa Hà Nội  
**Nhật ký Prompt chi tiết:** [`prompts/PROMPT_LOGS.md`](../prompts/PROMPT_LOGS.md)

---

## 1. Danh mục Công cụ AI đã Sử dụng

| Công cụ AI | Phiên bản / Nền tảng | Mục đích sử dụng chính | Mức độ tham gia |
| :--- | :--- | :--- | :--- |
| **Antigravity (Gemini)** | Google DeepMind | Khảo sát dữ liệu thô, gợi ý cấu trúc code OOP (`data_cleaner.py`, `ordinal_model.py`, `visualizer.py`), giải thích khái niệm thống kê, hỗ trợ định dạng báo cáo Word/Markdown và đối chiếu mã DOI tài liệu. | Trợ lý kỹ thuật & biên tập (không tự động quyết định phương pháp luận) |

---

## 2. Quy trình Kiểm chứng của Con người (Human Verification)

Nhóm cam kết **100% đầu ra từ AI đều được thành viên trong nhóm kiểm tra, chạy thử và xác minh độc lập** trước khi đưa vào sản phẩm cuối cùng:
1. **Kiểm chứng mã nguồn & số liệu:** Toàn bộ kết quả thống kê (`β`, `SE`, `z-score`, `p-value`, `OR`, `95% CI`, ma trận nhầm lẫn và các chỉ số độ nhạy) đều được sinh trực tiếp từ việc thực thi thực tế `data_cleaner.py` và `main.py` trên dữ liệu thật `NHANES_2009_2018.csv` với hạt giống cố định `random_state = 42`.
2. **Kiểm chứng tài liệu tham khảo (Chống ảo giác AI):** Toàn bộ các bài báo đưa vào Ma trận Bằng chứng (`docs/03_LITERATURE_REVIEW_TEMPLATE.md`) đều được kiểm tra tên tác giả, năm, tạp chí và **mã DOI thực tế** trên PubMed/NCBI, BMC/Springer và *Diabetes Care*.
3. **Kiểm chứng trình bày & nội dung báo cáo:** Nhóm trực tiếp mở, đọc từng trang bản Word/PDF báo cáo để rà soát lỗi thuật ngữ, lỗi công thức toán, lỗi chia cột và tự tay hoàn thiện các chỉnh sửa cuối cùng.

---

## 3. Các Hạn chế & Sai sót của AI mà Nhóm đã Phát hiện và Khắc phục

Việc giám sát chặt chẽ đã giúp nhóm phát hiện và loại bỏ kịp thời nhiều sai sót thực tế do AI tạo ra:

| STT | Hạn chế / Sai sót của AI phát hiện | Cách nhóm xử lý & khắc phục |
| :---: | :--- | :--- |
| 1 | **Đề xuất sai phương pháp luận:** AI từng đề xuất Kiến trúc Sàng lọc 2 tầng (*Two-Stage Cascade*) để tăng chỉ số ROC-AUC lên >85%, nhưng thực chất là ghép 2 mô hình BLR thay vì 1 mô hình OLR. | Nhóm phát hiện, **bác bỏ hoàn toàn mô hình Cascade BLR** và yêu cầu quay về **Pure OLR** kết hợp hiệu chuẩn ngưỡng lâm sàng (*Cost-Sensitive Calibration*). |
| 2 | **Lỗi đặt kết quả vào phần Phương pháp:** Khi soạn Mục II.D (*Đánh giá hiệu suất*), AI chèn trước các số liệu kết quả (`85,10%`, `99,17%`, tên biến kết quả) vào phần phương pháp luận. | Nhóm yêu cầu tách bạch rõ ràng: Phần II.D chỉ giải thích ý nghĩa công thức, toàn bộ con số kết quả chuyển về Phần III. |
| 3 | **Lỗi hiển thị kỹ thuật trong tệp Word:** Xuất hiện lỗi khóa từ điển `KeyError` trong `main.py`; ký tự toán `∈` hiển thị lỗi font thành ký tự Ả Rập `ف`; cờ `footnoteLayoutLikeWW8` khiến cột phải tràn ngang chú thích; tên biến dài có dấu `_` gây giãn khoảng cách chữ khi căn đều 2 bên. | Nhóm trực tiếp kiểm tra từng ảnh chụp màn hình, chỉ rõ từng lỗi để sửa đồng bộ (`OMML Equations`, `Zero-Width Space`, `compatibilityMode=15`) và tự rà soát lại toàn bộ bản PDF cuối cùng. |

---

## 4. Cam kết Trung thực Khoa học

Chúng tôi cam kết:
* Không sử dụng AI để bịa đặt dữ liệu, ngụy tạo kết quả thực nghiệm hay tạo trích dẫn giả (*hallucinated citations*).
* Chịu hoàn toàn trách nhiệm học thuật về tính chính xác của toàn bộ mã nguồn, số liệu phân tích và kết luận khoa học trình bày trong dự án.

