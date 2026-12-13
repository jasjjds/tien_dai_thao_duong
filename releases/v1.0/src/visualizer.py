"""
Module: visualizer.py
Mục đích: Trực quan hóa dữ liệu – vẽ và xuất biểu đồ Ma trận tương quan (Correlation Heatmap)
          giữa biến mục tiêu Diabetes_Status và các đặc trưng đã xử lý bằng matplotlib.
Thiết kế: Hướng đối tượng (OOP), chỉ dùng matplotlib + numpy + pandas (không cần cài thêm seaborn).
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


class CorrelationVisualizer:
    """Lớp tạo biểu đồ nhiệt Ma trận tương quan (Correlation Heatmap) chuẩn báo cáo khoa học."""

    def __init__(self, figsize=(16, 13), dpi: int = 300, cmap: str = "coolwarm"):
        self.figsize = figsize
        self.dpi = dpi
        self.cmap = cmap

    def plot_heatmap(
        self,
        X_df: pd.DataFrame,
        y_series,
        target_name: str = "Diabetes_Status",
        output_path: str = "correlation_heatmap.png",
        title: str = "Correlation Heatmap of Processed Features",
        show: bool = False
    ) -> pd.DataFrame:
        """
        Tính ma trận tương quan Pearson và vẽ biểu đồ nhiệt (Heatmap) có ghi giá trị từng ô.
        Đặt biến mục tiêu ở hàng/cột đầu tiên để dễ quan sát tương quan với từng đặc trưng.
        """
        df_plot = X_df.copy()
        df_plot.insert(0, target_name, np.asarray(y_series))

        corr_matrix = df_plot.corr(method="pearson")
        cols = list(corr_matrix.columns)
        vals = corr_matrix.values
        n = len(cols)

        fig, ax = plt.subplots(figsize=self.figsize)

        # Tự động giới hạn vmin dựa trên dữ liệu (tương tự bảng màu xanh-đỏ trong báo cáo mẫu)
        vmin = max(-1.0, float(np.floor(np.nanmin(vals) * 10) / 10.0))
        im = ax.imshow(vals, cmap=self.cmap, vmin=vmin, vmax=1.0, aspect="auto")

        # Thanh màu (Colorbar) bên phải
        cbar = fig.colorbar(im, ax=ax, fraction=0.03, pad=0.02)
        cbar.ax.tick_params(labelsize=10)

        # Gắn nhãn trục X và Y
        ax.set_xticks(np.arange(n))
        ax.set_yticks(np.arange(n))
        ax.set_xticklabels(cols, rotation=90, ha="center", fontsize=9)
        ax.set_yticklabels(cols, fontsize=9)
        ax.set_title(title, fontsize=14, fontweight="bold", pad=12)

        # Hiển thị giá trị tương quan (1 chữ số thập phân) vào từng ô
        for i in range(n):
            for j in range(n):
                v = vals[i, j]
                # Chữ trắng trên nền đậm, chữ đen trên nền nhạt để luôn rõ nét
                txt_color = "white" if (v >= 0.65 or v <= (vmin + 0.12)) else "#1A202C"
                ax.text(
                    j, i, f"{v:.1f}",
                    ha="center", va="center",
                    color=txt_color, fontsize=7.5
                )

        # Xóa khung viền thừa cho gọn
        for spine in ax.spines.values():
            spine.set_visible(False)

        plt.tight_layout()
        fig.savefig(output_path, dpi=self.dpi, bbox_inches="tight")
        print(f"[+] Đã xuất biểu đồ ma trận tương quan tại: {os.path.abspath(output_path)}")

        if show:
            plt.show()
        else:
            plt.close(fig)

        return corr_matrix

