class Drink:
    def __init__(self, code, name, price):
        self.code=code
        self.name=name
        self.price=price
        self.is_available = True
    def toggle_available(self):
        self.is_available = not self.is_available
menu = [
    Drink("CF01", "Cà phê sữa", 35000),
    Drink("TS01", "Trà sữa matcha", 45000),
    Drink("TD01", "Trà đào cam sả", 40000)
]
def display_menu():
    print("=== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE ===")
    print("1. Xem danh sách đồ uống")
    print("2. Thêm đồ uống mới")
    print("3. Cập nhật trạng thái kinh doanh")
    print("4. Thoát chương trình")
def appear_menu():
    print("--- DANH SÁCH ĐỒ UỐNG ---")
    print("Mã món | Tên món          | Giá bán | Trạng thái")
    if len(menu)==0:
        print("danh sách rỗng")
    else:
        for index,item in enumerate(menu):
            print(f"{index}.{item.code} | {item.name} |{item.price} |{item.is_available}")
def add_menu(product_list):
    while True:
        new_code=input("Nhập mã món :").strip().upper()
        if not new_code:
            print("Mã món không được để trống")
            continue
        flag=False
        for item in product_list:
            if new_code==item.code:
                print("Mã món đã tồn tại trong hệ thống!")
                flag=True
                break
            if flag:
                continue
        if flag==False:
            while True:
                new_name=input("nhập tên món: ")
                if len(new_name)==0:
                    print("Tên không đển trống")
                    continue
                else:
                    break
            while True:
                new_price=int(input("Nhập giá mời: "))
                if new_price<=0:
                    print("Giá không hợp lệ không thêm món mới")
                    continue
                else:
                    break
            new_list=Drink(new_code,new_name,new_price)
            product_list.append(new_list)
            print("Thành công: Đã thêm món Bạc xỉu vào thực đơn!")
def update_business_status(product_list):
    search_code = input("Nhập mã món cần cập nhật: ").strip().upper() 
    found_item = None
    for item in product_list:
        if item.code == search_code:
            found_item = item
            break
    if found_item is not None:
        found_item.toggle_available()
        current_status = "Đang bán" if found_item.is_available else "Ngừng bán"
        
        print(f"Đã cập nhật trạng thái món {found_item.code}.")
        print(f"Trạng thái hiện tại: {current_status}")
    else:
        print("Không tìm thấy món có mã này!")
while True:
    display_menu()
    try:
        choice=int(input("Chọn chức năng (1-4): "))
    except ValueError:
        print("Chức năng không hợp lệ")
    match choice:
        case 1:
            appear_menu()
        case 2:
            add_menu(menu)
        case 3:
            update_business_status(menu)
        case 4:
            break
        case _:
            print("Chức năng không hợp lệ")