import socket

def connect_to_server():
    """Kết nối đến server TCP"""
    # Tạo socket client
    client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    
    # Thông tin server
    host = '127.0.0.1'  # localhost
    port = 12345
    
    try:
        # Kết nối đến server
        client_socket.connect((host, port))
        print(f"Đã kết nối đến server tại {host}:{port}")
        
        while True:
            # Nhập chuỗi từ người dùng
            message = input("Nhập chuỗi cần chuyển thành chữ hoa (hoặc 'quit' để thoát): ")
            
            if message.lower() == 'quit':
                break
            
            # Gửi chuỗi đến server
            client_socket.send(message.encode('utf-8'))
            
            # Nhận phản hồi từ server
            response = client_socket.recv(1024).decode('utf-8')
            print(f"Phản hồi từ server: {response}")
            
    except ConnectionRefusedError:
        print("Không thể kết nối đến server. Hãy đảm bảo server đang chạy.")
    except Exception as e:
        print(f"Lỗi: {e}")
    finally:
        client_socket.close()
        print("Đã đóng kết nối")

if __name__ == "__main__":
    connect_to_server()
