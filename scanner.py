import socket
import threading


target = input("Enter a target (like google.com): ")
show_closed = input("Show closed ports? (y/n): ").lower()

try:
    start_port = int(input("Enter start port: "))
    end_port = int(input("Enter end port: "))
except:
    print("Invalid input. Please enter numbers.")
    exit()


if start_port < 1 or end_port > 65535:
    print("Ports must be between 1 and 65535.")
    exit()

if start_port > end_port:
    print("Start port cannot be greater than end port.")
    exit()


print(f"\nScanning {target} from port {start_port} to {end_port}...\n")


def scan_port(port):
    s = socket.socket()
    s.settimeout(0.5)

    try:
        s.connect((target, port))
        print(f"Port {port} is OPEN")

    except:
        if show_closed == "y":
            print(f"Port {port} is CLOSED")

    s.close()


threads = []

for port in range(start_port, end_port + 1):
    thread = threading.Thread(target=scan_port, args=(port,))
    thread.start()
    threads.append(thread)


for thread in threads:
    thread.join()
