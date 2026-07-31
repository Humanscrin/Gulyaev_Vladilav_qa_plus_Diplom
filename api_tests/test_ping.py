import requests

url = "https://bf5ab38a-199d-4178-85ea-7331d5f95104.serverhub.praktikum-services.ru/api/v1/ping"

response = requests.get(url)

print(response.status_code)
print(response.text)