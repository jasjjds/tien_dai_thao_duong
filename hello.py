import pandas as pd
import os

# Danh sách 5 file CSV theo từng chu kỳ
files = [
    "NHANES_2009_2010_merged.csv",
    "NHANES_2011_2012_merged.csv",
    "NHANES_2013_2014_merged.csv",
    "NHANES_2015_2016_merged.csv",
    "NHANES_2017_2018_merged.csv"
]

dataframes = []

for file in files:
    if os.path.exists(file):
        print(f"Đang đọc file: {file}")
        # Đọc file CSV
        df = pd.read_csv(file)
        
        # Thêm cột 'Cycle' để đánh dấu chu kỳ của dữ liệu
        cycle_name = file.split('_merged')[0].replace('NHANES_', '')
        df['Cycle'] = cycle_name
        
        dataframes.append(df)
    else:
        print(f"Lỗi: Không tìm thấy file {file}")

# Nối dọc toàn bộ dữ liệu, bỏ qua index cũ để tạo index liên tục mới
final_df = pd.concat(dataframes, ignore_index=True)

print(f"\nKích thước dữ liệu tổng hợp: {final_df.shape}")

# Chọn tên file đầu ra
output_filename = input("\nNhập tên file muốn lưu (vd: NHANES_Total.csv) hoặc ấn Enter để dùng tên mặc định: ")
if not output_filename.strip():
    output_filename = "NHANES_2009_2018.csv"

# Xuất file
final_df.to_csv(output_filename, index=False)
print(f"Đã lưu thành công dữ liệu gộp 5 chu kỳ tại: {os.path.abspath(output_filename)}")