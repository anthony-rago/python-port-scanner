# Python Port Scanner

A multithreaded TCP port scanner written in Python.

This project scans a target host for open ports within a user-defined range using Python sockets and threading.

---

## Features

- Scan custom port ranges
- Multithreaded scanning for faster performance
- Optional display of closed ports
- Input validation for port ranges
- Graceful interruption handling (Ctrl + C)

---

## Technologies Used

- Python
- socket module
- threading module

---

## How to Run

1. Make sure Python is installed
2. Run the script:

```bash
python scanner.py
```

3. Enter:
- Target host/IP
- Start port
- End port

---

## Example

```text
Enter a target: google.com
Enter start port: 75
Enter end port: 85

Port 80 is OPEN

Scan complete.
```

---

## What I Learned

While building this project, I practiced:

- Python fundamentals
- Networking concepts
- TCP port scanning
- Exception handling
- Multithreading
- User input validation