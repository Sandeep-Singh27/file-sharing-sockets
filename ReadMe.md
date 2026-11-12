# File Sharing Using Python Sockets

A Python-based file-sharing application that demonstrates TCP socket programming through a client-server architecture. It allows a sender to transmit files to a receiver over a TCP connection, handling file metadata and binary data transfer.

## Overview

The repository contains two independent components:

- **Sender (Server):** Listens for incoming client connections and transmits the selected file.
- **Receiver (Client):** Connects to the sender, receives the file metadata and binary contents, and reconstructs the file locally.

The sender first transmits the file size as an 8-byte binary header, followed by the actual file contents in chunks. The receiver uses the transmitted size to determine when the complete file has been received.

## Architecture

```text
           SENDER (SERVER)                  RECEIVER (CLIENT)
         ┌──────────────────┐              ┌──────────────────┐
         │                  │              │                  │
         │  Create Socket   │              │  Create Socket   │
         │        │         │              │        │         │
         │  Bind to Port    │              │  Connect to      │
         │     9999         │              │  Server:9999     │
         │        │         │              │        │         │
         │     Listen       │              │        │         │
         │        │         │              │        │         │
         │     Accept ◄─────┼──────────────┼── Connect        │
         │        │         │              │        │         │
         │  Send File Size  ├─────────────►│  Receive Size    │
         │        │         │              │        │         │
         │  Send Binary     ├─────────────►│  Receive Binary  │
         │  File Chunks     │     TCP      │  File Chunks     │
         │        │         │              │        │         │
         │      Close       │              │  Save File       │
         │                  │              │        │         │
         └──────────────────┘              │      Close       │
                                           └──────────────────┘
```

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core implementation |
| Socket | TCP client-server communication |
| struct | Binary serialization of file metadata |
| os | File operations and size retrieval |
| IceCream | Debugging |

## Project Structure

```text
file-sharing-sockets/
│
├── sender/
│   ├── file-sharing-server.py   # TCP server and connection handler
│   ├── send_file.py             # File metadata and binary transmission
│   └── cute-cat.jpg             # Example file to transfer
│
├── reciever/
│   └── recieve-file.py          # TCP client and file reconstruction
│
├── .gitignore
└── ReadMe.md
```
