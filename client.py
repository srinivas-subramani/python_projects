import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(('localhost', 9999))
client.sendall(b"Hello Server")
data = client.recv(1024).decode()
print("Server replied:", data)
client.close()
