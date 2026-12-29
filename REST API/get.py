import requests

response = requests.request(method="get",url="https://api.github.com/events",params={"id": 10})

print(response.text)
print(response.content)
print(response.json())
print(response.headers)
print(response.cookies)
print(response.url)
print(response.status_code)
print(response.encoding)