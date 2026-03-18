# 1
students = {"Ali": 85,
            "Vali": 90,
            "Hasan": 78,
            "Husan": 92}

maxx = max(students, key=students.get)
print(maxx)

# 2
sales = {"apples": 50,
         "oranges": 75,
         "bananas": 30,
         "pears": 45}

sus =  sum(sales.values())
print(f"sales yig'indisi: {sus}")

# 3
grades = {"Math": 80,
          "Physics": 75,
          "Chemistry": 85,
          "Biology": 90}


for a, v in grades.items():
    if v > 75:
        print(a)

# 4
inventory = {"pen": 10,
             "pencil": 20,
             "notebook": 15,
             "eraser": 5}

maxx = min(inventory.values())

maxx1 = min(inventory, key=inventory.get)

print(f"qiymat: {maxx, maxx1}")

# 5
products = {"A": 100,
            "B": 200,
            "C": 150,
            "D": 250}


orta = len(products)
print(orta / 2)

# 6
d = dict()
d['x'] = 10
d['y'] = 20
d['z'] = 30

print(d)

# 7
d = {"a": 5,
     "b": 10}

d['c'] = 15
d['d'] = 20

print(d)

# 8
d = dict(name="Ali",
         age=20)

d["age"] = 25
print(d)

# 9
d1 = {"x": 1, "y": 2}
d2 = {"y": 3, "z": 4}

result = d1.copy()
result.update(d2)

print(result)

# 10
grades = {"Math": 80, "Physics": 90, "Chemistry": 85}
for subject in grades.keys():
    print(subject)

# 11
grades = {"Math": 80, "Physics": 90, "Chemistry": 85}
total = sum(grades.values())
print(f"Ballar: {list(grades.values())}")
print(f"Yig'indi: {total}")

# 12
grades = {"Math": 80, "Physics": 90, "Chemistry": 85}
for subject, score in grades.items():
    status = "- Excellent" if score > 85 else ""
    print(f"{subject}: {score} {status}")

# 13
inventory = {"pen": 10,
             "pencil": 20,
             "notebook": 15}

if  inventory.get('erase'):
    print("bor")
else:
    print("yo'q")

# 14
scores = {"Ali": 85, "Vali": 90, "Hasan": 78}
for name, score in scores.items():
    print(f"{name} scored {score} points")

# 15
students = {"Ali": [85, 90], "Vali": [78, 88], "Hasan": [92, 95]}
averages = {}
for name, grades in students.items():
    averages[name] = sum(grades) / len(grades)
print(averages)

# 16
inventory = {"pens": [10, 15], "pencils": [5, 10], "notebooks": [20, 25]}
print("\nInventar miqdori:")
for item, counts in inventory.items():
    print(f"{item}: {sum(counts)}")

# 17
grades = {"Math": [80, 85, 90], "Physics": [70, 75, 80]}
print("\nEng yuqori ballar:")
for subject, points in grades.items():
    print(f"{subject}: {max(points)}")

# 18
students_exam = {"Ali": [85, 90, 95], "Vali": [70, 75, 80]}
print("\nImtihon natijalari:")
for name, points in students_exam.items():
    result = "Passed" if sum(points) > 250 else "Failed"
    print(f"{name}: {result}")

# 19
scores_complex = {"Ali": [10, 20], "Vali": [5, 15], "Hasan": [20, 25]}
print("\nTalabalar darajasi:")
for name, points in scores_complex.items():
    avg = sum(points) / len(points)
    grade = "A" if avg > 15 else "B"
    print(f"{name}: {grade}")
