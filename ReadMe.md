This repo has python code to send file from one socket to another
- ./sender/file-sharing-server.py listens on a host,port and sends file's binary when a socket connects to it.
- ./reciever/recieve-file.py connects to the listening port and get file's binary.