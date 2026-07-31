import requests

URL = "https://bf5ab38a-199d-4178-85ea-7331d5f95104.serverhub.praktikum-services.ru/api/v1/orders"

body = {
    "firstName": "Naruto",
    "lastName": "Uchiha",
    "address": "Konoha, 142 apt.",
    "metroStation": 9,
    "phone": "+7 800 355 35 35",
    "rentTime": 5,
    "deliveryDate": "2026-07-30",
    "comment": "Saske, come back to Konoha",
    "color": [
        "BLACK"
    ]
}

response = requests.post(URL, json=body)

print("Method:", response.request.method)
print("Request URL:", response.request.url)
print("Headers:", response.request.headers)
print("Request body:", response.request.body)
print("Status:", response.status_code)
print("Response:", response.text)