import socket
from icecream import ic
import os
import struct

def send_file(sock:socket.socket, filename:str):
    try:
        file_size = os.path.getsize(f'./{filename}')
        ic(type(file_size))
        print(f"OS says file size is {file_size}")
        file_size_bytes = ic(struct.pack("!q",file_size))
        sock.sendall(file_size_bytes)
        print("Successfully sent file size")

        with open(f'{filename}','rb') as send_file:
            while chunk:= send_file.read(1024):
                sock.send(chunk)
        print("Successfully sent the message")


    except Exception as e:
        print(f"[Error]: {str(e)}")