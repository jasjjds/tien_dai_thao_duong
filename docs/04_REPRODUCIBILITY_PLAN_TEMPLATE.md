# 04. KẾ HOẠCH ĐẢM BẢO TÍNH TÁI LẬP (REPRODUCIBILITY PLAN & DATA DICTIONARY)

**Đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Ngôn ngữ & Môi trường thực thi:** Python `3.12.0` (`numpy`, `pandas`, `torch`, `matplotlib`)  
**Hạt giống ngẫu nhiên cố định (Random Seed):** `random_state = 42` (`np.random.seed(42)`, `torch.manual_seed(42)`)

---

## 1. Quản lý Kho lưu trữ, Phiên bản & Môi trường (Repository & Environment)

### 1.1. Kiến trúc thư mục chuẩn (7 thư mục + Mã nguồn OOP)
```text
PPTK/
├── docs/                  # 8 biểu mẫu chuẩn (01–08) & AI_USAGE_DECLARATION.md
├── dataset/ (hoặc data/)  # Dữ liệu thô NHANES_2009_2018.csv & dữ liệu sạch dataset.csv
├── notebooks/             # Notebook phân tích (nếu mở rộng chạy tương tác)
├── prompts/               # Lịch sử prompt sử dụng với AI kèm giải thích (justification)
├── claims/                # Sổ đăng ký tuyên bố khoa học (Claim Register)
├── reports/               # Báo cáo tổng kết cuối kỳ (.pdf / .docx) & biểu đồ
├── releases/              # Gói phát hành đóng băng (v1.0.0)
├── data_cleaner.py        # Module OOP làm sạch dữ liệu (NHANESDataCleaner)
├── ordinal_model.py       # Module OOP mô hình Pure OLR (PureOrdinalLogisticRegression)
├── visualizer.py          # Module OOP trực quan hóa ma trận tương quan (CorrelationVisualizer)
├── main.py                # Script thực thi toàn bộ pipeline đầu-cuối (End-to-End)
├── requirements.txt       # Danh sách phiên bản thư viện cố định
└── README.md              # Tài liệu tổng quan dự án (đủ 5 mục chuẩn)
```

### 1.2. Quy ước Git & Quản lý nhánh
* **Nhánh chính (`main`):** Chỉ lưu mã nguồn và tài liệu đã kiểm thử thành công; không push trực tiếp lên `main`, mọi cập nhật thông qua **Pull Request (PR)** được thành viên còn lại review.
* **Quy ước đặt tên nhánh:** `feat/<ten-tinh-nang>` (ví dụ `feat/olr-calibration`), `docs/<ten-tai-lieu>` (ví dụ `docs/sap-and-audit`), `fix/<ten-loi>`.
* **Quy ước Commit (Conventional Commits):** `feat:`, `fix:`, `docs:`, `refactor:`, `data:`.
* **Phát hành (Release):** Gắn thẻ phiên bản chính thức `v1.0.0` tại mốc nộp cuối kỳ trên GitHub Releases.

### 1.3. Môi trường phần mềm & Phiên bản thư viện
Toàn bộ thí nghiệm được kiểm chứng trên môi trường **Python 3.12.0** (Windows) với các gói thư viện lõi:
* `numpy == 2.5.2`
* `pandas == 3.0.6`
* `torch == 2.13.0`
* `matplotlib == 3.11.2`

*(Không yêu cầu cài đặt `statsmodels` hay `scikit-learn` bên ngoài, giúp quá trình tái lập trên máy sạch gọn nhẹ và tránh xung đột phụ thuộc.)*

---

## 2. Siêu dữ liệu & Từ điển Dữ liệu (Metadata & Data Dictionary)

Từ điển dữ liệu dưới đây khớp **chính xác 100%** với tên cột trong [`dataset/dataset.csv`](../dataset/dataset.csv) (27 cột) và 5 biến tương tác được sinh trong [`main.py`](../main.py) (tổng cộng 30 biến đầu vào + 1 biến định danh + 1 biến mục tiêu):

