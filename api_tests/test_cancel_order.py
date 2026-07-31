import requests

URL = "https://bf5ab38a-199d-4178-85ea-7331d5f95104.serverhub.praktikum-services.ru/api/v1/orders/cancel?track=923670"

response = requests.put(URL)

print("Method:", response.request.method)
print("Request URL:", response.request.url)
print("Headers:", response.request.headers)
print("Status:", response.status_code)
print("Response:", response.text)