import socket

my_name = input('Enter client name:')

sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect(("127.0.0.1", 22221))

sock.sendall(my_name.encode("ascii"))

msg = input(f'{my_name}>>')
sock.sendall(msg.encode('ascii'))

data = sock.recv(4096).decode('ascii')
sock.close()

print(data)