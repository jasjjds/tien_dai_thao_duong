import numpy as np
import matplotlib.pyplot as plt

# Dữ liệu đo đạc thực tế
ppm_true = np.array([10, 30, 50])
adc_measurements = {
    10: [14286, 14244, 14073],
    30: [13286, 13327, 13294],
    50: [12016, 12307, 12242]
}

# Tính Toán Trung bình và Độ lệch chuẩn ADC
adc_means = []
adc_stds = []

for ppm in ppm_true:
    measurements = np.array(adc_measurements[ppm])
    mean_val = np.mean(measurements)
    std_val = np.std(measurements, ddof=1) # Độ lệch chuẩn mẫu
    adc_means.append(mean_val)
    adc_stds.append(std_val)

# Vẽ Đồ thị với Thanh Sai Số
adc_line = np.linspace(11500, 14500, 100)
ppm_line = -0.01956 * adc_line + 288.85

plt.figure(figsize=(10, 6))

# Vẽ đường hiệu chuẩn
plt.plot(adc_line, ppm_line, color='blue', linestyle='--', linewidth=2, label='Đường hiệu chuẩn (y = -0.01956x + 288.85)')

# Vẽ dữ liệu gốc với thanh sai số (Error Bars trên trục x)
plt.errorbar(adc_means, ppm_true, xerr=adc_stds, fmt='o', color='red', ecolor='black', 
             elinewidth=2, capsize=5, markersize=8, label='Dữ liệu đo đạc (Mean ± Std Dev)')

# Định dạng đồ thị
plt.title('Đồ thị Hiệu chuẩn Cảm biến với Thanh Sai Số (Error Bars)', fontsize=14)
plt.xlabel('Giá trị ADC đo được (Trung bình ± Độ lệch chuẩn)', fontsize=12)
plt.ylabel('Nồng độ Hàn the (PPM)', fontsize=12)
plt.legend(fontsize=12)
plt.grid(True, linestyle=':', alpha=0.7)

plt.tight_layout()
plt.show()