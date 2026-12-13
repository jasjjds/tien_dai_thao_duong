# 02. KIỂM TOÁN DỮ LIỆU (DATA AUDIT TEMPLATE)

**Đề tài:** Phân tích hồi quy về các yếu tố nguy cơ giai đoạn tiền đái tháo đường  
**Bộ dữ liệu chính:** NHANES (2009–2018) – Khảo sát Kiểm tra Sức khỏe và Dinh dưỡng Quốc gia Hoa Kỳ  
**Script kiểm toán & làm sạch:** [`data_cleaner.py`](../data_cleaner.py) (Lớp `NHANESDataCleaner`)

---

## 1. Danh mục Dữ liệu (Dataset Inventory)

Toàn bộ dữ liệu thô được tải trực tiếp từ 5 chu kỳ khảo sát liên tiếp của CDC/NCHS (mỗi chu kỳ gồm 13 tệp định dạng `.xpt` thuộc 4 phân hệ: `DEMO`, `BMX`, `BPX`, `GHB`, `GLU`, `HDL`, `TRIGLY`, `ALQ`, `BPQ`, `DIQ`, `MCQ`, `PAQ`, `SMQ`), sau đó hợp nhất theo khóa `SEQN` thành các tệp CSV theo chu kỳ, gộp thành tệp tổng hợp thô và cuối cùng làm sạch thành tập phân tích chuẩn:

| STT | Tên tệp dữ liệu | Đường dẫn tương đối | Định dạng | Dung lượng | Số bản ghi ($N$) | Số biến ($p$) | Vai trò trong quy trình |
| :---: | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| 1 | `NHANES_2009_2010.csv` | `dataset/NHANES_2009_2010.csv` | CSV (UTF-8) | 7,11 MB | 10.537 | — | Dữ liệu gộp chu kỳ 2009–2010 (Cycle F) |
| 2 | `NHANES_2011_2012.csv` | `dataset/NHANES_2011_2012.csv` | CSV (UTF-8) | 7,57 MB | 9.756 | — | Dữ liệu gộp chu kỳ 2011–2012 (Cycle G) |
| 3 | `NHANES_2013_2014.csv` | `dataset/NHANES_2013_2014.csv` | CSV (UTF-8) | 8,70 MB | 10.175 | — | Dữ liệu gộp chu kỳ 2013–2014 (Cycle H) |
| 4 | `NHANES_2015_2016.csv` | `dataset/NHANES_2015_2016.csv` | CSV (UTF-8) | 8,36 MB | 9.971 | — | Dữ liệu gộp chu kỳ 2015–2016 (Cycle I) |
| 5 | `NHANES_2017_2018.csv` | `dataset/NHANES_2017_2018.csv` | CSV (UTF-8) | 6,87 MB | 9.254 | — | Dữ liệu gộp chu kỳ 2017–2018 (Cycle J) |
| 6 | **`NHANES_2009_2018.csv`** | `dataset/NHANES_2009_2018.csv` | CSV (UTF-8) | **47,14 MB** | **49.693** | **515** | **Tập dữ liệu thô tổng hợp 5 chu kỳ (512 cột `float64`, 3 cột `str`)** |
| 7 | **`dataset.csv`** | `dataset/dataset.csv` | CSV (UTF-8) | **1,62 MB** | **13.219** | **27** | **Tập dữ liệu sạch sau lọc quần thể & tiền xử lý (`SEQN` + 25 đặc trưng gốc + `Diabetes_Status`)** |

*(Lưu ý: Trong bước thực thi [`main.py`](../main.py), 5 biến tương tác sinh lý bậc cao gồm `Age_x_BMI`, `MAP`, `Pulse_Pressure`, `Lipid_Metabolic_Index`, `WHtR_x_Age` được tính tự động từ `dataset.csv`, tạo thành bộ **30 đặc trưng đầu vào** hoàn chỉnh.)*

---

## 2. Nguồn gốc, Cấp phép & Ẩn danh hóa (Provenance, Licensing & Privacy)

