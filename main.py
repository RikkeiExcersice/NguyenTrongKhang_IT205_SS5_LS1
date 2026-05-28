while True:
    quantity_employees = input("Nhập vào số lượng nhân viên: ")
    
    if quantity_employees.isdigit():
        quantity_employees_int = int(quantity_employees)    
        break
    else:
        print("Vui lòng nhập số!")

for count in range(quantity_employees_int):
    
    while True:
        
        name_employees = input("\nNhập tên nhân viên: ").strip()
        
        if name_employees != "":
            break
        else:
            print("Tên nhập không hợp lệ!")
            
    while True:
        count_day = input("Nhập số ngày làm: ")
        
        if count_day.isdigit():
            count_day_int = int(count_day) 
            break 
        else:
            print("Vui lòng nhập số!")
            
    if count_day_int < 0 or count_day_int > 22:
        print("Dữ liệu không hợp lệ!")
        continue
    
    if count_day_int == 0:
        print("Nhân viên nghỉ toàn bộ tháng")
        continue
    else:
        print(f"{name_employees}: ", end="")
        for number in range(count_day_int):
            print("*", end="")
        print()
        
    if count_day_int >= 18:
        print("\nLàm việc chăm chỉ")
    elif count_day_int < 10:
        print("\nLàm việc ít")
    else:
        print("\nLàm việc bình thường")