"""
Module: data_cleaner.py
Mục đích: Tiền xử lý và làm sạch dữ liệu thô NHANES (2009-2018)
          phục vụ huấn luyện mô hình Hồi quy Đa biến (Multinomial Logistic Regression)
          dự đoán Tiền đái tháo đường & Đái tháo đường theo chuẩn ADA.
Thiết kế: Hướng đối tượng (Object-Oriented Programming - OOP).
"""

import os
import numpy as np
import pandas as pd


class NHANESDataCleaner:
    """
    Lớp xử lý và làm sạch dữ liệu NHANES phục vụ bài toán phân loại Tiền đái tháo đường.
    
    Quy trình thực thi gồm:
    1. Đọc dữ liệu thô (load_data)
    2. Lọc quần thể nghiên cứu (filter_cohort): Người lớn >= 18 tuổi, không mang thai, có đủ xét nghiệm
    3. Gán nhãn biến mục tiêu (generate_target_label): Bình thường (0), Tiền ĐTĐ (1), ĐTĐ (2) theo chuẩn ADA
    4. Khử mã quy ước đặc biệt của CDC (recod_special_codes): 7, 9, 77, 99... -> NaN
    5. Trích xuất và chế biến đặc trưng (engineer_features): Nhân trắc học, huyết áp TB, lipid, lối sống
    6. Xử lý ngoại lai sinh lý (handle_outliers)
    7. Điền khuyết dữ liệu (impute_missing_values): Median theo nhóm tuổi/giới cho biến liên tục, Mode cho biến phân loại
    8. Xuất file kết quả (save)
    """

    def __init__(self, input_path: str = "NHANES_2009_2018.csv", output_path: str = "dataset.csv"):
        # Tự động tìm kiếm nếu file nằm trong thư mục dataset/
        if not os.path.exists(input_path) and os.path.exists(os.path.join("dataset", input_path)):
            self.input_path = os.path.join("dataset", input_path)
        else:
            self.input_path = input_path

        if os.path.exists("dataset") and not output_path.startswith("dataset"):
            self.output_path = os.path.join("dataset", output_path)
        else:
            self.output_path = output_path

        self.raw_df: pd.DataFrame = None
        self.clean_df: pd.DataFrame = None

    def load_data(self) -> pd.DataFrame:
        """Đọc dữ liệu thô từ file CSV."""
        if not os.path.exists(self.input_path):
            raise FileNotFoundError(f"Không tìm thấy file dữ liệu đầu vào: {self.input_path}")
        
        print(f"[*] Đang đọc file dữ liệu thô: {self.input_path}...")
        self.raw_df = pd.read_csv(self.input_path, low_memory=False)
        print(f"    -> Đã đọc {len(self.raw_df):,} dòng và {len(self.raw_df.columns)} cột.")
        return self.raw_df

    def filter_cohort(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Lọc tập đối tượng nghiên cứu (Target Cohort):
        - Người lớn >= 18 tuổi (RIDAGEYR >= 18)
        - Không mang thai (RIDEXPRG != 1)
        - Có đầy đủ xét nghiệm Đường huyết đói (LBDGLUSI) và HbA1c (LBXGH)
        """
        print("[*] Đang áp dụng tiêu chí chọn mẫu nghiên cứu...")
        initial_count = len(df)

        # 1. Tuổi >= 18
        mask_age = df["RIDAGEYR"] >= 18

        # 2. Loại trừ phụ nữ có thai (RIDEXPRG == 1)
        # Lưu ý: RIDEXPRG có thể là NaN đối với nam giới hoặc không hỏi, chỉ loại bỏ khi == 1
        mask_not_pregnant = df["RIDEXPRG"].fillna(0) != 1

        # 3. Đầy đủ xét nghiệm chỉ số đường huyết cốt lõi
        mask_has_glucose = df["LBDGLUSI"].notnull()
        mask_has_hba1c = df["LBXGH"].notnull()

        cohort = df[mask_age & mask_not_pregnant & mask_has_glucose & mask_has_hba1c].copy()
        print(f"    -> Giữ lại {len(cohort):,} / {initial_count:,} đối tượng đủ tiêu chuẩn (Adults, Non-pregnant, Full Labs).")
        return cohort

    def generate_target_label(self, df: pd.DataFrame) -> pd.Series:
        """
        Tạo nhãn biến mục tiêu (Y) theo tiêu chuẩn ADA:
        - Đái tháo đường (2): Glucose đói >= 7.0 mmol/L HOẶC HbA1c >= 6.5% HOẶC có tiền sử/dùng thuốc ĐTĐ
        - Tiền đái tháo đường (1): Glucose đói 5.6 - 6.9 mmol/L HOẶC HbA1c 5.7% - 6.4%
        - Bình thường (0): Glucose đói < 5.6 mmol/L VÀ HbA1c < 5.7% (và không có tiền sử bệnh)
        """
        print("[*] Đang gán nhãn biến mục tiêu 'Diabetes_Status' theo tiêu chuẩn ADA...")

        glu = df["LBDGLUSI"]
        hba1c = df["LBXGH"]

        # Tiền sử bác sĩ chẩn đoán hoặc đang dùng thuốc hạ đường huyết / insulin
        diq_diag = df["DIQ010"] == 1
        diq_insulin = df["DIQ050"] == 1
        diq_pills = df["DIQ070"] == 1
        has_diabetes_history = diq_diag | diq_insulin | diq_pills

        # Điều kiện Đái tháo đường (Class 2)
        is_diabetes = (glu >= 7.0) | (hba1c >= 6.5) | has_diabetes_history

        # Điều kiện Tiền đái tháo đường (Class 1)
        is_prediabetes = (~is_diabetes) & ((glu >= 5.6) | (hba1c >= 5.7))

        # Điều kiện Bình thường (Class 0)
        target = np.where(is_diabetes, 2, np.where(is_prediabetes, 1, 0))
        target_series = pd.Series(target, index=df.index, name="Diabetes_Status")

        counts = target_series.value_counts().sort_index()
        labels_map = {0: "Bình thường", 1: "Tiền đái tháo đường", 2: "Đái tháo đường"}
        for k, v in counts.items():
            print(f"    -> Nhãn {k} ({labels_map[k]}): {v:,} mẫu ({v/len(target_series):.1%})")

        return target_series

    def _recod_special_codes(self, series: pd.Series, codes=(7, 9, 77, 99, 777, 999)) -> pd.Series:
        """Chuyển các mã 'Từ chối' (Refused) hoặc 'Không biết' (Don't know) thành NaN."""
        return series.replace(list(codes), np.nan)

    def engineer_features(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Trích xuất và chế biến các đặc trưng lâm sàng độc lập (X features).
        Loại bỏ các biến thành phần tạo nên Y (tránh rò rỉ dữ liệu).
        """
        print("[*] Đang trích xuất và biến đổi các đặc trưng lâm sàng...")
        features = pd.DataFrame(index=df.index)

        # ----------------- 1. NHÂN KHẨU HỌC -----------------
        # Mã định danh
        features["SEQN"] = df["SEQN"].astype(int)

        # Tuổi
        features["Age"] = df["RIDAGEYR"].astype(float)

        # Giới tính: 1: Nam, 2: Nữ -> Chuyển thành 1: Nam, 0: Nữ
        features["Gender"] = np.where(df["RIAGENDR"] == 1, 1, 0)

        # Chủng tộc (Nominal categorical)
        # 1: Mexican American, 2: Other Hispanic, 3: Non-Hispanic White, 4: Non-Hispanic Black, 5: Other
        features["Race_Ethnicity"] = df["RIDRETH1"].fillna(5).astype(int)

        # Trình độ học vấn (Ordinal: 1: <9th, 2: 9-11th, 3: High school, 4: Some college, 5: College grad)
        educ = self._recod_special_codes(df["DMDEDUC2"])
        features["Education_Level"] = educ

        # Tỷ lệ thu nhập hộ gia đình trên ngưỡng nghèo (Poverty Income Ratio: 0 - 5)
        features["PIR"] = df["INDFMPIR"].clip(lower=0.0, upper=5.0)

        # ----------------- 2. NHÂN TRẮC HỌC -----------------
        features["Weight"] = df["BMXWT"]
        features["Height"] = df["BMXHT"]
        features["BMI"] = df["BMXBMI"]
        features["Waist_Circumference"] = df["BMXWAIST"]

        # Tỷ lệ vòng eo / chiều cao (Waist-to-Height Ratio - WHtR)
        features["Waist_Height_Ratio"] = (features["Waist_Circumference"] / features["Height"]).round(4)

        # ----------------- 3. HUYẾT ÁP & MẠCH -----------------
        # Lấy trung bình lần đo 2 và lần đo 3 (bỏ lần 1 để tránh hiệu ứng căng thẳng)
        # Nếu thiếu lần 2 hoặc 3 thì lấy lần đo có sẵn
        sys_mean = df[["BPXSY2", "BPXSY3"]].mean(axis=1)
        features["Systolic_BP"] = sys_mean.fillna(df["BPXSY1"])

        dia_mean = df[["BPXDI2", "BPXDI3"]].mean(axis=1)
        features["Diastolic_BP"] = dia_mean.fillna(df["BPXDI1"])

        features["Pulse_Rate"] = df["BPXPLS"]

        # ----------------- 4. LIPID MÁU -----------------
        features["HDL_Cholesterol"] = df["LBDHDD"]  # mg/dL
        features["Triglycerides"] = df["LBXTR"]     # mg/dL
        features["LDL_Cholesterol"] = df["LBDLDL"]  # mg/dL

        # Tỷ lệ Triglyceride / HDL (Chỉ số đánh giá gián tiếp tình trạng kháng Insulin)
        features["TG_to_HDL_Ratio"] = (features["Triglycerides"] / features["HDL_Cholesterol"]).round(4)

        # ----------------- 5. LỐI SỐNG (LIFESTYLE) -----------------
        # Hút thuốc lá: 0: Chưa từng hút, 1: Đã cai thuốc, 2: Đang hút
        smq020 = self._recod_special_codes(df["SMQ020"])
        smq040 = self._recod_special_codes(df["SMQ040"])
        smoking = pd.Series(np.nan, index=df.index)
        smoking[smq020 == 2] = 0.0                       # Chưa từng hút >= 100 điếu
        smoking[(smq020 == 1) & (smq040 == 3)] = 1.0     # Đã cai
        smoking[(smq020 == 1) & (smq040.isin([1, 2]))] = 2.0  # Đang hút
        features["Smoking_Status"] = smoking

        # Rượu bia: Số ly uống trung bình trong các ngày uống rượu
        # Đồng nhất câu hỏi: 2009-2016 dùng ALQ101, 2017-2018 dùng ALQ111
        non_drinker = (df["ALQ101"] == 2) | (df.get("ALQ111", pd.Series(index=df.index)) == 2)
        alq130 = self._recod_special_codes(df["ALQ130"])
        alcohol = alq130.copy()
        alcohol[non_drinker] = 0.0
        features["Alcohol_Per_Day"] = alcohol

        # Thời gian ngồi tĩnh tại (phút/ngày)
        features["Sedentary_Minutes"] = self._recod_special_codes(df["PAD680"])

        # Hoạt động thể lực (Có hoạt động vừa hoặc nặng: 1: Có, 0: Không)
        paq605 = self._recod_special_codes(df["PAQ605"])
        paq620 = self._recod_special_codes(df["PAQ620"])
        active = ((paq605 == 1) | (paq620 == 1)).astype(float)
        active[paq605.isnull() & paq620.isnull()] = np.nan
        features["Physical_Activity"] = active

        # ----------------- 6. TIỀN SỬ BỆNH LÝ & GIA ĐÌNH -----------------
        # Tiền sử gia đình ruột thịt mắc tiểu đường (1: Có, 0: Không)
        mcq300c = self._recod_special_codes(df["MCQ300C"])
        fam_dm = pd.Series(np.nan, index=df.index)
        fam_dm[mcq300c == 1] = 1.0
        fam_dm[mcq300c == 2] = 0.0
        features["Family_History_Diabetes"] = fam_dm

        # Tiền sử bác sĩ chẩn đoán tăng huyết áp (BPQ020: 1: Có, 2: Không)
        if "BPQ020" in df.columns:
            bpq020 = self._recod_special_codes(df["BPQ020"])
            features["High_BP_History"] = np.where(bpq020 == 1, 1.0, 0.0)

        # Tiền sử bác sĩ chẩn đoán tăng cholesterol (BPQ080: 1: Có, 2: Không)
        if "BPQ080" in df.columns:
            bpq080 = self._recod_special_codes(df["BPQ080"])
            features["High_Cholesterol_History"] = np.where(bpq080 == 1, 1.0, 0.0)

        # Tiền sử bác sĩ cảnh báo thừa cân (MCQ080: 1: Có, 2: Không)
        if "MCQ080" in df.columns:
            mcq080 = self._recod_special_codes(df["MCQ080"])
            features["Overweight_History"] = np.where(mcq080 == 1, 1.0, 0.0)

        return features

    def handle_outliers(self, df: pd.DataFrame) -> pd.DataFrame:
        """Kiểm tra và xử lý các giá trị ngoại lai phi sinh lý."""
        print("[*] Đang kiểm tra và giới hạn giá trị ngoại lai sinh lý...")
        df = df.copy()

        # Huyết áp tâm trương không thể bằng 0 khi tâm thu > 0
        if "Diastolic_BP" in df.columns:
            df.loc[df["Diastolic_BP"] < 30, "Diastolic_BP"] = np.nan

        # Thời gian ngồi tĩnh tại tối đa 24h = 1440 phút
        if "Sedentary_Minutes" in df.columns:
            df.loc[df["Sedentary_Minutes"] > 1440, "Sedentary_Minutes"] = 1440

        # Lượng rượu tiêu thụ per day cắt ở 30 ly/ngày (loại bỏ giá trị gõ nhầm 82, 99)
        if "Alcohol_Per_Day" in df.columns:
            df.loc[df["Alcohol_Per_Day"] > 30, "Alcohol_Per_Day"] = 30

        return df

    def impute_missing_values(self, df: pd.DataFrame) -> pd.DataFrame:
        """
        Điền khuyết (Imputation) dữ liệu:
        - Biến liên tục: Dùng Trung vị (Median) phân nhóm theo Giới tính và Nhóm tuổi để bảo toàn tương quan.
        - Biến phân loại: Dùng Giá trị xuất hiện nhiều nhất (Mode).
        """
        print("[*] Đang thực hiện điền khuyết (Imputation) cho các biến độc lập...")
        df = df.copy()

        # Tạo nhóm tuổi tạm thời để tính median phân tầng
        age_bins = [18, 35, 50, 65, 100]
        age_groups = pd.cut(df["Age"], bins=age_bins, right=False)

        continuous_cols = [
            "PIR", "Weight", "Height", "BMI", "Waist_Circumference", "Waist_Height_Ratio",
            "Systolic_BP", "Diastolic_BP", "Pulse_Rate",
            "HDL_Cholesterol", "Triglycerides", "LDL_Cholesterol", "TG_to_HDL_Ratio",
            "Alcohol_Per_Day", "Sedentary_Minutes"
        ]

        for col in continuous_cols:
            if col in df.columns and df[col].isnull().sum() > 0:
                # Grouped median theo Giới tính và Nhóm tuổi
                group_medians = df.groupby([df["Gender"], age_groups], observed=False)[col].transform("median")
                df[col] = df[col].fillna(group_medians)
                # Điền phần còn lại (nếu có nhóm rỗng) bằng median tổng thể
                df[col] = df[col].fillna(df[col].median())

        categorical_cols = [
            "Education_Level", "Smoking_Status", "Physical_Activity", "Family_History_Diabetes"
        ]

        for col in categorical_cols:
            if col in df.columns and df[col].isnull().sum() > 0:
                mode_val = df[col].mode().iloc[0]
                df[col] = df[col].fillna(mode_val)

        print(f"    -> Số lượng giá trị khuyết còn lại sau khi điền: {df.isnull().sum().sum()}")
        return df

    def clean(self) -> pd.DataFrame:
        """Quy trình thực thi hoàn chỉnh từ đầu đến cuối."""
        if self.raw_df is None:
            self.load_data()

        # 1. Lọc quần thể nghiên cứu
        cohort = self.filter_cohort(self.raw_df)

        # 2. Tạo nhãn biến mục tiêu
        target = self.generate_target_label(cohort)

        # 3. Trích xuất đặc trưng
        features = self.engineer_features(cohort)

        # 4. Xử lý ngoại lai
        features = self.handle_outliers(features)

        # 5. Điền khuyết dữ liệu
        features = self.impute_missing_values(features)

        # 6. Ghép biến mục tiêu vào cuối DataFrame
        features["Diabetes_Status"] = target.values

        self.clean_df = features
        print(f"\n[+] Quá trình làm sạch hoàn tất thành công! Kích thước: {self.clean_df.shape}")
        return self.clean_df

    def save(self) -> None:
        """Xuất DataFrame sạch ra file CSV."""
        if self.clean_df is None:
            raise ValueError("Chưa có dữ liệu sạch để lưu. Hãy gọi phương thức clean() trước.")

        print(f"[*] Đang lưu tập dữ liệu đã làm sạch vào: {self.output_path}...")
        self.clean_df.to_csv(self.output_path, index=False)
        print(f"[+] Đã lưu thành công file: {os.path.abspath(self.output_path)}")

    def clean_and_save(self) -> pd.DataFrame:
        """Hàm tiện ích gom chung gọi clean() và save()."""
        df = self.clean()
        self.save()
        return df


if __name__ == "__main__":
    cleaner = NHANESDataCleaner(
        input_path="NHANES_2009_2018.csv",
        output_path="dataset.csv"
    )
    df_clean = cleaner.clean_and_save()

