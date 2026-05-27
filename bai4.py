'''
(1) Phân tích và thiết kế giải pháp
A. Phân tích Input / Output
1. Input
a) Lựa chọn menu chính
Người dùng nhập:
1, 2, 3 hoặc 4
Kiểu dữ liệu: string
Sau đó dùng match-case hoặc if-elif để xử lý.
b) Mã đơn hàng
Ví dụ:
ge001
Kiểu dữ liệu: string
Cần chuẩn hóa:
strip() → xóa khoảng trắng
upper() → chuyển chữ hoa
Kết quả:
GE001
c) Trạng thái đơn hàng
Ví dụ:
pending
Sau chuẩn hóa:
PENDING
d) Vị trí cần sửa / xóa
Ví dụ:
2
Người dùng nhập từ 1
Python index bắt đầu từ 0
Cần chuyển đổi:
position - 1
2. Output
Hiển thị danh sách
1. GE001 - PENDING
2. GE002 - DELIVERING
Thêm đơn hàng thành công
Thêm đơn hàng thành công!
Sửa thành công
Cập nhật đơn hàng thành công!
Xóa thành công
Đã xóa đơn hàng: GE003 - CANCELLED
Báo lỗi vị trí
Không tồn tại đơn hàng ở vị trí này!
Báo lỗi nhập chữ
Vị trí không hợp lệ!
B. Đề xuất giải pháp
1. Dùng List để lưu dữ liệu
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]
2. Dùng vòng lặp while True
Giúp menu chạy liên tục cho tới khi chọn thoát.
3. Các phương thức cần dùng
append()
Thêm đơn hàng:
order_list.append(order)
pop(index)
Xóa theo vị trí:
deleted_order = order_list.pop(index)
split(" - ")
Tách trạng thái:
parts = order.split(" - ")
strip() và upper()
Chuẩn hóa dữ liệu:
order_code = order_code.strip().upper()
status = status.strip().upper()
4. Kiểm tra dữ liệu hợp lệ
Kiểm tra vị trí
if 0 <= index < len(order_list):
Bắt lỗi nhập chữ
Dùng try-except:
try:
    position = int(input())
except ValueError:
    print("Vị trí không hợp lệ!")
C. Thiết kế thuật toán (Pseudocode)
Khởi tạo order_list
Lặp vô hạn:
    Hiển thị menu chính
    Nhập lựa chọn
    Nếu chọn 1:
        Hiển thị danh sách đơn hàng
    Nếu chọn 2:
        Hiển thị menu cập nhật
        Nếu chọn 1:
            Nhập mã + trạng thái
            Chuẩn hóa
            Ghép chuỗi
            append()
        Nếu chọn 2:
            Nhập vị trí
            Kiểm tra hợp lệ
            Nhập dữ liệu mới
            Gán lại phần tử theo index
        Nếu chọn 3:
            Nhập vị trí
            Kiểm tra hợp lệ
            pop(index)
        Nếu chọn 4:
            Quay lại menu chính
    Nếu chọn 3:
        Duyệt danh sách
        Tách trạng thái
        Đếm số lượng từng trạng thái
    Nếu chọn 4:
        Thoát chương trình
    Ngược lại:
'''
order_list = [
    "GE001 - PENDING",
    "GE002 - DELIVERING",
    "GE003 - CANCELLED"
]

while True: 

    print("\n===== HỆ THỐNG QUẢN LÝ ĐƠN HÀNG GRAB EXPRESS =====")
    print("1. Hiển thị danh sách đơn hàng")
    print("2. Cập nhật danh sách đơn hàng")
    print("3. Thống kê đơn hàng theo trạng thái")
    print("4. Thoát chương trình")

    choice = input("Nhập lựa chọn của bạn:")

    if not(choice.isdigit()): 
        print("Lựa chọn không hợp lệ vui lòng nhập lại")
        continue 
    choice = int(choice)
    match choice : 
        case 1: 
            if len(order_list) == 0: 
                print("danh sách đơn hàng rỗng")
            else: 
                print("Danh sách đơn hàng hiện tại:")
                for index,order in enumerate(order_list,start=1):
                    print(f"{index}:{order}")
        case 2: 
            while True: 
                print("\n----- CẬP NHẬT DANH SÁCH ĐƠN HÀNG -----")
                print("1. Thêm đơn hàng mới")
                print("2. Sửa đơn hàng theo vị trí")
                print("3. Xóa đơn hàng theo vị trí")
                print("4. Quay lại menu chính")

                sub_choice = input("Nhập lựa chọn của bạn:")
                if not(sub_choice.isdigit()): 
                    print("Lựa chọn không hợp lệ vui lòng nhập lại")
                    continue 
                sub_choice = int(sub_choice)
                match sub_choice: 
                    case 1: 
                        new_order = input("Nhập mã đơn hàng mới:")
                        new_order = new_order.strip().upper() + " - TRẠNG_THÁI"
                        order_list.append(new_order)
                        print("Thêm đơn hàng thành công!!!")

                    case 2: 
                        index_update = int(input("Nhập vị trí cần sửa:"))
                        if(index_update < 0 or index_update >= len(order_list)):
                            print("Vị trí cần sửa không hợp lệ vui lòng nhập lại")
                        else: 
                            new_code_order = input("Nhập mã đơn mới:")
                            new_code_order = new_code_order.strip().upper()

                            order_list[index_update-1] = new_code_order

                            print("Cập nhật trạng thái thành công")
                    case 3:
                        index_delete = int(input("Nhập vị trí cần xóa:"))   
                        if(index_delete < 0 or index_delete >= len(order_list)):
                            print("Vị trí cần xóa không hợp lệ vui lòng nhập lại")
                        else: 
                            value_delete = order_list.pop(index_delete)
                            print(f"Giá trị đã xóa là: {value_delete}")

                    
                    case 4: 
                        print("Đã thoát khỏi menu hiện tại")   
        
                        break
        case 3: 
            pending_count = 0
            delivering_count = 0
            completed_count = 0
            cancelled_count = 0


            for order in order_list:
                parts = order.split(" - ")
                status = parts[1]
                if status == "PENDING":
                    pending_count += 1
                elif status == "DELIVERING":
                    delivering_count += 1
                elif status == "COMPLETED":
                    completed_count += 1
                elif status == "CANCELLED":
                    cancelled_count += 1
        case 4: 
            print("Thoát chương trình thành công!!!")
            break 
        case _: 
            print("Lựa chọn không hợp lệ vui lòng nhập lại")
            
                
