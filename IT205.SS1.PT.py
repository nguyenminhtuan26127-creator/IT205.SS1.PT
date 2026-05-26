# =========================================================
# PHÂN TÍCH VÀ ĐỀ XUẤT GIẢI PHÁP
# =========================================================
# Hệ thống yêu cầu nhập mã bệnh nhân, nhiệt độ cơ thể và nhịp tim.
# Trong Python, dữ liệu nhập từ hàm input() luôn có kiểu str.
# Tuy nhiên:
# - Nhiệt độ cần được lưu dưới dạng float
# - Nhịp tim cần được lưu dưới dạng int
# để hệ thống Monitor có thể tính toán và hiển thị biểu đồ sinh tồn.
#
# Có 2 cách ép kiểu:
#
# Cách 1:
# Ép kiểu trực tiếp khi nhập dữ liệu
# Ví dụ:
# temperature = float(input(...))
#
# Cách 2:
# Nhập dữ liệu dạng chuỗi trước, sau đó ép kiểu riêng.
#
# Chương trình chọn Cách 2 vì:
# - Dễ kiểm tra dữ liệu gốc
# - Dễ debug khi có lỗi nhập liệu
# - Phù hợp với môi trường bệnh viện cần độ ổn định cao
# =========================================================

# Triển khai code
print('NHẬP DỮ LIỆU SINH HIỆU')
patient_id = input("Nhập mã bệnh nhân: ")
temperature_input = input("Nhập nhiệt độ cơ thể: ")
heart_rate_input = input("Nhập nhịp tim: ")

# CHUẨN HÓA DỮ LIỆU
temperature = float(temperature_input)
heart_rate = int(heart_rate_input)

print("\n===== THÔNG TIN SINH HIỆU =====")
print(f"Mã bệnh nhân : {patient_id}")
print(f"Nhiệt độ     : {temperature}")
print(f"Nhịp tim     : {heart_rate}")

print("\n===== KIỂM TRA DỮ LIỆU =====")
print(type(temperature))
print(type(heart_rate))