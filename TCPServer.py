#!/usr/bin/env python3
# Assignment 10 - TCP Server with MD5 Hash

import socket
import sys
import hashlib

print("Server Starting Up\n")

PORT = 5555  # Port to listen on

try:
    # Create a socket
    serverSocket = socket.socket()

    # Get local host name
    localHost = socket.gethostname()

    # Bind socket to local host and port
    serverSocket.bind((localHost, PORT))

    # Listen for connections
    serverSocket.listen(1)
    print("Waiting for Connection Request on PORT", PORT)

    # Accept connection
    conn, client = serverSocket.accept()
    print("Connection Received from Client:", client)

    # Communicate with client
    while True:
        buffer = conn.recv(2048)
        if not buffer:
            break  # client disconnected

        message = buffer.decode("utf-8", errors="replace")
        print("\nReceived Message :", message)

        # Create MD5 hash
        md5obj = hashlib.md5()
        md5obj.update(buffer)
        hash_value = md5obj.hexdigest()

        print("MD5 Hash        :", hash_value)

        # Send hash back to client
        conn.sendall(hash_value.encode("utf-8"))

except Exception as err:
    sys.exit(err)
