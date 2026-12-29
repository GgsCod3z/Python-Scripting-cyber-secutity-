import requests # It allows Python to send HTTP requests to websites and receive responses.

url = input("Enter url :").strip() # .strip() removes unnecessary spaces from the beginning and end.
response = requests.get(url)

print(f"Status code : {response.status_code}") # Displays the HTTP status code.
print(f"headers :\n {response.headers}") # Displays the HTTP response headers.
print(f"content :\n {response.text}") # Displays the response body as text.

