# TCP Server

A simple TCP server implemented in Python. This project is a good demonstration of networking and socket programming skills, making it a great addition to a cybersecurity, systems, or scripting student's portfolio.

## Overview

The TCP Server project is a lightweight Python application that creates a TCP server using the built-in `socket` library. The server listens for incoming client connections, establishes a connection, and sends a welcome message to the client. This project can be useful for students learning about networking and socket programming in their cybersecurity, systems, or scripting coursework.

## Key Features

- Uses Python's built-in `socket` library to create a TCP server
- Listens for incoming client connections and establishes a connection
- Sends a welcome message to the connected client

## How to Run

To run the TCP Server project, simply execute the `TCPServer.py` script:

```bash
python TCPServer.py
```

The server will start listening for incoming connections on port 12345. To test the server, you can use a tool like `telnet` or `nc` (netcat) to connect to it:

```bash
telnet localhost 12345
```
or
```bash
nc localhost 12345
```

Upon successful connection, the server will send a welcome message to the client.

## Skills Demonstrated

- Familiarity with Python's `socket` library
- Understanding of TCP/IP networking and socket programming concepts

## Folder Structure

The project has the following folder structure:

```diff
- .gitignore
- TCPServer.py
```

- `.gitignore`: Ignore unnecessary files in Git version control.
- `TCPServer.py`: The main Python script for the TCP server application.