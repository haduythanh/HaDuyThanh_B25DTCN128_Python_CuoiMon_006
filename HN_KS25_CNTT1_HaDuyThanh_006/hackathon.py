from tabulate import tabulate

class MovieTicket:
    def __init__(self, id, customer_name, movie_name, ticket_price, quantity, discount):
        self.id = id
        self.customer_name = customer_name
        self.movie_name = movie_name
        self.ticket_price = ticket_price
        self.quantity = quantity
        self.discount = discount
        self.total_revenue = 0
        self.revenue_type = ""
    
    def calculate_revenue(self):
        self.total_revenue = (self.ticket_price * self.quantity) - self.discount
        return self.total_revenue
    
    def classify_revenue(self):
        if self.total_revenue >= 1000000:
            self.revenue_type = "Rất cao"
        elif self.total_revenue >= 500000:
            self.revenue_type = "Cao"
        elif self.total_revenue >= 200000:
            self.revenue_type = "Trung bình"
        else: 
            self.revenue_type = "Thấp"
        return self.revenue_type

class MovieTicketManager:
    def __init__(self):
        self.tickets = []
    
    def show_all(self):
        if not self.tickets:
            print("Danh sách vé xem phim đang rỗng!")
            return
        
        ticket_list = []
        for i in self.tickets:
            ticket_list.append([i.id, i.customer_name, i.movie_name, i.ticket_price, i.quantity, i.discount, i.total_revenue, i.revenue_type])
        print(tabulate(ticket_list, headers=["Mã vé", "Tên khách hàng", "Tên phim", "Giá một vé", "Số lượng vé", "Giảm giá", "Tổng doanh thu", "Phân loại"], tablefmt="simple"))

    def add_ticket(self):
        while True:
            new_id = input("Nhập mã vé: ").upper().strip()
            if not new_id:
                print("Mã vé không được rỗng")
                continue

            flag = False
            for i in self.tickets:
                if new_id == i.id:
                    flag = True
                    break
            if flag:
                print("Mã vé không được trùng")
                return
            break
        while True:
            new_name = input("Nhập tên khách hàng: ").strip().title()
            if not new_name:
                print("Tên khách hàng không được rỗng")
                continue
            break
        while True: 
            new_movie = input("Nhập tên phim: ").strip().title()
            if not new_movie:
                print("Tên phim không được rỗng")
                continue
            break
        while True:
            try:
                new_ticket_price = int(input("Nhập giá 1 vé: "))
                if new_ticket_price <= 0:
                    print("Giá một vé phải lớn hơn hoặc bằng 0")
                    continue
            except ValueError:
                print("Dữ liệu không hợp lệ!")
            break
        while True: 
            try:
                new_quantity = int(input("Nhập số lượng vé: "))
                if new_quantity < 1 or new_quantity > 100:
                    print("Số lượng vé phải là số nguyên từ 1 đến 100")
                    continue
            except ValueError:
                print("Dữ liệu không hợp lệ!")
            break
        while True:
            try:
                new_discount = int(input("Nhập giảm giá: "))
                if new_discount <= 0:
                    print("Giảm giá phải lớn hơn hoặc bằng 0")
                    continue
            except ValueError:
                print("Dữ liệu không hợp lệ!")
            break

        tickets = MovieTicket(new_id, new_name, new_movie, new_ticket_price, new_quantity, new_discount)

        tickets.calculate_revenue()
        tickets.classify_revenue()

        self.tickets.append(tickets)
        print("Thêm vé xem phim thành công!")
    
    def update_ticket(self):
        search_id = input("Người dùng nhập mã vé cần cập nhật: ")
        flag = False
        for i in self.tickets:
            if search_id == i.id:
                flag = True
                while True:
                    try:
                        new_ticket_price = int(input("Nhập giá 1 vé: "))
                        if new_ticket_price <= 0:
                            print("Giá một vé phải lớn hơn hoặc bằng 0")
                            continue
                    except ValueError:
                        print("Dữ liệu không hợp lệ!")
                    break
                while True: 
                    try:
                        new_quantity = int(input("Nhập số lượng vé: "))
                        if new_quantity < 1 or new_quantity > 100:
                            print("Số lượng vé phải là số nguyên từ 1 đến 100")
                            continue
                    except ValueError:
                        print("Dữ liệu không hợp lệ!")
                    break
                while True:
                    try:
                        new_discount = int(input("Nhập giảm giá: "))
                        if new_discount <= 0:
                            print("Giảm giá phải lớn hơn hoặc bằng 0")
                            continue
                    except ValueError:
                        print("Dữ liệu không hợp lệ!")
                    break

                i.ticket_price = new_ticket_price
                i.quantity = new_quantity
                i.discount = new_discount

                i.calculate_revenue()
                i.classify_revenue()

                print("Cập nhật vé xem phim thành công!")

            break
        if not flag:
            print("Không tìm thấy vé xem phim cần cập nhật!")
    
    def delete_ticket(self):
        search_id = input("Người dùng nhập mã vé cần xóa: ").upper().strip()
        flag = False
        for i in self.tickets:
            if search_id == i.id:
                flag = True
                comfirm = input("Bạn có chắc muốn xóa vé xem phim này không? (Y/N):")
                if comfirm == "y":
                    self.tickets.remove(i)
                    print(" Xóa vé xem phim thành công!")
                elif comfirm == "n":
                    print("Hủy thao tác!")
                else:
                    print("Lựa chọn không hợp lệ")
                break
        if not flag:
            print("Không tìm thấy vé xem phim cần xóa!")
    
    def search_ticket(self):
        search = input("Nhập từ khóa tìm kiếm:  ").strip().title()
        flag = False
        for i in self.tickets:
            if search == i.customer_name or search == i.movie_name:
                print(f"Tên Khách Hàng: {i.customer_name} - Tên Phim: {i.movie_name}")
                flag = True
                break
        if not flag:
            print("Không tìm thấy vé xem phim phù hợp!")


manager = MovieTicketManager()    

while True:
    print("""
================ MENU ================
1. Hiển thị danh sách vé xem phim
2. Thêm vé xem phim mới
3. Cập nhật vé xem phim
4. Xóa vé xem phim
5. Tìm kiếm vé xem phim
6. Thoát
=====================================
""")
    choice = input("Nhập lựa chọn của bạn: ")
    if choice == "1":
        manager.show_all()
    elif choice == "2":
        manager.add_ticket()
    elif choice == "3":
        manager.update_ticket()
    elif choice == "4":
        manager.delete_ticket()
    elif choice == "5":
        manager.search_ticket()
    elif choice == "6":
        print("Thoát chương trình !!")
        break
    else:
        print("Nhập lại lựa chọn của bạn !!")
