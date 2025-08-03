# TCP Server/Client - Chuyển ký tự thường thành hoa

Chương trình TCP đơn giản để chuyển đổi chuỗi ký tự thường thành chữ hoa thông qua kết nối mạng.

## Cách sử dụng

### 1. Khởi động Server
```bash
python server.py
```
Server sẽ lắng nghe tại địa chỉ `127.0.0.1:12345`

### 2. Khởi động Client
Mở terminal mới và chạy:
```bash
python client.py
```

### 3. Sử dụng
- Client sẽ kết nối đến server
- Nhập chuỗi cần chuyển thành chữ hoa
- Server sẽ xử lý và trả về kết quả
- Gõ `quit` để thoát

## Ví dụ sử dụng

**Client:**
```
Đã kết nối đến server tại 127.0.0.1:12345
Nhập chuỗi cần chuyển thành chữ hoa (hoặc 'quit' để thoát): hello world
Phản hồi từ server: Kết quả: HELLO WORLD
Nhập chuỗi cần chuyển thành chữ hoa (hoặc 'quit' để thoát): python programming
Phản hồi từ server: Kết quả: PYTHON PROGRAMMING
```

**Server:**
```
Server đang lắng nghe tại 127.0.0.1:12345
Nhấn Ctrl+C để dừng server
Kết nối từ ('127.0.0.1', 54321)
Nhận từ ('127.0.0.1', 54321): hello world
Nhận từ ('127.0.0.1', 54321): python programming
```

## Tính năng

- **Multi-threading**: Server có thể xử lý nhiều client đồng thời
- **UTF-8 encoding**: Hỗ trợ tiếng Việt và các ký tự đặc biệt
- **Error handling**: Xử lý lỗi kết nối và dữ liệu
- **Graceful shutdown**: Đóng kết nối an toàn

## Yêu cầu

- Python 3.6+
- Không cần cài đặt thêm thư viện (chỉ sử dụng thư viện chuẩn) 