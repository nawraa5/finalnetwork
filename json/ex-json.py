import json


data={
    "FirstName":"Nawraa",
    "LastName":"Alshakhoori",
    "Age":21,
    "Previous schools":[{"school_name": "Ghazi","final_grade": 95}],
    "Finished senior": False
}


with open("information.json","w")as file:
    json.dump(data,file,indent=4)


print("we done it scuessfully")