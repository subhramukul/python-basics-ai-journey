



students = [
    {"name": "Subhra", "marks": 70},
    {"name": "Arayan", "marks": 45},
    {"name": "Ashis", "marks": 88}
]

file = open("results.txt", "w")

for s in students:
    if s["marks"] >= 50:
        file.write(s["name"] + " : pass\n")
    else:
        file.write(s["name"] + " : fail\n")

file.close()