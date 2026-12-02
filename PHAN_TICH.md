# Phân tích và thiết kế: sổ quỹ Circle K

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Lựa chọn, số giao dịch k | Danh sách giao dịch kèm số dư hoặc k giao dịch gần nhất | Số giao dịch phải là số nguyên dương |
| 2 | Loại giao dịch (chuỗi), số tiền (số nguyên dương) | Mã giao dịch mới và số dư | Sai loại giao dịch, sai số tiền hoặc không đủ tiền trong quỹ |
| 3 (2 báo cáo) | Lựa chọn (chuỗi) | Tổng thu, tổng chi, số dư hoặc top 3 khoản chi | Lựa chọn không hợp lệ |
| 4 | Không cần nhập | Bảng đo thời gian và bộ nhớ | Không có |
| Menu chính, menu phụ | Lựa chọn (chuỗi) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ |

## 2. Luồng chương trình
- Khởi tạo sổ quỹ bằng hàm make_book()
- Hiển thị menu và nhập lựa chọn
- Gọi hàm tương ứng với chức năng được chọn
- Kiểm tra dữ liệu nhập, nếu sai thì thông báo lỗi
- Sau khi thực hiện xong, quay lại menu chính
- Khi chọn 5, in số dư cuối ca và thoát chương trình

## 3. Hai cách tính số dư từng dòng

| Cách | Số phép cộng/trừ với n giao dịch | Big-O | Ước tính với 40.000 |
|---|---|---|---|
| Cộng lại từ đầu cho mỗi dòng | n(n+1)/2 | O(n²) | 800.020.000 phép tính |
| Một lượt duyệt | n | O(n) | 40.000 phép tính |

Cách cộng lại từ đầu có số phép tính nhiều gấp 20.000,5 lần so với cách duyệt một lượt
Với thời gian đo được là 4,90 ms cho 40.000 giao dịch, ước tính cách cộng lại từ đầu mất khoảng 98 giây nếu chi phí mỗi phép tính tương đương nhau
Cách duyệt một lượt giúp tiết kiệm thời gian và phù hợp khi số lượng giao dịch lớn

## 4. Số đo trên máy của bạn
Phiên bản Python: 3.13.13
Máy đo: MacBook Air Intel

| n | Tính số dư (ms) | getsizeof list sổ (byte) |
|---|---|---|
| 20.000 | 1,74 | 173016 |
| 40.000 | 4,90 | 351064 |
| 80.000 | 6,68 | 711960 |

Nhận xét:
- Từ 20.000 lên 40.000 giao dịch, thời gian tăng khoảng 2,8 lần, bộ nhớ tăng 2,03 lần
- Từ 40.000 lên 80.000 giao dịch, thời gian tăng khoảng 1,4 lần, bộ nhớ tăng 2,03 lần
- Hàm tính số dư có độ phức tạp O(n)
- Thời gian chạy có thể thay đổi giữa các lần đo
- sys.getsizeof() chỉ tính kích thước list bên ngoài, không tính các list con