import json

data = {"name": "Malak", "age": 21}

result = json.dumps(data, indent=4 , allow_nan=True , sort_keys=True , separators=(',',';'))

print(result)