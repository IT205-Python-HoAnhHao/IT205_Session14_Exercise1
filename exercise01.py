# phân tích:
# nguyên nhân: hàm calculate_discount không có từ khóa return để trả về giá trị số, dẫn đến biến discount nhận giá trị mặc định là None.
# kết quả: khi thực hiện phép toán (unit_price * quantity) - discount, Python sẽ báo lỗi vì không thể lấy một số trừ đi None 

# sửe lỗi hoàn chỉnh:
# Hàm tính tổng tiền đơn hàng
def calculate_order_total (unit_price, quantity, discount=0, tax= 0 ,shipping_fee=0):
    total_price = (unit_price * quantity) - discount + tax + shipping_fee

    if total_price >=100000:
        total_price = total_price * 0.9

    return total_price



final_payment = calculate_order_total(
    unit_price = 45000,
    quantity = 3,
    discount = 15000,
    tax= 5000,
    shipping_fee = 10000
) 
print(f"Khách hàng cần thanh toán: {final_payment}")
