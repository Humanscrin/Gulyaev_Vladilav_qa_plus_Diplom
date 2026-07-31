import requests

BASE_URL = "https://bf5ab38a-199d-4178-85ea-7331d5f95104.serverhub.praktikum-services.ru/"

response = requests.get(
    f"{BASE_URL}/api/v1/stations/search?s=Бульвар Адмирала Ушакова"
)

print(response.status_code)
print(response.text)