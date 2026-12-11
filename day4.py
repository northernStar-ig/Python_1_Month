import socket


# Step 1: Reusable function using connect_ex (no try/except needed)
def check_port(ip, port):
    s = socket.socket()
    s.settimeout(2.0)

    result = s.connect_ex((ip, port))  # Returns 0 if open, error code if closed
    s.close()  

    if result == 0:
        return True
    else:
        return False



host = "google.com"
open_ports = []

for port in range(78, 83):
    if check_port(host, port) == True:
        open_ports.append(port)

print("Open ports:", open_ports)