import json

data = '{"name": "Malak", "age": 21}'

result = json.loads(data)

print(result)
print(type(result))