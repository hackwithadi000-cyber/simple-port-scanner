import socket

target = input("Enter target IP address: ")

print(f"\nScanning target {target}... - port_scanner.py:5")
print("Please wait...\n - port_scanner.py:6")

for port in range(1, 1025):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    socket.setdefaulttimeout(0.5)
    
    result = s.connect_ex((target, port))
    if result == 0:
        print(f"Port {port} is OPEN - port_scanner.py:14")
    
    s.close()

print("\nScan completed. - port_scanner.py:18")