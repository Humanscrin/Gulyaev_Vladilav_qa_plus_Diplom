import requests

courier_id = 1
URL = f"https://bf5ab38a-199d-4178-85ea-7331d5f95104.serverhub.praktikum-services.ru/api/v1/courier/{courier_id}"


response = requests.delete(URL)

print("Method:", response.request.method)
print("Request URL:", response.request.url)
print("Headers:", response.request.headers)
print("Request body:", response.request.body)
print("Status:", response.status_code)
print("Response:", response.text)