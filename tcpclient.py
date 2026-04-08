import socket #library penghubung antar alamat address ee

MOST = '127.0.0.1'
PORT = 65437

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.connect((MOST, PORT))
    s.sendall(b'Hello, world')
    data = s.recv(1024)

print(f"[CLIENT] Diterima: {data.decode()}")

     