import threading 
import os 

ip_list = ["ip 1", "ip2"] # Enter the list of ips you want to scan

def ping(ip):
    output = os.system(f"ping -c 1 {ip} >/dev/null 2>&1") # for running the command (/dev/null 2>&1 is used to suppress the output)

    if output == 0:
        print(f"{ip} is up")
    else:
        print(f"{ip} is down")

for ip in ip_list:  # for pinging each ip present in the list
    ping(ip)  

