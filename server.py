import socket
import threading

def handle_client(client_socket, address):
    """Xử lý kết nối từ một client"""
    print(f"Kết nối từ {address}")
    
    try:
        while True:
            # Nhận dữ liệu từ client
            data = client_socket.recv(1024)
            if not data:
                break
            
            # Giải mã dữ liệu
            message = data.decode('utf-8')
            print(f"Nhận từ {address}: {message}")
            
            # Chuyển ký tự thường thành hoa
            uppercase_message = message.upper()
            
            # Gửi kết quả về client
            response = f"Kết quả: {uppercase_message}"
            client_socket.send(response.encode('utf-8'))
            
    except Exception as e:
        print(f"Lỗi khi xử lý client {address}: {e}")
    finally:
        client_socket.close()
        print(f"Đóng kết nối với {address}")

def start_server():
    """Khởi động server TCP"""
    # Tạo socket server
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Cấu hình để tái sử dụng địa chỉ
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    
    # Bind socket với địa chỉ và port
    host = '127.0.0.1'  # localhost
    port = 12345
    server_socket.bind((host, port))
    
    # Lắng nghe kết nối
    server_socket.listen(5)
    print(f"Server đang lắng nghe tại {host}:{port}")
    print("Nhấn Ctrl+C để dừng server")
    
    try:
        while True:
            # Chấp nhận kết nối từ client
            client_socket, address = server_socket.accept()
            
            # Tạo thread mới để xử lý client
            client_thread = threading.Thread(
                target=handle_client, 
                args=(client_socket, address)
            )
            client_thread.daemon = True
            client_thread.start()
            
    except KeyboardInterrupt:
        print("\nĐang dừng server...")
    finally:
        server_socket.close()
        print("Server đã dừng")

if __name__ == "__main__":
    start_server()
