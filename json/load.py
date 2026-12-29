import json

with open("student.json","r")as file:
    result=json.load(file)


    print(result)