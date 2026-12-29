import requests

url = input("enter url :")
cred = {
    "username" : "",
    "password" : "",
}  # The idea is to store information that will be sent to the server.

response = requests.post(url, data=cred)

print(f"status code : {response.status_code}")
print(f"headers :\n {response.headers}")
print(f"content :\n {response.text}")

