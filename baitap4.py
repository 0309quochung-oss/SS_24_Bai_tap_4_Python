
class MenuItem:
    # Class Attribute
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name.title()
        self.__base_price = base_price
        self.__is_available = True

    # Getter giá gốc
    @property
    def base_price(self):
        return self.__base_price

    # Setter giá gốc
    @base_price.setter
    def base_price(self, new_price):
        if new_price > 0:
            self.__base_price = new_price
        else:
            print("Giá đồ uống phải lớn hơn 0!")
            print("Giá cũ được giữ nguyên.")

    # Getter trạng thái
    @property
    def is_available(self):
        return self.__is_available

    # Đảo trạng thái
    def toggle_availability(self):
        self.__is_available = not self.__is_available

    # Tính giá niêm yết
    def calculate_selling_price(self):
        return int(
            self.__base_price
            + self.__base_price * MenuItem.service_charge
        )

    # Class Method
    @classmethod
    def update_service_charge(cls, new_rate):
        cls.service_charge = new_rate

    # Static Method
    @staticmethod
    def is_valid_item_id(item_code):
        if len(item_code) != 4:
            return False

        if not item_code[:2].isalpha():
            return False

        if not item_code[:2].isupper():
            return False

        if not item_code[2:].isdigit():
            return False

        return True


# ------------------ Mock Data ------------------

menu_db = [
    MenuItem("CF01", "Cà Phê Đen", 30000),
    MenuItem("CF02", "Bạc Xỉu", 45000),
    MenuItem("TE01", "Trà Đào Cam Sả", 50000),
]


# ------------------ Menu ------------------

while True:

    print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
    print("1. Xem thực đơn & Giá niêm yết")
    print("2. Thêm món mới vào menu")
    print("3. Cập nhật trạng thái")
    print("4. Điều chỉnh giá gốc")
    print("5. Cập nhật phụ phí dịch vụ")
    print("6. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":

        print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")

        for index, item in enumerate(menu_db, start=1):

            status = "Đang bán"

            if not item.is_available:
                status = "Hết hàng"

            print(
                f"{index}. "
                f"Mã: {item.item_id} | "
                f"Tên: {item.item_name} | "
                f"Trạng thái: {status} | "
                f"Giá niêm yết: {item.calculate_selling_price():,} VNĐ"
            )

    elif choice == "2":

        print("\n--- THÊM MÓN MỚI ---")

        item_id = input("Nhập mã món: ")

        if not MenuItem.is_valid_item_id(item_id):
            print("Mã món không hợp lệ!")
            continue

        duplicate = False

        for item in menu_db:
            if item.item_id == item_id:
                duplicate = True
                break

        if duplicate:
            print("Mã món đã tồn tại!")
            continue

        item_name = input("Nhập tên món: ")
        base_price = int(input("Nhập giá gốc: "))

        menu_db.append(
            MenuItem(item_id, item_name, base_price)
        )

        print("Thêm món mới thành công!")

    elif choice == "3":

        print("\n--- CẬP NHẬT TRẠNG THÁI ---")

        code = input("Nhập mã món: ")

        found = None

        for item in menu_db:
            if item.item_id == code:
                found = item
                break

        if found is None:
            print("Không tìm thấy món!")
            continue

        found.toggle_availability()

        if found.is_available:
            print(
                f">> Đã cập nhật {found.item_name} thành ĐANG BÁN!"
            )
        else:
            print(
                f">> Đã cập nhật {found.item_name} thành HẾT HÀNG!"
            )

    elif choice == "4":

        print("\n--- ĐIỀU CHỈNH GIÁ GỐC ---")

        code = input("Nhập mã món: ")

        found = None

        for item in menu_db:
            if item.item_id == code:
                found = item
                break

        if found is None:
            print("Không tìm thấy món!")
            continue

        new_price = int(input("Nhập giá mới: "))

        found.base_price = new_price

    elif choice == "5":

        print("\n--- CẬP NHẬT PHỤ PHÍ ---")

        print(
            f"Phụ phí hiện tại: {MenuItem.service_charge * 100:.0f}%"
        )

        new_rate = float(
            input("Nhập phụ phí mới (vd 0.1): ")
        )

        MenuItem.update_service_charge(new_rate)

        print("Cập nhật phụ phí thành công!")

    elif choice == "6":

        print("Cảm ơn bạn đã sử dụng hệ thống!")
        break

    else:

        print("Lựa chọn không hợp lệ!")

