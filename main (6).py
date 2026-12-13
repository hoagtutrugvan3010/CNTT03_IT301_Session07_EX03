"""Pharmacity Order Cleanup CLI."""
import don_thuoc

MAIN_MENU = """===== PHARMACITY - ĐƠN ONLINE TRONG NGÀY =====
1. Xem danh sách đơn
2. Nhận đơn
3. Hủy đơn
4. Dọn danh sách
5. Thoát"""

CLEANUP_MENU = "1. Bỏ đơn hủy  2. Gộp đơn trùng liền nhau  3. Đảo thứ tự"


def show_orders(orders):
    if not orders:
        print("Danh sách đơn trống.")
        return
    for position, (code, status, amount) in enumerate(orders, start=1):
        print(f"{position}. {code} | {status} | {amount}")


def read_code():
    """Đọc mã đơn (không phân biệt hoa thường). Trả về None nếu sai dạng."""
    code = input("Mã đơn: ").strip().upper()
    if not don_thuoc.is_valid_code(code):
        print("Mã đơn không hợp lệ.")
        return None
    return code


def read_amount():
    """Đọc số tiền nguyên dương. Trả về None nếu nhập sai."""
    text = input("Số tiền: ").strip()
    try:
        # Chỉ nhận chữ số 0-9: loại "-5", "1.5", "1_000", "abc"
        amount = int(text) if text.isascii() and text.isdigit() else 0
    except ValueError:  # chuỗi số quá dài
        amount = 0
    if amount <= 0:
        print("Số tiền phải là số nguyên dương.")
        return None
    return amount


def receive_order(orders):
    code = read_code()
    if code is None:
        return
    amount = read_amount()
    if amount is None:
        return
    don_thuoc.add_order(orders, code, amount)
    print(f"Đã nhận đơn {code}.")


def cancel(orders):
    code = read_code()
    if code is None:
        return
    cancelled_count = don_thuoc.cancel_order(orders, code)
    if cancelled_count == 0:
        print("Không có đơn để hủy.")
    else:
        print(f"Đã hủy {cancelled_count} đơn.")


def clean_up(orders):
    print(CLEANUP_MENU)
    choice = input("Chọn thao tác: ").strip()
    if choice == "1":
        removed_count = don_thuoc.drop_cancelled(orders)
        print(f"Đã bỏ {removed_count} đơn hủy. Còn {len(orders)} đơn.")
    elif choice == "2":
        merged_count = don_thuoc.merge_duplicates(orders)
        print(f"Đã gộp {merged_count} đơn trùng. Còn {len(orders)} đơn.")
    elif choice == "3":
        don_thuoc.reverse_in_place(orders)
        print("Đã đảo thứ tự danh sách.")
    else:
        print("Thao tác không hợp lệ.")


def main():
    orders = don_thuoc.make_orders()
    actions = {"1": show_orders, "2": receive_order, "3": cancel, "4": clean_up}
    try:
        while True:
            print(MAIN_MENU)
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "5":
                break
            if choice in actions:
                actions[choice](orders)
            else:
                print("Lựa chọn không hợp lệ.")
            print()
    except (EOFError, KeyboardInterrupt):  # hết dữ liệu vào hoặc Ctrl+C
        print()
    print("Tạm biệt!")


if __name__ == "__main__":
    main()
