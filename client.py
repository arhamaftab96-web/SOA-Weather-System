import requests

url = "http://127.0.0.1:8000/weather"

data = {
    "temperatures": [25, 30, 28, 35, 32]
}

response = requests.post(url, json=data)

print("Server Response:")
print(response.json())