import socket

HOST = 'example.com'  
PORT = 80
TARGET = (HOST, PORT)

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.connect(TARGET)
request = f'GET / HTTP/1.1\r\nHost: {HOST}\r\n\r\n'
s.send(request.encode())
response = s.recv(4096)
print('Raw HTTP Response:')
print(response.decode())
s.close()