* **Nguồn gốc dữ liệu (Provenance):**
  * Cơ quan thu thập: Trung tâm Thống kê Y tế Quốc gia (**NCHS** – National Center for Health Statistics), trực thuộc Trung tâm Kiểm soát và Phòng ngừa Dịch bệnh Hoa Kỳ (**CDC**).
  * Cổng truy xuất chính thức: `https://wwwn.cdc.gov/nchs/nhanes/` (Continuous NHANES, chu kỳ F, G, H, I, J).
  * Phương pháp thu thập: Thiết kế lấy mẫu phân tầng nhiều giai đoạn đại diện cho dân số dân sự không sống trong viện dưỡng lão/cơ sở giam giữ tại Hoa Kỳ, kết hợp phỏng vấn tại nhà và khám lâm sàng + lấy máu xét nghiệm tại Trung tâm Khám lưu động (Mobile Examination Center – MEC).
* **Giấy phép sử dụng (Licensing):**
  * Dữ liệu công khai NHANES (Public-Use Data Files) thuộc phạm vi **Public Domain (U.S. Government Work – 17 U.S.C. § 105)**.
  * Được phép sử dụng miễn phí cho mục đích nghiên cứu học thuật, phân tích thống kê và giáo dục mà không yêu cầu thỏa thuận sử dụng dữ liệu hạn chế (DUA), với điều kiện trích dẫn nguồn NCHS/CDC và không tìm cách tái định danh đối tượng tham gia.
* **Tình trạng ẩn danh hóa (De-identification):**
  * Toàn bộ thông tin định danh cá nhân (PII/PHI như họ tên, ngày sinh chi tiết, địa chỉ, số an sinh xã hội) đã được NCHS loại bỏ hoàn toàn trước khi phát hành theo Mục 308(d) của Đạo luật Dịch vụ Y tế Công cộng Hoa Kỳ và tuân thủ nguyên tắc HIPAA Safe Harbor.
  * Mỗi cá nhân chỉ được đại diện bằng mã số ngẫu nhiên `SEQN` (Respondent Sequence Number).
  * Các đối tượng có độ tuổi trên 80 được gộp trần (*top-coded*) về giá trị `80` nhằm ngăn chặn nguy cơ tái định danh nhóm người cao tuổi.

---

## 3. Đánh giá Tuân thủ Chuẩn FAIR (FAIR Compliance Assessment)

| Nguyên tắc FAIR | Mức độ đáp ứng | Đánh giá chi tiết trên bộ dữ liệu nghiên cứu |
| :--- | :---: | :--- |
| **F – Findable** *(Có thể tìm thấy)* | **Đạt (Cao)** | Mỗi tệp dữ liệu gốc đều có mã định danh chuẩn hóa theo tên phân hệ và hậu tố chu kỳ (`DEMO_F.xpt` … `SMQ_J.xpt`), đi kèm tài liệu mô tả biến (Codebook) và trang chỉ mục chính thức trên cổng CDC/NCHS. |
| **A – Accessible** *(Có thể truy cập)* | **Đạt (Cao)** | Dữ liệu nguồn được phân phối công khai qua giao thức chuẩn HTTPS không cần đăng nhập hay trả phí; dữ liệu sạch (`dataset.csv`) và mã nguồn xử lý được lưu trữ công khai trong kho lưu trữ GitHub của dự án. |
| **I – Interoperable** *(Có thể tương tác)* | **Đạt (Cao)** | Dữ liệu gốc định dạng SAS Transport (`.xpt`) đã được chuyển đổi sang định dạng mở chuẩn **CSV (UTF-8)**, tương thích trực tiếp với Python (`pandas`/`numpy`), R và các công cụ thống kê phổ biến; các biến thay đổi tên giữa các chu kỳ (như `ALQ101` và `ALQ111`) đã được đồng nhất hóa. |
| **R – Reusable** *(Có thể tái sử dụng)* | **Đạt (Cao)** | Có giấy phép Public Domain rõ ràng, từ điển dữ liệu đầy đủ khớp 100% với tên cột trong `dataset.csv`, hạt giống ngẫu nhiên cố định (`random_state = 42`) và quy trình làm sạch tái lập tự động qua `data_cleaner.py`. |

---

## 4. Đánh giá Chất lượng Dữ liệu & Dữ liệu Khuyết (Quality & Missingness Audit)

### 4.1. Tổng quan dữ liệu khuyết trên tập thô (`NHANES_2009_2018.csv`)
Kiểm toán toàn bộ 49.693 bản ghi $\times$ 515 cột trên dữ liệu thô cho thấy mức độ khuyết thiếu rất lớn nếu chưa lọc quần thể:
* **291 / 515 cột** có tỷ lệ khuyết thiếu **$> 90\%$**.
* **407 / 515 cột** có tỷ lệ khuyết thiếu **$> 50\%$**.
* Chỉ **41 / 515 cột** có tỷ lệ khuyết thiếu **$< 20\%$**.

