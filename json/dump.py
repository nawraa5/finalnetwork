import json

data={
    "name":"nawraa",
    "age":21,
    "major":"cyber"
}


with open("nawraa.json","w")as file:
    json.dump(data,file,indent=4)


print("data saved successfully")
