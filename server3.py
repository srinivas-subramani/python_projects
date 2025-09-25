import socket

# Create a socket object using IPv4 and TCP
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(('localhost', 9999))  # Bind to localhost and port 9999
server.listen(1)  # Listen for 1 connection
print("Server is listening...")

conn, addr = server.accept()  # Accept incoming connection
print(f"Connected to {addr}")
data = conn.recv(1024).decode()  # Receive and decode data
print("Client says:", data)
conn.sendall(b"Welcome Client")  # Send response
conn.close()
