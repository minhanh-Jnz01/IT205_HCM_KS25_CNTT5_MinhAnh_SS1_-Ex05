# 1. Input / Output
# Input (ban đầu từ input()):
# ma_bn -> string
# nhiet_do -> string (ví dụ "37.5")
# nhip_tim -> string (ví dụ "85")
# Output mong muốn:
# ma_bn -> string
# nhiet_do -> float
# nhip_tim -> int
# Hiển thị thông tin + kiểm tra kiểu dữ liệu bằng type()
# Giải pháp 1: Ép kiểu trực tiếp khi nhập
# Giải pháp 2: Lưu string trước, rồi ép kiểu sau


ID = input("Nhập mã bệnh nhân: ")
nhiet_do = float(input("Nhập nhiệt độ cơ thể: "))
nhip_tim = int(input("Nhập nhịp tim: "))

print("=== KẾT QUẢ CHUẨN HÓA DỮ LIỆU ===")
print("Mã bệnh nhân :", ID)
print("Nhiệt độ     :", nhiet_do)
print("==> Kiểu dữ liệu hệ thống ghi nhận:", type(nhiet_do))
print("Nhịp tim     :",  nhip_tim)
print("==> Kiểu dữ liệu hệ thống ghi nhận:", type(nhip_tim))