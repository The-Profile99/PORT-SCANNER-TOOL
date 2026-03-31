import socket
from datetime import datetime

# Common ports list
ports = [21, 22, 23, 25, 53, 80, 110, 139, 143, 443, 445, 8080]

target = input("Enter target IP or domain: ")

try:
    target_ip = socket.gethostbyname(target)
except socket.gaierror:
    print("Invalid target")
    exit()

print(f"\nScanning target: {target_ip}")
print("Time started:", datetime.now())
print("-" * 50)

for port in ports:
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(1)

    result = s.connect_ex((target_ip, port))
    
    if result == 0:
        print(f"[+] Port {port} is OPEN")
    
    s.close()

print("-" * 50)
print("Scan completed.")