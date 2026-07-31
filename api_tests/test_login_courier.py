import requests

URL = "https://bf5ab38a-199d-4178-85ea-7331d5f95104.serverhub.praktikum-services.ru/api/v1/courier/login"

body = {
    "login": "starbqa01",
    "password": "1234"
}

response = requests.post(URL, json=body)

print("Method:", response.request.method)
print("Request URL:", response.request.url)
print("Headers:", response.request.headers)
print("Request body:", response.request.body)
print("Status:", response.status_code)
print("Response:", response.text)