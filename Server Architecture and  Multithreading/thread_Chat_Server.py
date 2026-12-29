import socket


with socket.socket(socket.AF_INET,socket.SOCK_STREAM) as sock:
    sock.bind('127.0.01',22221)
    sock.listen(1)

    while True:
        conn,address=sock.accept()

        with conn:
            client_name=conn.recv(4096).decode("ascii")


            while True:
             data = conn.recv(4096).decode('ascii')

             if not data or data == 'quit':
              break



             msg=input("SERVER >>")
             conn.sendall(msg.encode("ascii"))
