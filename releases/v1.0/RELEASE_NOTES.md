# Release v1.0.0 – Phân tích Hồi quy Logistic Thứ bậc (Pure OLR) cho Tiền Đái tháo đường

**Phiên bản:** `v1.0.0`  
**Ngày phát hành:** 13/12/2026  
**Nhóm thực hiện:** Đinh Quang Trung, Nguyễn Gia Bảo – Trường Điện – Điện tử, Đại học Bách khoa Hà Nội  
**Bộ dữ liệu:** NHANES 2009–2018 ($N = 13.219$ mẫu sạch, 30 đặc trưng lâm sàng, chuẩn phân loại ADA)

---

## 1. Thành phần đóng gói trong `releases/v1.0/`

* `src/` – Mã nguồn Python OOP đóng băng:
  * `data_cleaner.py`: Lớp `NHANESDataCleaner` (lọc quần thể $\ge 18$ tuổi, loại mang thai, gán nhãn chuẩn ADA, chống Data Leakage, khử mã CDC, xử lý ngoại lai, điền khuyết phân tầng).
  * `ordinal_model.py`: Lớp `PureOrdinalLogisticRegression` (Cumulative Logit tối ưu bằng L-BFGS, tính ma trận Hessian xuất `SE`, `z-score`, `p-value`, `OR`, `95% CI`, và *Cost-Sensitive Calibration*).
  * `visualizer.py`: Lớp `CorrelationVisualizer` (vẽ và xuất biểu đồ ma trận tương quan 300 DPI bằng `matplotlib`).
  * `main.py`: Kịch bản thực thi toàn bộ pipeline đầu–cuối với hạt giống cố định `random_state = 42`.
  * `requirements.txt`: Danh sách phiên bản thư viện cố định.
* `PPTK_OLR_Prediabetes_v1.0.0.zip`: Gói lưu trữ hoàn chỉnh (mã nguồn đóng băng + `dataset.csv` + biểu đồ `correlation_heatmap.png` + 8 biểu mẫu `docs/` + báo cáo cuối kỳ `.pdf`) sẵn sàng đính kèm lên **GitHub Releases (`v1.0.0`)**.

---

## 2. Kết quả kiểm chứng trên bản đóng băng (`random_state = 42`, $N_{\text{test}} = 2.644$)

* **Độ nhạy phát hiện Tiền đái tháo đường:** `85,10%` *(tỷ lệ bỏ sót giảm còn `14,90%`)*
* **Độ nhạy sàng lọc chung người có nguy cơ:** `89,52%`
* **Độ an toàn lâm sàng (*Adjacent Accuracy*):** `99,17%`
* **Tỷ lệ sai số cực đoan ($\|Y - \hat{Y}\| = 2$):** `0,83%`

---

## 3. Hướng dẫn tái lập nhanh từ gói phát hành

```bash
pip install -r src/requirements.txt
python src/main.py
```

---

## 4. Mã kiểm tra toàn vẹn (SHA-256 Checksums)

| Tệp nguồn đóng băng | SHA-256 |
| :--- | :--- |
| `src/data_cleaner.py` | `ABBE76917B17F238B781F77A00A8BE567733049FC8F42A7502A0323456F7BB2D` |
| `src/ordinal_model.py` | `AA643DD603567E1798282D70676CE8422E22BF009C5B5BC36AC7EF1B8ABD4883` |
| `src/visualizer.py` | `CE57C0B1E2AA5ADBF3F60CBE85999944FB7D7EE4815B3A390AEDDF84D23FE5CC` |
| `src/main.py` | `23CED2CA35C13DC9201C7081AB1F68E97A36167B44A8D5267CD36471B64DC175` |
| `src/requirements.txt` | `7AB751B23466FBEC5225A17756663F6080E4102AAD65D230510FCA226D3DB21F` |
