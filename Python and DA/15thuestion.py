import json 
import csv

student = [
    {"id": 1,"name": "Ashwini","age": 45,"city": "Mumbai"},
    {"id": 1,"name": "Dhruv","age": 21,"city": "Pune"},
    {"id": 1,"name": "Shlok","age": 33,"city": "Nashik"}
]

with open("student.json", "w")as json_file:
    json.dump(student, json_file, indent=4)

print("Json File Created.")
with open ("student.csv", "w",newline="") as csv_file:

    fieldnames = ["id","name","age","city"]

    writer = csv.DictWriter(csv_file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(student)

print("CSV File Created.")
      