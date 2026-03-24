import socket
import os
import struct
from icecream import ic
from send_file import send_file

try:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind(("127.0.0.1",9999))
        server.listen(1)
        print("[*]Started Listening on 127.0.0.1:9999")
        client_socket, addr = server.accept()
        print(f"Server connected to {addr}")

        send_file(client_socket,"cute-cat.jpg")

except Exception as error:
    print(f"[Error]: says {error}")
    