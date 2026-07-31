import requests

BASE_URL = "https://bf5ab38a-199d-4178-85ea-7331d5f95104.serverhub.praktikum-services.ru/"

order_id = 1
courier_id = 2

response = requests.put(
    f"{BASE_URL}/api/v1/orders/accept/{order_id}?courierId={courier_id}"
)

print(response.status_code)
print(response.text)