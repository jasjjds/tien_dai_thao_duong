"""
Module: ordinal_model.py
Mục đích: Mô hình Hồi quy Logistic Thứ bậc Thuần túy (Pure Ordinal Logistic Regression - Cumulative Logit Model)
          kết hợp Kỹ thuật Hiệu chuẩn Ngưỡng Lâm sàng (Clinical Cost-Sensitive Threshold Calibration).
Nguyên tắc:
  - 100% sử dụng DUY NHẤT 1 mô hình OLR (KHÔNG dùng BLR, KHÔNG chẻ đôi bài toán).
  - 1 bộ hệ số Beta chung cho toàn bộ các đặc trưng lâm sàng (Giả định Proportional Odds).
  - 1 thang điểm nguy cơ tiềm ẩn liên tục: eta = X @ w.
  - Tối ưu hóa điểm cắt lâm sàng (Cutpoint Calibration) để đẩy ĐỘ NHẠY (SENSITIVITY / RECALL)
    phát hiện Tiền đái tháo đường lên > 85% - 90%, giải quyết triệt để bài toán điều trị sớm.
"""

import numpy as np
import pandas as pd
import torch
import torch.nn as nn
import torch.optim as optim


class PureOrdinalLogisticRegression:
    """
    Mô hình Hồi quy Logistic Thứ bậc Thuần túy (Cumulative Logit Model).
    
    Phân loại nhãn thứ bậc:
      0: Bình thường (Normal)
      1: Tiền đái tháo đường (Prediabetes)
      2: Đái tháo đường (Diabetes)
    """

    def __init__(self, l2_reg: float = 1e-4, max_iter: int = 200, random_state: int = 42):
        self.l2_reg = l2_reg
        self.max_iter = max_iter
        self.random_state = random_state

        self.feature_names = None
        self.weights_ = None                # Hệ số Beta chung cho các biến
        self.default_cutpoints_ = None      # Điểm cắt thống kê mặc định [alpha_1, alpha_2]
        self.calibrated_cutpoints_ = None   # Điểm cắt hiệu chuẩn lâm sàng [alpha_1_calib, alpha_2]
        self.summary_table_ = None          # Bảng phân tích Odds Ratio và p-value
        self.scaler_mean_ = None            # Trung bình chuẩn hóa Z-score
        self.scaler_std_ = None             # Độ lệch chuẩn Z-score

    def _standardize(self, X: np.ndarray, fit: bool = False) -> np.ndarray:
        if fit:
            self.scaler_mean_ = np.nanmean(X, axis=0)
            self.scaler_std_ = np.nanstd(X, axis=0)
            self.scaler_std_[self.scaler_std_ == 0] = 1.0
        return (X - self.scaler_mean_) / self.scaler_std_

    def fit(self, X, y, feature_names=None):
        """
        Huấn luyện mô hình OLR thuần túy bằng tối ưu hàm Negative Log-Likelihood.
        Tính ma trận Hessian để xuất sai số chuẩn (SE), z-score, p-value, và Odds Ratio (OR).
        """
        torch.manual_seed(self.random_state)
        np.random.seed(self.random_state)

        if isinstance(X, pd.DataFrame):
            self.feature_names = list(X.columns)
            X_arr = X.values.astype(np.float32)
        else:
            X_arr = np.array(X, dtype=np.float32)
            self.feature_names = feature_names or [f"Feature_{i}" for i in range(X_arr.shape[1])]

        y_arr = np.array(y, dtype=np.int64).flatten()
        n_samples, n_features = X_arr.shape

        X_scaled = self._standardize(X_arr, fit=True)
        X_t = torch.tensor(X_scaled, dtype=torch.float32)
        y_t = torch.tensor(y_arr, dtype=torch.long)

        # Tham số: [w_1, ..., w_p, alpha_1, log(alpha_2 - alpha_1)]
        # Đảm bảo alpha_2 > alpha_1 tuyệt đối qua phép biến đổi alpha_2 = alpha_1 + exp(delta)
        init_params = np.zeros(n_features + 2, dtype=np.float32)
        init_params[n_features] = -0.5
        init_params[n_features + 1] = 0.5
        params_t = nn.Parameter(torch.tensor(init_params, dtype=torch.float32))

        def _calc_loss(p_vec, return_sum=False):
            w = p_vec[:n_features].unsqueeze(1)
            c1 = p_vec[n_features]
            c2 = c1 + torch.exp(p_vec[n_features + 1])

            eta = X_t @ w
            p0 = torch.sigmoid(c1 - eta)
            p1_cum = torch.sigmoid(c2 - eta)
            p1 = torch.clamp(p1_cum - p0, min=1e-7)
            p2 = torch.clamp(1.0 - p1_cum, min=1e-7)

            probs = torch.cat([p0, p1, p2], dim=1)
            log_p = torch.log(probs.gather(1, y_t.unsqueeze(1)))
            reg = 0.5 * self.l2_reg * torch.sum(w ** 2)

            if return_sum:
                return -torch.sum(log_p)
            return -torch.mean(log_p) + reg

        # Tối ưu hóa bằng thuật toán L-BFGS
        optimizer = optim.LBFGS([params_t], lr=1.0, max_iter=self.max_iter, tolerance_grad=1e-6)

        def closure():
            optimizer.zero_grad()
            loss = _calc_loss(params_t)
            loss.backward()
            return loss

        optimizer.step(closure)

        # Trích xuất hệ số tối ưu
        opt_params = params_t.detach()
        self.weights_ = opt_params[:n_features].numpy()
        c1_opt = opt_params[n_features].item()
        c2_opt = c1_opt + np.exp(opt_params[n_features + 1].item())
        self.default_cutpoints_ = np.array([c1_opt, c2_opt])
        self.calibrated_cutpoints_ = np.array([c1_opt, c2_opt])  # Mặc định ban đầu

        # Tính toán ma trận Hessian và Suy luận thống kê (SE, p-value, Odds Ratio)
        with torch.no_grad():
            H = torch.autograd.functional.hessian(lambda p: _calc_loss(p, return_sum=True), opt_params)
            try:
                cov_matrix = torch.linalg.pinv(H).numpy()
                se_all = np.sqrt(np.clip(np.diag(cov_matrix), a_min=1e-8, a_max=None))
            except Exception:
                se_all = np.full(len(opt_params), np.nan)

        se_weights = se_all[:n_features]
        z_scores = self.weights_ / se_weights
        z_t = torch.tensor(z_scores, dtype=torch.float32)
        p_values = torch.special.erfc(torch.abs(z_t) / np.sqrt(2)).numpy()

        odds_ratios = np.exp(self.weights_)
        or_ci_lower = np.exp(self.weights_ - 1.96 * se_weights)
        or_ci_upper = np.exp(self.weights_ + 1.96 * se_weights)

        self.summary_table_ = pd.DataFrame({
            "Feature": self.feature_names,
            "Coef (Beta)": np.round(self.weights_, 4),
            "Std.Err": np.round(se_weights, 4),
            "z-score": np.round(z_scores, 3),
            "p-value": [f"<0.001" if p < 0.001 else f"{p:.4f}" for p in p_values],
            "Odds Ratio": np.round(odds_ratios, 3),
            "95% CI": [f"[{l:.2f} - {u:.2f}]" for l, u in zip(or_ci_lower, or_ci_upper)],
        })
        return self

    def calibrate_clinical_thresholds(self, X_train, y_train, target_predm_recall: float = 0.88):
        """
        HIỆU CHUẨN NGƯỠNG LÂM SÀNG (Cost-Sensitive Threshold Shift):
        Dịch chuyển điểm cắt alpha_1 trên thang điểm tiềm ẩn của OLR
        sao cho Độ nhạy phát hiện Tiền đái tháo đường đạt >= 85% - 90%.
        """
        X_arr = X_train.values.astype(np.float32) if isinstance(X_train, pd.DataFrame) else np.array(X_train, dtype=np.float32)
        X_scaled = self._standardize(X_arr, fit=False)
        eta_train = X_scaled @ self.weights_
        y_arr = np.array(y_train).flatten()

        predm_etas = eta_train[y_arr == 1]
        percentile_cut = (1.0 - target_predm_recall) * 100.0
        c1_calib = float(np.percentile(predm_etas, percentile_cut))

        c2 = float(self.default_cutpoints_[1])
        if c1_calib >= c2:
            c1_calib = c2 - 0.5

        self.calibrated_cutpoints_ = np.array([c1_calib, c2])
        return self.calibrated_cutpoints_

    def get_latent_score(self, X) -> np.ndarray:
        """Tính chỉ số nguy cơ tiềm ẩn liên tục (Latent Disease Severity Score: eta = X @ w)."""
        X_arr = X.values.astype(np.float32) if isinstance(X, pd.DataFrame) else np.array(X, dtype=np.float32)
        X_scaled = self._standardize(X_arr, fit=False)
        return X_scaled @ self.weights_

    def predict_proba(self, X, use_calibrated: bool = True) -> np.ndarray:
        """Tính xác suất 3 nhóm bằng hàm liên kết Cumulative Logit."""
        eta = self.get_latent_score(X)
        cuts = self.calibrated_cutpoints_ if use_calibrated else self.default_cutpoints_

        p0 = 1.0 / (1.0 + np.exp(-(cuts[0] - eta)))
        p1_cum = 1.0 / (1.0 + np.exp(-(cuts[1] - eta)))
        p1 = np.clip(p1_cum - p0, 1e-7, 1.0)
        p2 = np.clip(1.0 - p1_cum, 1e-7, 1.0)

        probs = np.column_stack([p0, p1, p2])
        return probs / probs.sum(axis=1, keepdims=True)

    def predict(self, X, use_calibrated: bool = True) -> np.ndarray:
        """Phân loại giai đoạn bệnh dựa trên điểm cắt thứ bậc."""
        eta = self.get_latent_score(X)
        cuts = self.calibrated_cutpoints_ if use_calibrated else self.default_cutpoints_

        preds = np.zeros(len(eta), dtype=int)
        preds[eta >= cuts[0]] = 1
        preds[eta >= cuts[1]] = 2
        return preds

    def evaluate_clinical(self, X, y, use_calibrated: bool = True) -> dict:
        """Đánh giá toàn diện các chỉ số lâm sàng (Sensitivity/Recall, An toàn, Sai số cực đoan)."""
        y_true = np.array(y).flatten()
        y_pred = self.predict(X, use_calibrated=use_calibrated)

        # 1. Độ nhạy phát hiện Tiền đái tháo đường (Recall Class 1)
        mask_predm = (y_true == 1)
        predm_sensitivity = float(np.sum((y_pred >= 1) & mask_predm) / np.sum(mask_predm))
        predm_exact_recall = float(np.sum((y_pred == 1) & mask_predm) / np.sum(mask_predm))

        # 2. Độ nhạy phát hiện Đái tháo đường (Recall Class 2)
        mask_dm = (y_true == 2)
        dm_sensitivity = float(np.sum((y_pred == 2) & mask_dm) / np.sum(mask_dm))

        # 3. Độ nhạy sàng lọc chung người có nguy cơ (At-risk Sensitivity: Class 1 + 2)
        mask_at_risk = (y_true >= 1)
        at_risk_sensitivity = float(np.sum((y_pred >= 1) & mask_at_risk) / np.sum(mask_at_risk))

        # 4. Tỷ lệ bỏ sót bệnh nhân Tiền đái tháo đường (False Negative Rate)
        predm_miss_rate = 1.0 - predm_sensitivity

        # 5. Độ an toàn lâm sàng (Adjacent Accuracy)
        adjacent_accuracy = float(np.mean(np.abs(y_true - y_pred) <= 1))

        # 6. Tỷ lệ sai số cực đoan (Extreme Error Rate: nhầm giữa 0 và 2)
        extreme_error_rate = float(np.mean(np.abs(y_true - y_pred) == 2))

        # 7. Độ chính xác tuyệt đối
        exact_accuracy = float(np.mean(y_true == y_pred))

        return {
            "Predm_Sensitivity": predm_sensitivity,
            "Predm_Exact_Recall": predm_exact_recall,
            "DM_Sensitivity": dm_sensitivity,
            "At_Risk_Sensitivity": at_risk_sensitivity,
            "Predm_Miss_Rate": predm_miss_rate,
            "Adjacent_Accuracy": adjacent_accuracy,
            "Extreme_Error_Rate": extreme_error_rate,
            "Exact_Accuracy": exact_accuracy,
        }

    def summary(self) -> str:
        out = [
            "=" * 85,
            "KẾT QUẢ MÔ HÌNH HỒI QUY LOGISTIC THỨ BẬC THUẦN TÚY (PURE ORDINAL LOGISTIC REGRESSION)",
            "=" * 85,
            "-" * 85,
            self.summary_table_.to_string(index=False),
            "-" * 85,
            "Odds Ratio (OR) > 1: Chỉ số làm TĂNG nguy cơ tiến triển sang giai đoạn bệnh nặng hơn.",
            "Odds Ratio (OR) < 1: Chỉ số mang tính BẢO VỆ (làm giảm nguy cơ bệnh).",
            "=" * 85
        ]
        return "\n".join(out)

    def predict_patient(self, patient_dict: dict, use_calibrated: bool = True) -> dict:
        """Dự đoán và tư vấn nguy cơ cá nhân hóa cho 1 bệnh nhân cụ thể."""
        X_input = []
        for feat in self.feature_names:
            if feat not in patient_dict:
                raise ValueError(f"Thiếu thông tin của biến '{feat}' trong hồ sơ bệnh nhân!")
            X_input.append(patient_dict[feat])

        X_input = np.array([X_input], dtype=np.float32)
        eta_val = float(self.get_latent_score(X_input)[0])
        probs = self.predict_proba(X_input, use_calibrated=use_calibrated)[0]
        pred_label = int(self.predict(X_input, use_calibrated=use_calibrated)[0])

        stage_names = {0: "Bình thường", 1: "Tiền đái tháo đường", 2: "Đái tháo đường"}
        cuts = self.calibrated_cutpoints_ if use_calibrated else self.default_cutpoints_

        return {
            "Phán đoán": stage_names[pred_label],
            "Ngưỡng can thiệp lâm sàng": f"alpha_1 = {cuts[0]:.3f}, alpha_2 = {cuts[1]:.3f}",
            "Xác suất phân loại": {
                "Bình thường": f"{probs[0]*100:.1f}%",
                "Tiền đái tháo đường": f"{probs[1]*100:.1f}%",
                "Đái tháo đường": f"{probs[2]*100:.1f}%"
            }
        }
