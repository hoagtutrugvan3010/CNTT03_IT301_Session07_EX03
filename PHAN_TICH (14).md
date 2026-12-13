# Phân tích và thiết kế: sơ đồ ghế CGV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
|xem danh sách đơn | | mã đơn, số lượng|mảng rỗng |
|nhận đơn| tên mã mới, số lượng|mã đơn mới, số lượng|mã k hợp lệ, số lượng <=0|
|hủy đơn|max đơn|xóa đơn với mã tương ứng|mã k tồn tại|
|dọn danh sách|mã đơn|||
|thoát||hẹn gặp lại||

## 2. Luồng chương trình
orders = make_orders()
lặp:
    in menu chính, đọc lựa chọn
    1: in danh sách
    2: đọc mã (sai thì dừng thao tác), đọc số tiền (sai thì dừng thao tác), thêm đơn
    3: đọc mã (sai thì dừng thao tác), hủy, báo số đơn đã hủy
    4: in menu phụ; 1 bỏ hủy | 2 gộp | 3 đảo | khác: báo sai
    5: thoát
    khác: báo sai
hết dữ liệu vào hoặc Ctrl+C: thoát êm

### 3. Sơ đồ tham chiếu; kiểm chứng bằng is

Sai: `grid = [[0] * C] * R` (R hàng cùng trỏ tới một list)

    grid ──> [ •, •, • ]
               │  │  │
               └──┴──┴──> [0, 0, 0, 0]

Đúng: `grid = [[0] * C for _ in range(R)]` (mỗi hàng là một list riêng)

    grid ──> [ •, •, • ]
               │  │  └──> [0, 0, 0, 0]
               │  └─────> [0, 0, 0, 0]
               └────────> [0, 0, 0, 0]

Kiểm chứng (R = 3, C = 4):

    bad = [[0] * 4] * 3
    print(bad[0] is bad[1])      # True
    bad[0][0] = 9
    print(bad[1][0])             # 9: sửa một hàng, hàng khác đổi theo

    good = [[0] * 4 for _ in range(3)]
    print(good[0] is good[1])    # False
    good[0][0] = 9
    print(good[1][0])            # 0

## 4. Công thức chỉ số và Big-O

Trải bảng R x C thành mảng 1 chiều theo hàng (chỉ số từ 0):
`k = r * C + c`, ngược lại `r = k // C`, `c = k % C`.

| Thao tác | Big-O theo R, C | Lý do |
|---|---|---|
| Đọc hoặc ghi `grid[r][c]` | O(1) | truy cập trực tiếp bằng chỉ số |
| Duyệt một hàng | O(C) | hàng có C ô |
| Duyệt một cột | O(R) | mỗi hàng lấy 1 ô |
| Tạo, duyệt hoặc tìm trong cả bảng | O(R·C) | tối đa R·C ô |
| Sao chép nông `grid[:]` | O(R) | chỉ chép R tham chiếu |
| Sao chép từng hàng | O(R·C) | chép mọi ô |
| Chuyển vị | O(R·C) | mỗi ô xử lý một lần |
| Xóa một hàng | O(R) | dịch các tham chiếu hàng phía sau |
| Xóa một cột | O(R·C) | mỗi hàng phải dịch tối đa C ô |


