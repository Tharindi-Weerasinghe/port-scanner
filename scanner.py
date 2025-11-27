import socket

#ask user for input
target = input("Enter the IP address to scan: ")
start_port = int(input("Enter start port: "))
end_port = int(input("Enter end port: "))
print(f"\nScanning {target}...\n")

#start each port in the given range
for port in range(start_port,end_port + 1):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(0.5)
    result = sock.connect_ex((target, port))

    if result == 0:
        print(f"Port {port} is OPEN")

        sock.close()
