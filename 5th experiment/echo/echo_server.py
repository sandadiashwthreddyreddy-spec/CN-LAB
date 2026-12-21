import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

host = '127.0.0.1'
port = 5078

server.bind((host, port))
server.listen(1)

print("Echo Server is waiting for connection...")

conn, addr = server.accept()
print("Connected by:", addr)

while True:
    data = conn.recv(1024)
conn.close()
server.close()

print("Server closed.")

conn.close()
server.close()

print("Server closed.")

