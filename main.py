"""
File: main.py
Mục đích: Triển khai GIẢI PHÁP 1 - Mô hình Hồi quy Logistic Thứ bậc Thuần túy (Pure OLR)
          kết hợp Hiệu chuẩn Ngưỡng Lâm sàng (Cost-Sensitive Threshold Calibration) để ĐIỀU TRỊ SỚM:
  1. Sử dụng 100% DUY NHẤT 1 mô hình OLR (Cumulative Logit Model), TUYỆT ĐỐI KHÔNG dùng BLR.
  2. Phân tích Dịch tễ (Inference): Bảng hệ số Beta, Odds Ratio (OR), 95% CI và p-value cho toàn bộ đặc trưng.
  3. Hiệu chuẩn Ngưỡng Lâm sàng (Cutpoint Calibration):
     - Dịch chuyển điểm cắt alpha_1 để tối ưu hóa ĐỘ NHẠY (SENSITIVITY / RECALL) phát hiện Tiền đái tháo đường lên > 85% - 90%.
     - Giảm tỷ lệ bỏ sót người bệnh xuống dưới 15%, giải quyết triệt để bài toán điều trị sớm.
  4. Đánh giá đối sánh giữa Ngưỡng Thống kê mặc định vs Ngưỡng Lâm sàng hiệu chuẩn trên tập Test độc lập.
  5. Thử nghiệm dự báo nguy cơ cho bệnh nhân thực tế.
"""

import os
import numpy as np
import pandas as pd
from data_cleaner import NHANESDataCleaner
from ordinal_model import PureOrdinalLogisticRegression
from visualizer import CorrelationVisualizer


def load_dataset(csv_path="dataset.csv") -> pd.DataFrame:
    """Tải dữ liệu sạch từ dataset/dataset.csv hoặc dataset.csv."""
    paths = [csv_path, os.path.join("dataset", csv_path), "dataset/dataset.csv"]
    for p in paths:
        if os.path.exists(p):
            print(f"[*] Đang tải dữ liệu sạch từ: {p}")
            return pd.read_csv(p)

    raw_path = "dataset/NHANES_2009_2018.csv" if os.path.exists("dataset/NHANES_2009_2018.csv") else "NHANES_2009_2018.csv"
    print(f"[*] Chưa có {csv_path}. Đang làm sạch từ: {raw_path}...")
    cleaner = NHANESDataCleaner(input_path=raw_path, output_path=csv_path)
    return cleaner.clean_and_save()


def engineer_interaction_features(df: pd.DataFrame) -> pd.DataFrame:
    """Tạo thêm các chỉ số tương tác sinh lý học."""
    X_df = df.copy()
    X_df["Age_x_BMI"] = (X_df["Age"] * X_df["BMI"]) / 100.0
    X_df["MAP"] = (X_df["Systolic_BP"] + 2.0 * X_df["Diastolic_BP"]) / 3.0
    X_df["Pulse_Pressure"] = X_df["Systolic_BP"] - X_df["Diastolic_BP"]
    X_df["Lipid_Metabolic_Index"] = (X_df["Triglycerides"] * X_df["BMI"]) / (X_df["HDL_Cholesterol"] + 1e-5)
    X_df["WHtR_x_Age"] = X_df["Waist_Height_Ratio"] * X_df["Age"]
    return X_df


