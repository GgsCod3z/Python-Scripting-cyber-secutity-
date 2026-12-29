import threading
import os

ip_list = ["ip 1", "ip 2"] # Enter the list of ips you want to scan

def ping(ip):
    output = os.system(f"ping -c 1 {ip} >/dev/null 2>&1")

    if output == 0:
        print(f"{ip} is reachable")
    else:
        print(f"{ip} is not reachable")

threads = []  # creating an empty list to store thread objects
for ip in ip_list:         # it takes every IP address from our list, one by one.
    t = threading.Thread(target=ping, args=(ip, )) #threading.Thread creates new thread, target=ping tells the thread which command to run, args passes the IP address to the ping function
    t.start() # this starts the thread and runs the ping function in parallel for each IP address
    threads.append(t) # this adds the threads to our thread list so that we can keep track of them and wait for them to finish later.

for t in threads:
    t.join() # this tells python to Wait until this thread finishes executing before continuing.

print("Ping scan completed...")





