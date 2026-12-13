# 08. TỔNG KẾT & BÀI HỌC KINH NGHIỆM (PROJECT REFLECTION TEMPLATE)

**Đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Nhóm thực hiện:** Đinh Quang Trung, Nguyễn Gia Bảo

---

## 1. Bài học Kinh nghiệm (Lessons Learned)

Trong suốt quá trình triển khai dự án từ dữ liệu thô NHANES đến báo cáo học thuật và mã nguồn đóng gói, nhóm đã đúc kết được 5 bài học kỹ thuật và phương pháp luận quan trọng:

1. **Làm sạch dữ liệu y sinh thực tế khó và quan trọng hơn nhiều so với chạy mô hình:**
   * Bộ dữ liệu thô NHANES (49.693 dòng × 515 cột) chứa hơn 400 cột khuyết trên 50%, cấu trúc *Fasting Subsample*, mã quy ước CDC (`7, 9, 77, 99`), lỗi định dạng byte string `b'...'` và biến đổi tên cột giữa các chu kỳ (`ALQ101` ở 2009–2016 chuyển thành `ALQ111` ở 2017–2018). Việc kiểm toán kỹ dữ liệu trước khi code giúp tránh sai lệch nghiêm trọng ngay từ đầu.
2. **Tuyệt đối cảnh giác với Rò rỉ dữ liệu (Data Leakage):**
   * Nếu vô tình giữ lại `LBDGLUSI`, `LBXGLU`, `LBXGH` hay các biến câu hỏi dùng thuốc đái tháo đường (`DIQ010/050/070`) trong tập $X$, mô hình có thể đạt độ chính xác giả tạo $>95\%$ nhưng hoàn toàn vô nghĩa ngoài thực tế sàng lọc. Việc tách rạch ròi biến định nghĩa nhãn $Y$ khỏi tập đặc trưng $X$ và chỉ tính tham số chuẩn hóa Z-score trên tập Train là nguyên tắc sống còn.
3. **Kiên định với đúng phương pháp luận (Pure OLR thay vì chạy theo con số bằng 2 mô hình BLR):**
   * Trong quá trình thử nghiệm, nhóm từng xây dựng Kiến trúc Sàng lọc 2 tầng (*Two-Stage Cascade*) đạt ROC-AUC Tầng 1 lên tới 85,54%. Tuy nhiên, qua phân tích phản biện, nhóm nhận ra kiến trúc này bản chất là ghép 2 mô hình hồi quy nhị phân (BLR) riêng rẽ, phá vỡ tính thống nhất của một mô hình thứ bậc duy nhất. Quay về **Pure OLR (Cumulative Logit)** kết hợp **Hiệu chuẩn Ngưỡng Lâm sàng (*Cost-Sensitive Calibration*)** vừa giữ trọn bản chất khoa học, vừa đạt Độ nhạy phát hiện Tiền ĐTĐ **85,10%** và Độ an toàn lâm sàng **99,17%**.
4. **Đánh giá mô hình y tế không thể chỉ nhìn vào một con số Accuracy duy nhất:**
   * Với bài toán 3 lớp thứ bậc không dùng đường huyết đầu vào, vùng chồng lấn sinh học quanh mốc $\text{HbA1c} = 5,6\%\text{–}5,7\%$ tạo ra trần tự nhiên cho Exact Accuracy (~56–59%). Việc đánh giá đa chiều bằng *Sensitivity*, *Miss Rate*, *Adjacent Accuracy*, *Extreme Error Rate*, *Odds Ratio* và *95% CI* mới phản ánh đúng giá trị lâm sàng của mô hình.
5. **Nhận diện và diễn giải đúng hiện tượng Đa cộng tuyến (Multicollinearity):**
   * Khi đưa đồng thời cả 30 biến (trong đó `BMI`, `Waist_Circumference`, `WHtR` tương quan $r = 0,9$; `Triglycerides` và `TG_to_HDL_Ratio` tương quan $r = 0,9$), một số biến bị tăng `SE` hoặc đổi dấu hệ số $\beta$. Trực quan hóa bằng **Ma trận tương quan** kết hợp đối chiếu với mô hình rút gọn giúp giải thích hiện tượng này một cách minh bạch và khoa học.

---

## 2. Hướng Phát triển Tiếp theo (Future Work)

1. **Hiệu chuẩn và Kiểm chứng ngoài (External Validation) trên quần thể Việt Nam:** Thu thập dữ liệu khám sức khỏe định kỳ ẩn danh tại các bệnh viện tuyến cơ sở Việt Nam để đánh giá lại độ khái quát hóa và hiệu chuẩn lại hai ngưỡng cắt $\alpha_1, \alpha_2$ phù hợp với đặc điểm nhân trắc người Châu Á.
2. **Xử lý đa cộng tuyến & Mở rộng mô hình *Partial Proportional Odds*:** Kiểm định chính thức giả định tỷ lệ chênh song song (Brant Test) cho từng biến, kết hợp chọn lọc đặc trưng theo VIF (Variance Inflation Factor) hoặc áp dụng mô hình *Partial Proportional Odds* cho các biến có tác động khác biệt giữa ngưỡng Tiền ĐTĐ và ngưỡng ĐTĐ.
3. **Bổ sung Bootstrap 95% CI cho các chỉ số dự báo & Đường cong hiệu chuẩn (Calibration Curve):** Kết hợp phương pháp Bootstrap ($B = 500\text{–}1000$ lần tái lấy mẫu) để ước lượng khoảng tin cậy 95% cho cả Độ nhạy, Độ đặc hiệu và *Adjacent Accuracy* trên tập kiểm thử.
4. **Tích hợp thêm chỉ số sinh học không xâm lấn / thường quy mới:** Khảo sát thêm các chỉ số như men gan (ALT, AST, GGT), Acid Uric huyết thanh, chỉ số TyG hoặc dữ liệu nhịp tim liên tục từ thiết bị đeo (wearables) để nâng cao độ phân biệt ở vùng ranh giới Bình thường – Tiền đái tháo đường.
5. **Đóng gói ứng dụng hỗ trợ sàng lọc trực quan:** Xây dựng giao diện web/ứng dụng nhẹ (Streamlit/FastAPI) tích hợp trực tiếp lớp `PureOrdinalLogisticRegression` đã huấn luyện để bác sĩ hoặc người dân nhập thông số và nhận ngay xác suất 3 giai đoạn bệnh cùng khuyến nghị theo dõi định kỳ.

