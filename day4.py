student = {
    "name": "Aman",
    "age": 22,
    "course": "AI"
}
print(student["name"])
print(student["age"])


for key,value in student.items():
    print(key, ":", value)



students = [
    {"name": "A", "marks": 55},
    {"name": "B", "marks": 45},
    {"name": "C", "marks": 65}
]

for s in students:
    if s["marks"] >= 50:
        print(s["name"], "pass")
    else:
        print(s["name"], "fail")



person = {"name": "subhra", "goal": "Japan"}

print("Name:", person["name"])
print("Goal:", person["goal"])