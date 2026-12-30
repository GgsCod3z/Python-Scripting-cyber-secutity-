import requests
import threading
import queue

domain = input("Enter a domain name: ").strip()
wordlist_file = input("Enter wordlist file path: ")

q = queue.Queue()


def check_directories(domain):
    while not q.empty():
        directory = q.get()

        url = f"https://{domain}/{directory}"

        try:
            response = requests.get(url, timeout=5)

            if response.status_code < 400:
                print(
                    f"[+] Directory found: {url} "
                    f"(Status: {response.status_code})"
                )

        except requests.RequestException:
            pass

        finally:
            q.task_done()


def main():
    try:
        with open(wordlist_file, "r") as f:
            directories = [
                line.strip()
                for line in f.readlines()
                if line.strip() and not line.strip().startswith("#")
            ]

    except Exception as e:
        print(f"Error: {e}")
        return

    for directory in directories:
        q.put(directory)

    threads = []

    for _ in range(10):
        t = threading.Thread(
            target=check_directories,
            args=(domain,)
        )

        t.start()
        threads.append(t)

    for t in threads:
        t.join()

    print("Directory enumeration completed.")


if __name__ == "__main__":
    main()