| STT | Tên biến (Exact Column Name) | Nguồn (File) | Mô tả ý nghĩa y sinh | Kiểu dữ liệu | Đơn vị đo lường | Khoảng giá trị hợp lệ |
| :---: | :--- | :---: | :--- | :---: | :---: | :---: |
| 0 | `SEQN` | `dataset.csv` | Mã định danh ẩn danh của đối tượng tham gia NHANES | Nominal (ID) | Không có | Số nguyên dương (51645 – 102956) |
| **Y** | **`Diabetes_Status`** | **`dataset.csv`** | **Biến mục tiêu phân loại 3 mức đường huyết theo chuẩn ADA** | **Ordinal** | **Mã phân lớp** | **`0`: Bình thường; `1`: Tiền ĐTĐ; `2`: ĐTĐ** |
| 1 | `Age` | `dataset.csv` | Tuổi của người tham gia (gộp trần ở 80 tuổi) | Continuous | Năm | 18,0 – 80,0 |
| 2 | `Gender` | `dataset.csv` | Giới tính sinh học | Binary (Nominal) | Mã hóa | `0`: Nữ; `1`: Nam |
| 3 | `Race_Ethnicity` | `dataset.csv` | Nhóm chủng tộc theo phân loại NHANES | Nominal | Mã hóa | `1`: Mex-Am; `2`: Hispanic khác; `3`: Da trắng; `4`: Da đen; `5`: Khác |
| 4 | `Education_Level` | `dataset.csv` | Trình độ học vấn người trưởng thành | Ordinal | Thang 1–5 | `1`: < Lớp 9 → `5`: Tốt nghiệp đại học |
| 5 | `PIR` | `dataset.csv` | Tỷ lệ thu nhập hộ gia đình trên ngưỡng nghèo | Continuous | Tỷ số | 0,0 – 5,0 |
| 6 | `Weight` | `dataset.csv` | Cân nặng cơ thể đo tại phòng khám MEC | Continuous | kg | > 25,0 |
| 7 | `Height` | `dataset.csv` | Chiều cao đứng đo tại phòng khám MEC | Continuous | cm | > 120,0 |
| 8 | `BMI` | `dataset.csv` | Chỉ số khối cơ thể ($\text{Cân nặng} / \text{Chiều cao}^2$) | Continuous | $\text{kg/m}^2$ | 13,0 – 85,0 |
| 9 | `Waist_Circumference` | `dataset.csv` | Chu vi vòng eo phản ánh mỡ bụng | Continuous | cm | 55,0 – 180,0 |
| 10 | `Waist_Height_Ratio` | `dataset.csv` | Tỷ lệ Vòng eo / Chiều cao (`WHtR`) – chỉ số mỡ nội tạng | Continuous | Tỷ số | 0,30 – 1,10 |
| 11 | `Systolic_BP` | `dataset.csv` | Huyết áp tâm thu trung bình lần đo 2 và 3 | Continuous | mmHg | 70,0 – 250,0 |
| 12 | `Diastolic_BP` | `dataset.csv` | Huyết áp tâm trương trung bình lần đo 2 và 3 | Continuous | mmHg | 30,0 – 150,0 |
| 13 | `Pulse_Rate` | `dataset.csv` | Nhịp tim/mạch lúc nghỉ trong 60 giây | Continuous | Nhịp/phút | 35,0 – 160,0 |
| 14 | `HDL_Cholesterol` | `dataset.csv` | Cholesterol HDL "tốt" trong huyết thanh | Continuous | mg/dL | 10,0 – 200,0 |
| 15 | `Triglycerides` | `dataset.csv` | Nồng độ Triglyceride lúc đói trong máu | Continuous | mg/dL | 15,0 – 3.000,0 |
| 16 | `LDL_Cholesterol` | `dataset.csv` | Cholesterol LDL "xấu" tính theo công thức Friedewald | Continuous | mg/dL | 15,0 – 400,0 |
| 17 | `TG_to_HDL_Ratio` | `dataset.csv` | Tỷ số Triglyceride / HDL-C (chỉ dấu kháng insulin) | Continuous | Tỷ số | > 0,1 |
| 18 | `Smoking_Status` | `dataset.csv` | Tình trạng hút thuốc lá | Ordinal / Nominal | Mã hóa | `0`: Chưa từng; `1`: Đã cai; `2`: Đang hút |
| 19 | `Alcohol_Per_Day` | `dataset.csv` | Số ly đồ uống có cồn trung bình vào ngày uống | Continuous | Ly/ngày | 0,0 – 30,0 |
| 20 | `Sedentary_Minutes` | `dataset.csv` | Thời gian ngồi tĩnh tại trung bình mỗi ngày | Continuous | Phút/ngày | 0,0 – 1.440,0 |
| 21 | `Physical_Activity` | `dataset.csv` | Tham gia hoạt động thể lực cường độ vừa/nặng | Binary | Mã hóa | `0`: Không; `1`: Có |
| 22 | `Family_History_Diabetes` | `dataset.csv` | Tiền sử gia đình ruột thịt mắc đái tháo đường | Binary | Mã hóa | `0`: Không; `1`: Có |
| 23 | `High_BP_History` | `dataset.csv` | Tiền sử bác sĩ chẩn đoán tăng huyết áp (`BPQ020`) | Binary | Mã hóa | `0`: Không; `1`: Có |
| 24 | `High_Cholesterol_History` | `dataset.csv` | Tiền sử bác sĩ chẩn đoán mỡ máu cao (`BPQ080`) | Binary | Mã hóa | `0`: Không; `1`: Có |
| 25 | `Overweight_History` | `dataset.csv` | Tiền sử bác sĩ cảnh báo thừa cân (`MCQ080`) | Binary | Mã hóa | `0`: Không; `1`: Có |
| 26 | `Age_x_BMI` | `main.py` | Tương tác Tuổi $\times$ BMI / 100 | Continuous | Chỉ số | > 0 |
| 27 | `MAP` | `main.py` | Huyết áp động mạch trung bình $= (\text{Sys} + 2\cdot\text{Dia})/3$ | Continuous | mmHg | 50,0 – 180,0 |
| 28 | `Pulse_Pressure` | `main.py` | Áp lực mạch $= \text{Systolic\_BP} - \text{Diastolic\_BP}$ | Continuous | mmHg | > 0 |
| 29 | `Lipid_Metabolic_Index` | `main.py` | Chỉ số rủi ro chuyển hóa lipid $= (\text{TG} \times \text{BMI})/\text{HDL}$ | Continuous | Chỉ số | > 0 |
| 30 | `WHtR_x_Age` | `main.py` | Tương tác tỷ lệ Vòng eo/Chiều cao $\times$ Tuổi | Continuous | Chỉ số | > 0 |