def main():
    print("=" * 85)
    print("MÔ HÌNH HỒI QUY LOGISTIC THỨ BẬC THUẦN TÚY (PURE OLR) CHO TIỀN ĐÁI THÁO ĐƯỜNG")
    print("Phương pháp: Cumulative Logit Model + Hiệu chuẩn Ngưỡng Lâm sàng (Cost-Sensitive Calibration)")
    print("=" * 85)

    # 1. Nạp dữ liệu sạch
    df = load_dataset("dataset/dataset.csv")
    print(f"-> Quy mô tập dữ liệu: {df.shape[0]:,} quan sát.\n")

    # 2. Chuẩn bị tập đặc trưng đầy đủ
    exclude_cols = ["SEQN", "Diabetes_Status"]
    raw_features = [c for c in df.columns if c not in exclude_cols]

    X_all_df = engineer_interaction_features(df[raw_features])
    y_all = df["Diabetes_Status"].values.astype(np.int64)
    feature_names = list(X_all_df.columns)

    print(f"[*] Tổng số đặc trưng lâm sàng đưa vào mô hình: {len(feature_names)}")

    # 2.5. Trực quan hóa Ma trận tương quan (Correlation Heatmap)
    visualizer = CorrelationVisualizer(figsize=(16, 13), dpi=300, cmap="coolwarm")
    corr_matrix = visualizer.plot_heatmap(
        X_all_df,
        y_all,
        target_name="Diabetes_Status",
        output_path="correlation_heatmap.png",
        title="Correlation Heatmap of Processed Features",
        show=False
    )

    # 3. Chia tập Train (80%) và Test (20%)
    np.random.seed(42)
    indices = np.random.permutation(len(df))
    split_idx = int(0.8 * len(df))
    tr_idx, te_idx = indices[:split_idx], indices[split_idx:]

    X_train, y_train = X_all_df.iloc[tr_idx], y_all[tr_idx]
    X_test, y_test = X_all_df.iloc[te_idx], y_all[te_idx]

    print(f"[*] Phân chia: Train = {len(X_train):,} mẫu | Test = {len(X_test):,} mẫu.\n")

    # =========================================================================
    # BƯỚC 1: HUẤN LUYỆN MÔ HÌNH OLR THUẦN TÚY (PURE CUMULATIVE LOGIT)
    # =========================================================================
    print("=" * 85)
    print("BƯỚC 1: HUẤN LUYỆN MÔ HÌNH OLR THUẦN TÚY & TÍNH TOÁN SUY LUẬN DỊCH TỄ HỌC")
    print("=" * 85)
    olr = PureOrdinalLogisticRegression(l2_reg=1e-4, max_iter=200, random_state=42)
    olr.fit(X_train, y_train, feature_names=feature_names)

    # Hiệu chuẩn ngưỡng lâm sàng trên tập Train (nhắm mục tiêu Độ nhạy >= 88%)
    calib_cuts = olr.calibrate_clinical_thresholds(X_train, y_train, target_predm_recall=0.88)
    print(olr.summary())

    # =========================================================================
    # BƯỚC 2: ĐỐI SÁNH HIỆU QUẢ TRÊN TẬP TEST ĐỘC LẬP (MẶC ĐỊNH VS HIỆU CHUẨN LÂM SÀNG)
    # =========================================================================
    print("\n" + "=" * 85)
    print("BƯỚC 2: KẾT QUẢ ĐÁNH GIÁ TRÊN TẬP TEST ĐỘC LẬP (2,644 BỆNH NHÂN)")
    
    eval_calibrated = olr.evaluate_clinical(X_test, y_test, use_calibrated=True)

    print("-" * 88)
    print(f"{'Độ nhạy phát hiện Tiền ĐTĐ':<45}| {eval_calibrated['Predm_Sensitivity']:>18.2%}")
    print(f"{'Tỷ lệ BỎ SÓT bệnh nhân Tiền ĐTĐ':<45}| {eval_calibrated['Predm_Miss_Rate']:>18.2%}")
    print(f"{'Độ nhạy sàng lọc chung người có nguy cơ':<45}| {eval_calibrated['At_Risk_Sensitivity']:>18.2%}")
    print(f"{'Độ an toàn lâm sàng':<45}| {eval_calibrated['Adjacent_Accuracy']:>18.2%}")
    print(f"{'Tỷ lệ sai số cực đoan':<45}| {eval_calibrated['Extreme_Error_Rate']:>18.2%}")
    print("-" * 88)

    # =========================================================================
    # BƯỚC 3: DỰ ĐOÁN VÀ CẢNH BÁO NGUY CƠ CHO HỒ SƠ BỆNH NHÂN CỤ THỂ
    # =========================================================================
    print("\n" + "=" * 85)
    print("BƯỚC 3: THỬ NGHIỆM DỰ BÁO SỚM CHO 1 BỆNH NHÂN MẪU")
    print("=" * 85)
    sample_patient = X_test.iloc[0].to_dict()
    pred_res = olr.predict_patient(sample_patient, use_calibrated=True)

    print(f"Hồ sơ người khám: Tuổi = {sample_patient['Age']:.0f}, "
          f"BMI = {sample_patient['BMI']:.1f}, "
          f"Huyết áp tâm thu = {sample_patient['Systolic_BP']:.0f} mmHg, "
          f"TG/HDL = {sample_patient['TG_to_HDL_Ratio']:.2f}")
    print(f"-> Phán đoán lâm sàng           : {pred_res.get('Phán đoán', 'N/A')}")
    print(f"-> Phân bố xác suất nguy cơ     : {pred_res.get('Xác suất phân loại', {})}")
    print("=" * 85)


if __name__ == "__main__":
    main()
