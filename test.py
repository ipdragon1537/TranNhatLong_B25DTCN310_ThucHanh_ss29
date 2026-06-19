def get_valid_string(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Lỗi: Không được để trống. Vui lòng nhập lại!")

def get_valid_number(prompt, type_func=int, min_val=0, max_val=None):
    while True:
        try:
            value = input(prompt).strip()
            if not value:
                print("Lỗi: Không được để trống. Vui lòng nhập lại!")
                continue
            number = type_func(value)
            if number < min_val:
                print(f"Lỗi: Giá trị phải lớn hơn hoặc bằng {min_val}.")
                continue
            if max_val is not None and number > max_val:
                print(f"Lỗi: Giá trị phải nhỏ hơn hoặc bằng {max_val}.")
                continue
            return number
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")

def get_optional_number(prompt, type_func=int, min_val=0, max_val=None):
    while True:
        try:
            value = input(prompt).strip()
            if not value:
                return None
            number = type_func(value)
            if number < min_val:
                print(f"Lỗi: Giá trị phải lớn hơn hoặc bằng {min_val}.")
                continue
            if max_val is not None and number > max_val:
                print(f"Lỗi: Giá trị phải nhỏ hơn hoặc bằng {max_val}.")
                continue
            return number
        except ValueError:
            print("Lỗi: Vui lòng nhập số hợp lệ!")


class Product:
    def __init__(self, id, name, price, quantity_sold, discount):
        self.id = id
        self.name = name
        self.price = price
        self.quantity_sold = quantity_sold
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        self.total_revenue = self.price * self.quantity_sold - self.discount
        if self.total_revenue < 0:
            self.total_revenue = 0

    def classify_revenue(self):
        if self.total_revenue < 5000000:
            self.revenue_type = "Thấp"
        elif self.total_revenue < 20000000:
            self.revenue_type = "Trung bình"
        elif self.total_revenue < 50000000:
            self.revenue_type = "Khá"
        else:
            self.revenue_type = "Cao"


class ProductManager:
    def __init__(self):
        self.products = []

    def check_duplicate_id(self, id):
        for product in self.products:
            if product.id == id:
                return True
        return False

    def find_by_id(self, id):
        for product in self.products:
            if product.id == id:
                return product
        return None

    def show_all(self):
        if not self.products:
            print("Danh sách sản phẩm đang rỗng!")
            return
        
        print("--- Danh sách ---")
        print(f"{'Mã SP':<10} | {'Tên sản phẩm':<20} | {'Giá bán':<15} | {'Số lượng đã bán':<16} | {'Giảm giá':<15} | {'Tổng doanh thu':<20} | {'Loại doanh thu':<15}")
        for product in self.products:
            print(f"{product.id:<10} | {product.name:<20} | {int(product.price):<15} | {int(product.quantity_sold):<16} | {int(product.discount):<15} | {int(product.total_revenue):<20} | {product.revenue_type:<15}")

    def add_product(self):
        while True:
            id = get_valid_string("Nhập mã sản phẩm: ")
            if self.check_duplicate_id(id):
                print("Lỗi: Mã sản phẩm đã tồn tại, vui lòng nhập mã khác!")
            else:
                break
        
        name = get_valid_string("Nhập tên sản phẩm: ")
        price = get_valid_number("Nhập giá bán: ", float, 0)
        quantity_sold = get_valid_number("Nhập số lượng đã bán (0-10000): ", int, 0, 10000)
        discount = get_valid_number("Nhập giảm giá: ", float, 0)

        product = Product(id, name, price, quantity_sold, discount)
        self.products.append(product)
        print("Thêm sản phẩm thành công.")

    def update_product(self):
        id_change = input("Nhập mã sản phẩm cần cập nhật: ").strip()
        if not id_change:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return
            
        product = self.find_by_id(id_change)
        
        if not product:
            print("Không tìm thấy sản phẩm cần cập nhật!")
            return
        
        print(f"Đang cập nhật sản phẩm: {product.name} (Bỏ trống nếu muốn giữ nguyên giá trị cũ)")
        
        price_change = get_optional_number("Nhập giá bán mới: ", float, 0)
        quantity_change = get_optional_number("Nhập số lượng đã bán mới (0-10000): ", int, 0, 10000)
        discount_change = get_optional_number("Nhập giảm giá mới: ", float, 0)

        if price_change is not None:
            product.price = price_change
        if quantity_change is not None:
            product.quantity_sold = quantity_change
        if discount_change is not None:
            product.discount = discount_change

        product.calculate_revenue()
        product.classify_revenue()
        
        print("Cập nhật sản phẩm thành công!")

    def delete_product(self):
        id_delete = input("Nhập mã sản phẩm cần xóa: ").strip()
        if not id_delete:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
            
        product = self.find_by_id(id_delete)
        
        if not product:
            print("Không tìm thấy sản phẩm cần xóa!")
            return
            
        confirm = input("Bạn có chắc muốn xóa sản phẩm này không? (Y/N): ").strip().lower()
        if confirm == 'y':
            self.products.remove(product)
            print("Xóa sản phẩm thành công!")
        elif confirm == 'n':
            print("Đã hủy thao tác xóa!")
        else:
            print("Lựa chọn không hợp lệ")

    def search_product(self):
        keyword = get_valid_string("Nhập từ khóa tìm kiếm: ").lower()
        found_products = []
        
        for product in self.products:
            if keyword in product.name.lower():
                found_products.append(product)
                
        if not found_products:
            print("Không tìm thấy sản phẩm phù hợp!")
        else:
            print(f"{'Mã SP':<10} | {'Tên sản phẩm':<20} | {'Giá bán':<15} | {'Số lượng đã bán':<16} | {'Giảm giá':<15} | {'Tổng doanh thu':<20} | {'Loại doanh thu':<15}")
            for product in found_products:
                print(f"{product.id:<10} | {product.name:<20} | {int(product.price):<15} | {int(product.quantity_sold):<16} | {int(product.discount):<15} | {int(product.total_revenue):<20} | {product.revenue_type:<15}")

    def statistics(self):
        if not self.products:
            print("Chưa có dữ liệu để thống kê!")
            return
            
        count_low = 0
        count_medium = 0
        count_high = 0
        count_top = 0
        
        for product in self.products:
            if product.revenue_type == "Thấp":
                count_low += 1
            elif product.revenue_type == "Trung bình":
                count_medium += 1
            elif product.revenue_type == "Khá":
                count_high += 1
            elif product.revenue_type == "Cao":
                count_top += 1
                
        print(f"{'Phân loại doanh thu':<25} | {'Số lượng sản phẩm':<20}")
        print("-" * 50)
        print(f"{'Thấp':<25} | {count_low:<20}")
        print(f"{'Trung bình':<25} | {count_medium:<20}")
        print(f"{'Khá':<25} | {count_high:<20}")
        print(f"{'Cao':<25} | {count_top:<20}")


def load_data(data):
    data.products.extend([
        Product("SP001", "Laptop Dell", 15000000, 3, 2000000),
        Product("SP002", "Chuột Logitech", 350000, 20, 500000),
        Product("SP003", "Bàn phím cơ AKKO", 1200000, 10, 1000000),
        Product("SP004", "Màn hình Samsung", 4500000, 5, 0),
        Product("SP005", "Tai nghe Sony", 2500000, 1, 0)
    ])


def main():
    data = ProductManager()
    load_data(data)
    while True:
        print("""================ MENU ================
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật sản phẩm
4. Xóa sản phẩm
5. Tìm kiếm sản phẩm
6. Thống kê doanh thu
7. Thoát
=====================================""")
        choice = input("Nhập lựa chọn của bạn: ")
        match choice:
            case "1":
                data.show_all()
            case "2":
                data.add_product()
            case "3":
                data.update_product()
            case "4":
                data.delete_product()
            case "5":
                data.search_product()
            case "6":
                data.statistics()
            case "7":
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý sản phẩm!")
                break
            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập lại!")

if __name__ == "__main__":
    main()
