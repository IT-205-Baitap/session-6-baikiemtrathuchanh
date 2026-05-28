password = 123456

wrong_count = 0

while wrong_count < 3:
   enter_password = (input("Vui lòng nhập mật khẩu: "))
   
   if enter_password == password:
       print("Đăng nhập thành công!")
       break
       
   else:
       wrong_count += 1
       print("Mật khẩu sai, vui lòng nhập lại!")
   
if wrong_count == 3:
    print("Tài khoản đã bị khóa!")