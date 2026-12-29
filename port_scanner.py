import threading
import socket

domain = input("Enter ip address or domain name : ") # taking input from user 
target_ip = socket.gethostbyname(domain) # converting domain name to ip address

print(f"ip address of target is {target_ip}")

def port_scan(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # 
    s.settimeout(1) 

    result = s.connect_ex((ip, port))

    if result == 0:
        print(f"{port} is open")
    else:
        print(f"{port} is closed")

def threaded_scan():
    threads = []
    for port in range(1, 200):
        t = threading.Thread(target=port_scan, args=(target_ip, port))
        t.start()
        threads.append(1)

    for t in threads:
        t.join()

    print("scan is completed...")

threaded_scan()
    