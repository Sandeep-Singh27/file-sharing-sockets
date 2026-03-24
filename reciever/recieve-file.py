import socket
import struct
from icecream import ic

def recieve_file(sock:socket.socket):
    file_size = b''
    file_recieved_bytes = 0
    bytes_to_be_recieved = struct.calcsize("!q") #8
    bytes_needed_to_recieve = bytes_to_be_recieved #8
    while file_recieved_bytes != bytes_to_be_recieved: #0 != 8
        file_size_data = ic(sock.recv(bytes_needed_to_recieve)) # 8
        file_recieved_bytes += ic(len(file_size_data)) # 8
        bytes_needed_to_recieve -= len(file_size_data) # 0
        file_size += file_size_data # b'\x00....'

    ic(file_size)
    file_size = ic(struct.unpack("!q",file_size))[0]
    print(f"File size to recieve is {file_size}")

    with open("recieved_file.jpg","wb") as recv_file:
        while file_size != 0:
            recieved_file_data = sock.recv(file_size)
            file_size -= len(recieved_file_data)
            recv_file.write(recieved_file_data)
    print("Successfully recieved the File")

if __name__ == "__main__":
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as client_socket:
            client_socket.connect(("127.0.0.1",9999))
            print("Connected Successfully, Soon Getting the file...")
            recieve_file(client_socket)

    except Exception as e:
        print(f"[Error]: {str(e)}")