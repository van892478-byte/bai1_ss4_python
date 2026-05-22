# Thu ngân nhập tổng tiền hóa đơn
tong_tien_ban_dau = int(input("Nhập tổng tiền hóa đơn ban đầu: "))

# Xử lý logic tính tiền giảm giá
if tong_tien_ban_dau >= 500000:
    # Nếu từ 500k trở lên, giảm 10% 
    tien_giam_gia = tong_tien_ban_dau * 0.10
else:
# Nếu dưới 500k, không giảm giá
    tien_giam_gia = 0

# Tính số tiền thực tế khách phải trả
tong_tien_phai_tra = tong_tien_ban_dau - tien_giam_gia

# In kết quả theo đúng định dạng yêu cầu
print("--- HÓA ĐƠN THANH TOÁN RIKKEI STORE ---")
print(f"Số tiền được giảm giá: {tien_giam_gia} VND")
print(f"Tổng tiền khách phải trả: {tong_tien_phai_tra} VND")