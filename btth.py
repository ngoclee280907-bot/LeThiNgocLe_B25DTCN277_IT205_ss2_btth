#Nhập thông tin bệnh nhân
name = input("Nhập tên bệnh nhân: ")
birth_date = int(input("Nhập năm sinh: "))
days = int(input("Nhập số ngày bị bệnh: "))
temperature = float(input("Nhập nhiệt độ cơ thể (°C): "))
price = float(input("Nhập chi phí khám: "))

# Kiểm tra tính hợp lệ của dữ liệu
if name == "":
    print("Tên bệnh nhân không được để trống")

elif birth_date < 1900 or birth_date > 2026:
    print("Năm sinh không hợp lệ")

elif days < 0:
    print("Số ngày bị bệnh không hợp lệ")

elif temperature < 30 or temperature > 45:
    print("Nhiệt độ không hợp lệ")

elif price <= 0:
    print("Chi phí khám không hợp lệ")

else:
# Tính toán tuổi và chi phí khám
    age = 2026 - birth_date

    fee = price * 0.1
    total_fee = price + fee

# Phân loại tình trạng
if temperature > 38 and days > 3:
    status = "Nguy hiểm"

elif temperature > 38:
    status = "Sốt cao"

elif temperature > 37.5:
    status = "Sốt nhẹ"

else:
    status = "Bình thường"

# Đánh giá ưu tiên
if status == "Nguy hiểm":
    if age > 60:
        priority = "Cấp cứu"
    else:
        priority = "Ưu tiên cao"
else:
    priority = "Bình thường"

# Toán tử 3 ngôi
cost_level = "Cao" if total_fee > 500000 else "Thấp"

# Hiển thị kết quả
print("------------ KẾT QUẢ ------------")
print("Tên:", name)
print("Tuổi:", age)
print("Nhiệt độ:", temperature, "°C")
print("Số ngày bệnh:", days)
print("Tình trạng:", status)
print("Mức độ ưu tiên:", priority)
print("\nTổng chi phí:", total_fee, "VND")
print("Mức chi phí:", cost_level)