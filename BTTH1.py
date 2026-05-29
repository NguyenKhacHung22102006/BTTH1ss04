# Cho phép thu ngân nhập vào tổng số tiền ban đầu của hóa đơn (số nguyên).
print("Nhập tổng số tiền ban đầu của hóa đơn:")
total_amount = int(input())
# Áp dụng các kiến thức đã học để tính số tiền giảm giá:
# Nếu hóa đơn từ 500,000 VND trở lên: Giảm 10% trên tổng số tiền.
# Nếu hóa đơn dưới 500,000 VND: Không được giảm giá (Giảm 0%).
if total_amount >= 500000:
    discount = total_amount * 0.10
else:
    discount = 0
    print("Hóa đơn dưới 500,000 VND, không được giảm giá.")
# Tính toán số tiền thực tế khách phải trả (Tổng tiền ban đầu trừ đi số tiền giảm giá) và in kết quả ra màn hình.
final_amount = total_amount - discount
print("Số tiền giảm giá:", discount)
print("Số tiền phải trả:", final_amount)