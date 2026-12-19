d = {
    "Name":"Jay",
    "Age":20,
    "Course":"BCA",
    "City":"Mumbai",
    "College":"ABC College"
}

print("Original Dictionary", d)

print("1.Name", d["Name"])

d["Gender"] = "Male"
print("2.After Adding", d)

d["Age"] = 21
print("3.After Updating", d)

d.pop("City")
print("4.After Removing", d)

print("5.Dictionary Keys", d.keys())