unit_price = int(input("Vui lòng nhập vào đơn giá của sản phẩm: "))
quantity = int(input("Vui lòng nhập vào số lượng mua: "))

total = unit_price * quantity

if unit_price >= 1000000:
    discount = total * 0.9
    
else:
    discount = 0
    
payment = total - discount
    
print(f"Số tiền cuối cùng khách phải thanh toán là: {payment}")
