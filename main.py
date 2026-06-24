class RestaurantBill:
    def __init__(self, bill_id: str, customer_name: str, table_number: int, food_amount: float,
                 vat_rate: float = 10.0, service_fee: float = 0.0, discount: float = 0.0):
        self.id = bill_id
        self.customer_name = customer_name
        self.table_number = table_number
        self.food_amount = float(food_amount)
        self.vat_rate = float(vat_rate)
        self.service_fee = float(service_fee)
        self.discount = float(discount)

        self.vat = 0.0
        self.total_bill = 0.0
        self.bill_type = ""

        self.calculate_total_bill()
        self.classify_bill()

    def calculate_total_bill(self):
        self.vat = self.food_amount * (self.vat_rate / 100.0)
        self.total_bill = self.food_amount + self.vat + self.service_fee - self.discount

    def classify_bill(self):
        if self.total_bill < 500_000:
            self.bill_type = "Nhỏ"
        elif self.total_bill < 2_000_000:
            self.bill_type = "Trung bình"
        elif self.total_bill < 5_000_000:
            self.bill_type = "Lớn"
        else:
            self.bill_type = "VIP"


class RestaurantBillManager:
    def __init__(self):
        self.bills: list[RestaurantBill] = []

    def find_by_id(self, bill_id: str):
        for bill in self.bills:
            if bill.id == bill_id:
                return bill
        return None

    # Hiển thị
    def show_all(self):
        if not self.bills:
            print("Không có hóa đơn nào.")
            return

        header = (f{"Mã hóa đơn":<12} + " | " + f{"Tên khách hàng":<25} + " | " + f{"Số bàn":<6} + " | "
                  + f{"Tiền món ăn":<14} + " | " + f{"VAT(%)":<7} + " | " + f{"Phí dịch vụ":<12} + " | "
                  + f{"Giảm giá":<10} + " | " + f{"Tổng tiền":<14} + " | Phân loại")
        print(header)

        for bill in self.bills:
            print(f"{bill.id:<12} | {bill.customer_name:<25} | {bill.table_number:<6} | {bill.food_amount:,.2f} VND  | {bill.vat_rate:<7.2f} | {bill.service_fee:,.2f} VND  | {bill.discount:,.2f} VND  | {bill.total_bill:,.2f} VND  | {bill.bill_type}")

    # Thêm hóa đơn mới
    def add_bill(self):
        try:
            bill_id = input("Nhập vào mã hóa đơn: ").strip()
            if not bill_id:
                print("Mã hóa đơn không được để trống!")
                return
            if self.find_by_id(bill_id):
                print("Mã hóa đơn đã tồn tại!")
                return

            name = input("Nhập vào tên khách hàng: ").strip()
            if not name:
                print("Tên khách hàng không được để trống")
                return

            table_number_str = input("Nhập vào số bàn ăn: ").strip()
            table_number = int(table_number_str) if table_number_str else 0
            if table_number <= 0:
                print("Số bàn phải là số nguyên dương")
                return

            food_amount = float(input("Nhập vào tổng số tiền món ăn (VND): "))
            if food_amount <= 0:
                print("Tổng số tiền phải lớn hơn 0")
                return

            service_fee = float(input("Nhập vào tổng số tiền phí dịch vụ (VND): "))
            if service_fee < 0:
                print("Số tiền dịch vụ không hợp lệ")
                return

            vat_rate = float(input("Nhập vào tỉ lệ VAT (%): "))
            if vat_rate < 0:
                print("Tỉ lệ VAT không hợp lệ")
                return

            discount = float(input("Nhập vào số tiền giảm giá (VND): "))
            if discount < 0:
                print("Số tiền giảm giá không hợp lệ")
                return

            bill = RestaurantBill(bill_id, name, table_number, food_amount, vat_rate, service_fee, discount)
            self.bills.append(bill)
            print("Thêm hóa đơn thành công.")
        except ValueError:
            print("Dữ liệu không hợp lệ. Vui lòng nhập đúng định dạng số.")

    def update_bill(self):
        bill_id = input("Nhập mã hóa đơn cần cập nhật: ").strip()
        bill = self.find_by_id(bill_id)
        if not bill:
            print("Không tìm thấy hóa đơn.")
            return

        print("Nhấn Enter để bỏ qua trường (giữ nguyên giá trị cũ)")
        new_name = input(f"Tên khách hàng ({bill.customer_name}): ").strip()
        if new_name:
            bill.customer_name = new_name

        table_number_str = input(f"Số bàn ({bill.table_number}): ").strip()
        if table_number_str:
            try:
                tn = int(table_number_str)
                if tn > 0:
                    bill.table_number = tn
                else:
                    print("Số bàn không hợp lệ, giữ nguyên.")
            except ValueError:
                print("Số bàn phải là số nguyên, giữ nguyên.")

        try:
            fa = input(f"Tiền món ăn ({bill.food_amount}): ").strip()
            if fa:
                bill.food_amount = float(fa)

            sf = input(f"Phí dịch vụ ({bill.service_fee}): ").strip()
            if sf:
                bill.service_fee = float(sf)

            vat = input(f"Tỉ lệ VAT (%) ({bill.vat_rate}): ").strip()
            if vat:
                bill.vat_rate = float(vat)

            disc = input(f"Giảm giá ({bill.discount}): ").strip()
            if disc:
                bill.discount = float(disc)
        except ValueError:
            print("Dữ liệu số không hợp lệ. Hủy cập nhật các trường số.")

        bill.calculate_total_bill()
        bill.classify_bill()
        print("Cập nhật hóa đơn thành công.")

    # Tìm bill
    def search_bill(self):
        keyword = input("Nhập mã hóa đơn hoặc tên khách hàng cần tìm: ").strip().lower()
        if not keyword:
            print("Từ khóa tìm kiếm không được để trống")
            return

        result = []
        for bill in self.bills:
            if keyword in bill.id.lower() or keyword in bill.customer_name.lower():
                result.append(bill)

        if not result:
            print("Không tìm thấy hóa đơn!")
            return

        for bill in result:
            print(f"- {bill.id}: {bill.customer_name} | Bàn {bill.table_number} | Tổng: {bill.total_bill:,.2f} VND | {bill.bill_type}")

    # Xóa bill
    def delete_bill(self):
        bill_id = input("Nhập mã hóa đơn cần xóa: ").strip()
        bill = self.find_by_id(bill_id)
        if not bill:
            print("Không tìm thấy hóa đơn.")
            return

        confirm = input(f"Bạn có chắc muốn xóa hóa đơn '{bill_id}' của {bill.customer_name}? (y/N): ").strip().lower()
        if confirm == 'y':
            self.bills.remove(bill)
            print("Xóa hóa đơn thành công.")
        else:
            print("Hủy xóa.")


def main():
    manager = RestaurantBillManager()

    while True:
        print("================MENU================")
        print("1. Hiển thị danh sách hóa đơn bàn ăn")
        print("2. Thêm hóa đơn mới")
        print("3. Cập nhật hóa đơn")
        print("4. Xóa hóa đơn")
        print("5. Tìm kiếm hóa đơn")
        print("6. Thoát")
        print("====================================")

        choice = input("Nhập vào chức năng muốn sử dụng (1-6): ").strip()
        if choice == '1':
            manager.show_all()
        elif choice == '2':
            manager.add_bill()
        elif choice == '3':
            manager.update_bill()
        elif choice == '4':
            manager.delete_bill()
        elif choice == '5':
            manager.search_bill()
        elif choice == '6':
            print("Thoát chương trình. Tạm biệt!")
            break
        else:
            print("Vui lòng nhập đúng định dạng (1-6)!")


if __name__ == "__main__":
    main()