**Nguyên nhân cốt lõi:**
1. *Phân tầng theo độ tuổi:* Khảo sát bao gồm cả trẻ sơ sinh (0 tuổi) đến người già 80 tuổi; trong khi các bảng hỏi về học vấn người lớn (`DMDEDUC2`), hút thuốc (`SMQ`), rượu bia (`ALQ`) và nhiều xét nghiệm sinh hóa chỉ áp dụng cho người trưởng thành ($\ge 18$ hoặc $\ge 20$ tuổi).
2. *Cơ chế lấy mẫu nhịn ăn buổi sáng (Fasting Subsample):* Trong 30.352 người trưởng thành ($\ge 18$ tuổi), có 27.722 người có kết quả HbA1c (`LBXGH`), nhưng chỉ **13.347 người (44,0%)** được phân vào nhóm lấy máu buổi sáng nhịn ăn để có đồng thời cả **FPG (`LBDGLUSI`)** và **HbA1c (`LBXGH`)**. Sau khi loại trừ thêm 128 phụ nữ đang mang thai (`RIDEXPRG == 1`), quần thể nghiên cứu đạt chuẩn còn chính xác **$N = 13.219$ đối tượng**.

### 4.2. Thống kê tỷ lệ khuyết thiếu trên quần thể nghiên cứu ($N = 13.219$) và Phân loại Cơ chế Khuyết

| Nhóm biến | Tên biến gốc NHANES | Tỷ lệ khuyết trong Cohort ($N=13.219$) | Cơ chế khuyết dự kiến | Cách xử lý đã áp dụng |
| :--- | :--- | :---: | :---: | :--- |
| Nhân khẩu học | `RIDAGEYR`, `RIAGENDR`, `RIDRETH1` | **0,0%** | Không khuyết | Giữ nguyên |
| Nhân khẩu học | `DMDEDUC2` (Học vấn) | **4,9%** | MAR / MNAR (mã 7, 9 + tuổi 18–19) | Chuyển 7, 9 → `NaN`, điền bằng **Mode** |
| Kinh tế xã hội | `INDFMPIR` (Tỷ lệ thu nhập `PIR`) | **9,9%** | **MNAR** (từ chối khai thu nhập) | Điền bằng **Grouped Median** (theo Giới × Nhóm tuổi) |
| Nhân trắc học | `BMXWT`, `BMXHT`, `BMXBMI` | **1,1% – 1,2%** | MCAR / MAR | Điền bằng **Grouped Median** |
| Nhân trắc học | `BMXWAIST` (Vòng eo) | **4,5%** | MAR (khó đo ở nhóm béo phì nặng/cao tuổi) | Điền bằng **Grouped Median** |
| Huyết áp & Mạch | `BPXSY2/3`, `BPXDI2/3`, `BPXPLS` | **3,6% – 5,3%** | **MCAR** (lỗi máy đo / không đủ 3 lần đo) | Fallback sang `BPXSY1`/`BPXDI1`, còn lại điền **Grouped Median** |
| Mỡ máu | `LBDHDD`, `LBXTR`, `LBDLDL` | **1,1% – 4,0%** | MAR (LDL không tính được khi TG > 400 mg/dL theo công thức Friedewald) | Điền bằng **Grouped Median** |
| Hút thuốc lá | `SMQ020` / `SMQ040` | **2,1%** / **57,9%** | **MAR (Skip-pattern)** | Giải mã skip-pattern (`SMQ020 == 2` → Chưa từng hút = `0`), còn lại 2,1% điền **Mode** |
| Uống rượu bia | `ALQ101`/`ALQ111` + `ALQ130` | **21,4%** (sau đồng nhất chu kỳ) | **MAR (Skip-pattern & đổi biến giữa chu kỳ) + MNAR** | Đồng nhất `ALQ101` (2009–2016) & `ALQ111` (2017–2018); không uống → `0`; còn lại điền **Grouped Median** |
| Vận động & Tĩnh tại | `PAD680`, `PAQ605`, `PAQ620` | **0,1% – 0,02%** | MCAR | Chuyển mã 7, 9, 7777, 9999 → `NaN`, điền **Grouped Median / Mode** |
| Tiền sử gia đình | `MCQ300C` (Gia đình mắc ĐTĐ) | **4,9%** | MAR / MNAR (mã `9`: Không biết) | Chuyển mã 7, 9 → `NaN`, điền **Mode** |