---

## 3. Hướng dẫn Thực thi Tái lập Toàn bộ Pipeline (Execution Pipeline)

Toàn bộ kết quả trong báo cáo (từ làm sạch dữ liệu thô, vẽ ma trận tương quan, ước lượng bảng hệ số $\beta$, `SE`, `OR`, `95% CI`, `p-value` đến đánh giá hiệu năng trên tập Test) có thể được tái lập **100% xác định (deterministic)** chỉ bằng 2 bước câu lệnh:

### Bước 1: Cài đặt môi trường
```bash
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Bước 2: Thực thi pipeline làm sạch & huấn luyện
1. **Chạy lại bước làm sạch từ dữ liệu thô (tùy chọn nếu đã có `dataset/dataset.csv`):**
   ```bash
   python data_cleaner.py
   ```
   *Đầu ra:* `dataset/dataset.csv` (13.219 dòng × 27 cột, 0 giá trị khuyết).

2. **Chạy toàn bộ quy trình trực quan hóa, huấn luyện Pure OLR, hiệu chuẩn ngưỡng và kiểm thử:**
   ```bash
   python main.py
   ```
   *Đầu ra xác định (`random_state = 42`):*
   * Biểu đồ ma trận tương quan `correlation_heatmap.png` (300 DPI).
   * Bảng phân tích dịch tễ học 30 đặc trưng (`Beta`, `Std.Err`, `z-score`, `p-value`, `Odds Ratio`, `95% CI`).
   * Kết quả đánh giá trên tập Test ($N = 2.644$): Độ nhạy Tiền ĐTĐ = **85,10%**, Tỷ lệ bỏ sót = **14,90%**, Độ nhạy sàng lọc chung = **89,52%**, Adjacent Accuracy = **99,17%**, Tỷ lệ sai số cực đoan = **0,83%**.

