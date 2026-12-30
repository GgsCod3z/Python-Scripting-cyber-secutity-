import requests
import queue
import threading

subdomains = ["admin", "store", "blog", "shop", "mail"]

q = queue.Queue()


def check_subdomain(domain):
    while True:
        try:
            sub = q.get_nowait()
        except queue.Empty:
            break

        url = f"https://{sub}.{domain}"

        try:
            response = requests.get(url, timeout=3)

            if response.status_code < 400:
                print(f"(+) Subdomain discovered: {url}")

        except requests.RequestException:
            pass

        finally:
            q.task_done()


def main():
    domain = input("Enter domain name: ").strip()

    for sub in subdomains:
        q.put(sub)

    threads = []

    for i in range(10):
        t = threading.Thread(target=check_subdomain, args=(domain,))
        t.daemon = True
        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print("Subdomain enumeration completed...")


if __name__ == "__main__":
    main()