# Họ tên bệnh nhân-string
# Mã bệnh án - string
# Khoa / Phòng khám-string
# out: Bệnh nhân: Nguyễn Văn A - Mã BA: BA1024 - Chuyển tới: Khoa Nội
# dùng input để nhập và dùng print để in ra phiếu khám
print("HỆ THỐNG TIẾP NHẬN BỆNH NHÂN")

name_patient = input("Nhập họ tên bệnh nhân: ")
medical_id = input("Nhập mã bệnh án: ")
department = input("Nhập khoa/phòng khám: ")

print("\nPHIẾU KHÁM BỆNH")
print("Bệnh nhân:", name_patient,
      "- Mã BA:", medical_id,
      "- Chuyển tới:", department)