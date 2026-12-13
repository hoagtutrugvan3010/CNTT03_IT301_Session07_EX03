"""Nghiệp vụ đơn thuốc online. Mỗi đơn: [ma_don, trang_thai, so_tien].

Các hàm ở đây không gọi input() hay print().
"""
import re

ORDER_CODE_PATTERN = re.compile(r"PC[0-9]{4}")


def make_orders():
    """Dữ liệu mẫu: 9 đơn, 2 đơn hủy, PC1003 và PC1005 gửi trùng liền nhau."""
    return [
        ["PC1001", "MOI", 120000],
        ["PC1002", "HUY", 85000],
        ["PC1003", "MOI", 230000],
        ["PC1003", "MOI", 230000],
        ["PC1003", "MOI", 230000],
        ["PC1004", "HUY", 50000],
        ["PC1005", "MOI", 175000],
        ["PC1005", "MOI", 175000],
        ["PC1006", "MOI", 99000],
    ]


def is_valid_code(code):
    """Mã đơn đúng dạng: PC + 4 chữ số."""
    return ORDER_CODE_PATTERN.fullmatch(code) is not None


def add_order(orders, code, amount):
    """Thêm một đơn mới vào cuối danh sách."""
    orders.append([code, "MOI", amount])


def cancel_order(orders, code):
    """Chuyển mọi đơn mã `code` đang MOI sang HUY. Trả về số đơn đã hủy."""
    cancelled_count = 0
    for order in orders:
        if order[0] == code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1
    return cancelled_count


def compact(orders):
    """Dồn các đơn MOI lên đầu, giữ nguyên thứ tự, không cắt đuôi.

    Trả về (số đơn MOI, số lần gán phần tử).
    """
    write_index = 0
    assign_count = 0
    for read_index in range(len(orders)):
        if orders[read_index][1] == "MOI":
            orders[write_index] = orders[read_index]
            assign_count += 1
            write_index += 1
    return write_index, assign_count


def drop_cancelled(orders):
    """Bỏ đơn hủy tại chỗ. Trả về số đơn đã bỏ."""
    old_length = len(orders)
    kept_count, _ = compact(orders)
    del orders[kept_count:]  # cắt đuôi đúng một lần
    return old_length - kept_count


def merge_duplicates(orders):
    """Gộp các đơn cùng mã đứng liền nhau, giữ đơn đầu nhóm.

    Trả về số đơn đã gộp.
    """
    old_length = len(orders)
    write_index = 0
    for read_index in range(old_length):
        # Giữ đơn nếu là đơn đầu tiên hoặc khác mã với đơn vừa giữ
        if write_index == 0 or orders[read_index][0] != orders[write_index - 1][0]:
            orders[write_index] = orders[read_index]
            write_index += 1
    del orders[write_index:]
    return old_length - write_index


def reverse_in_place(orders):
    """Đảo thứ tự danh sách bằng hai chỉ số."""
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1
