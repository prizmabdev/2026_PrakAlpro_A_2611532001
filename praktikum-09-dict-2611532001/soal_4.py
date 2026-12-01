students = input().split()
submitteds = input().split()
sets = {}

for student in submitteds:
    if student in sets:
        sets[student] += 1
    else:
        sets[student] = 1

print(f"Submitted: {len(sets)} students")
print(f"Not submitted: {len(students) - len(sets)}")

for student in students:
    if student not in sets:
        print(student)