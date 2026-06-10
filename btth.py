import logging

logging.basicConfig(
    filename="arena_tickets.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

ticket_db = [
    {"ticket_id": "T01", "buyer_name": "Nguyen Van A", "price": 500.0, "status": "Booked", "seat": ("A", 1)},
    {"ticket_id": "T02", "buyer_name": "Tran Thi B", "price": 300.0, "status": "Cancelled", "seat": ("B", 5)},
    {"ticket_id": "T03", "buyer_name": "Le Van C", "price": 500.0, "status": "Booked", "seat": ("A", 2)}
]


def display_tickets(tickets):
    if len(tickets) == 0:
        print("Hiện chưa có vé nào trong hệ thống.")
        return

    print("\n--- DANH SÁCH VÉ ---")

    for ticket in tickets:
        try:
            seat = ticket["seat"]

            if ticket["status"] == "Cancelled":
                status = "Cancelled [ĐÃ HỦY]"
            else:
                status = ticket["status"]

            print(
                ticket["ticket_id"],
                ticket["buyer_name"],
                ticket["price"],
                f"{seat[0]}-{seat[1]}",
                status
            )

        except KeyError as error:
            print("Lỗi: Một vé đang bị thiếu dữ liệu.")
            logging.error(f"Missing key: {error}")

    logging.info("User viewed ticket list.")


def book_ticket(tickets):
    print("\n--- ĐẶT VÉ MỚI ---")

    ticket_id = input("Nhập mã vé: ")

    for ticket in tickets:
        if ticket["ticket_id"] == ticket_id:
            print("Mã vé đã tồn tại.")
            logging.warning(f"Duplicate ticket ID entered: {ticket_id}")
            return

    buyer_name = input("Nhập tên khách hàng: ")

    while True:
        try:
            price = float(input("Nhập giá vé: "))
            if price <= 0:
                print("Giá vé phải lớn hơn 0.")
                continue
            break
        except ValueError:
            print("Giá vé phải là số.")
            logging.warning("Invalid price input")

    row = input("Nhập khu vực ghế: ")

    while True:
        try:
            seat_number = int(input("Nhập số ghế: "))
            break
        except ValueError:
            print("Số ghế phải là số nguyên.")

    tickets.append({
        "ticket_id": ticket_id,
        "buyer_name": buyer_name,
        "price": price,
        "status": "Booked",
        "seat": (row, seat_number)
    })

    print("Đặt vé thành công.")
    logging.info(f"Booked new ticket {ticket_id} for {buyer_name}")


def change_seat(tickets):
    ticket_id = input("Nhập mã vé cần đổi chỗ: ")

    for ticket in tickets:

        if ticket["ticket_id"] == ticket_id:

            row = input("Nhập khu vực mới: ")

            while True:
                try:
                    seat_number = int(input("Nhập số ghế mới: "))
                    break
                except ValueError:
                    print("Số ghế phải là số nguyên.")

            ticket["seat"] = (row, seat_number)

            print("Đổi chỗ thành công.")
            logging.info(
                f"Seat changed for ticket {ticket_id}"
            )
            return

    print("Không tìm thấy vé.")
    logging.warning(
        f"Change seat failed - Ticket {ticket_id} not found"
    )


def cancel_ticket(tickets):
    ticket_id = input("Nhập mã vé cần hủy: ")

    for ticket in tickets:

        if ticket["ticket_id"] == ticket_id:

            if ticket["status"] == "Cancelled":
                print("Vé đã bị hủy trước đó.")
                return

            ticket["status"] = "Cancelled"

            print("Hủy vé thành công.")
            logging.warning(
                f"Ticket {ticket_id} has been cancelled."
            )
            return

    print("Không tìm thấy vé.")
    logging.warning(
        f"Cancel ticket failed - Ticket {ticket_id} not found"
    )


def calculate_total_revenue(ticket_list):
    total = 0.0

    for ticket in ticket_list:
        if ticket["status"] == "Booked":
            total += ticket["price"]

    return total


def calculate_revenue(tickets):

    booked = 0
    cancelled = 0

    for ticket in tickets:
        if ticket["status"] == "Booked":
            booked += 1
        else:
            cancelled += 1

    try:
        revenue = calculate_total_revenue(tickets)
    except KeyError as error:
        print("Lỗi: Thiếu dữ liệu doanh thu.")
        logging.error(f"Missing key: {error}")
        revenue = 0.0

    print("\n--- BÁO CÁO DOANH THU ---")
    print("Tổng vé đã đặt:", booked)
    print("Tổng vé đã hủy:", cancelled)
    print("Tổng doanh thu:", revenue)

    logging.info(
        f"Revenue report generated. Total: {revenue}"
    )


if __name__ == "__main__":

    while True:

        print("\n=== HỆ THỐNG QUẢN LÝ VÉ ===")
        print("1. Xem vé")
        print("2. Đặt vé")
        print("3. Đổi chỗ")
        print("4. Hủy vé")
        print("5. Báo cáo doanh thu")
        print("6. Thoát")

        choice = input("Chọn: ")

        if choice == "1":
            display_tickets(ticket_db)

        elif choice == "2":
            book_ticket(ticket_db)

        elif choice == "3":
            change_seat(ticket_db)

        elif choice == "4":
            cancel_ticket(ticket_db)

        elif choice == "5":
            calculate_revenue(ticket_db)

        elif choice == "6":
            logging.info("Ticket management system closed.")
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ.")