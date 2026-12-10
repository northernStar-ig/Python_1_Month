import socket 
def check_port():
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    port = int(input("Enter the port number: "))
    result = s.connect_ex(("localhost", port))
    if result == 0:
        print("The port is open")
    else:
        print("The port is closed")
    s.close()
check_port()