* **Kết quả sau điền khuyết:** Tập dữ liệu sạch `dataset.csv` đạt **0 giá trị khuyết thiếu** trên toàn bộ $13.219 \times 27$ ô dữ liệu.

### 4.3. Phát hiện & Xử lý Ngoại lai, Mã quy ước đặc biệt và Nhiễu định dạng

| Loại bất thường phát hiện khi kiểm toán | Biểu hiện cụ thể trên dữ liệu thô | Biện pháp xử lý trong `data_cleaner.py` |
| :--- | :--- | :--- |
| **Mã quy ước đặc biệt của CDC** | Giá trị `7, 77, 777` (*Refused*) và `9, 99, 999` (*Don't know*) xuất hiện trong các biến bảng hỏi (`DMDEDUC2`, `SMQ`, `ALQ`, `PAQ`, `MCQ`, `BPQ`). | Thay thế toàn bộ bằng `np.nan` thông qua phương thức `_recod_special_codes()` trước khi điền khuyết. |
| **Nhiễu định dạng gộp từ SAS/XPT** | Giá trị tuổi trẻ sơ sinh biểu diễn dạng số thực `5.3976e-79`; cột văn bản `SMDUPCA`, `SMD100BR` dính tiền tố byte string `b'...'`; trùng lặp trọng số `WTSAF2YR_x` và `WTSAF2YR_y`. | Lọc tuổi $\ge 18$ và chỉ trích xuất nhóm biến lâm sàng định lượng/phân loại chuẩn, loại bỏ hoàn toàn các cột văn bản/trùng lặp. |
| **Ngoại lai phi sinh lý (Outliers)** | (1) `Diastolic_BP` có giá trị `0 mmHg` hoặc `< 30 mmHg` do lỗi đo; (2) `Sedentary_Minutes` vượt quá `1.440` phút/ngày (24 giờ); (3) `Alcohol_Per_Day` có giá trị bất thường lên tới `82` ly/ngày. | Đưa `Diastolic_BP < 30` về `NaN` để điền khuyết lại; giới hạn trần `Sedentary_Minutes ≤ 1.440` và `Alcohol_Per_Day ≤ 30`. |
| **Đo lặp & Hiệu ứng áo choàng trắng** | Huyết áp được đo lặp lại 3–4 lần (`BPXSY1..4`, `BPXDI1..4`), lần đo 1 thường cao giả tạo do tâm lý căng thẳng và gây đa cộng tuyến nếu giữ đồng thời. | Tính trung bình cộng lần đo 2 và 3 (`BPXSY2`, `BPXSY3`); chỉ dùng lần đo 1 khi khuyết cả hai lần sau. |
| **Nguy cơ rò rỉ dữ liệu (Data Leakage)** | `LBDGLUSI`, `LBXGLU`, `LBXGH`, `DIQ010`, `DIQ050`, `DIQ070` được dùng trực tiếp để định nghĩa nhãn mục tiêu `Diabetes_Status`. | Loại bỏ **100%** các biến này khỏi tập đặc trưng đầu vào $X$ ngay sau khi gán nhãn. |

---

## 5. Kết luận Kiểm toán Dữ liệu

1. Tập dữ liệu sạch `dataset/dataset.csv` ($N = 13.219$ quan sát, 25 đặc trưng gốc mở rộng thành 30 đặc trưng lâm sàng, 0 giá trị khuyết thiếu) đáp ứng đầy đủ các tiêu chuẩn **FAIR**, ẩn danh hoàn toàn và **không bị rò rỉ dữ liệu**.
2. Phân bố biến mục tiêu thứ bậc `Diabetes_Status` tương đối cân bằng và phù hợp cho Hồi quy Logistic Thứ bậc: **Bình thường (39,65%)**, **Tiền đái tháo đường (41,04%)**, **Đái tháo đường (19,31%)**.
3. Các hạn chế dữ liệu đã được nhận diện rõ để kiểm soát ở bước phân tích thống kê và thảo luận: (i) hiện tượng đa cộng tuyến cao ($r = 0,9$) trong cụm nhân trắc (`BMI`–`Waist`–`WHtR`) và mỡ máu (`TG`–`TG/HDL`); (ii) khả năng khuyết thiếu MNAR ở biến thu nhập (`PIR`, 9,9%) và tiêu thụ rượu bia (`Alcohol_Per_Day`, 21,4%).

