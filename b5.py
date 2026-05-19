""" 
5 Biến đầu vào:
    patient_name (Chuỗi), patient_age (Số nguyên), spo2_level (Số nguyên), heart_rate (Số nguyên), has_insurance (yes/no).
Luồng xử lý:
    Nhập dữ liệu 
    Xét phân luồng (Đỏ/Vàng/Xanh)
    Tính tiền viện phí
    In kết quả.
 """
patient_name = input("Nhập họ tên: ").strip()
patient_age = int(input("Nhập tuổi: "))
spo2_level = int(input("Nhập SpO2 (%): "))
heart_rate = int(input("Nhập nhịp tim: "))
has_insurance = input("Có BHYT không? (yes/no): ").strip().lower()

if spo2_level < 90 or heart_rate > 120:
    triage = "ĐỎ (Cấp cứu khẩn)"
elif (90 <= spo2_level <= 95) or (100 <= heart_rate <= 120):
    triage = "VÀNG (Theo dõi sát)"
else:
    triage = "XANH (Khám thường)"

if patient_age < 6 or patient_age >= 80:
    fee = 0
elif has_insurance == "yes":
    fee = 250000
else:
    fee = 500000

print("\n======================================")
print("       PHIẾU KHÁM BỆNH ĐIỆN TỬ       ")
print(f"Họ và tên bệnh nhân : {patient_name.upper()}")
print(f"Tuổi                : {patient_age} tuổi")
print(f"PHÂN LUỒNG Y KHOA   : {triage}")
print(f"Tạm ứng viện phí    : {fee} VNĐ")

print("\n[LOG HỆ THỐNG - BIẾN & KIỂU DỮ LIỆU]")
print(f"- patient_name : {patient_name} | {type(patient_name)}")
print(f"- patient_age  : {patient_age} | {type(patient_age)}")
print(f"- spo2_level   : {spo2_level} | {type(spo2_level)}")
print(f"- heart_rate   : {heart_rate} | {type(heart_rate)}")
print(f"- has_insurance: {has_insurance} | {type(has_insurance)}")
print(f"- triage       : {triage}' | {type(triage)}")
print(f"- fee          : {fee} | {type(fee)}")