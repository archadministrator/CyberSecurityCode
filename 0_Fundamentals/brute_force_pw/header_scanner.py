import requests

url = "http://localhost:3000/rest/user/whoami"

response = requests.get(url)
print(response.text)
