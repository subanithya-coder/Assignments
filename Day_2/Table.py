 #This displays the data in a Table form

students = []
student = {}

with open("Student.txt", "r") as file:
      for line in file:
           line = line.strip()

           if not line:
              if student:
                 students.append(student)
                 student = {}
              continue

           key, value = line.split(":", 1)
           student[key] = value

        # Add the last student record
      if student:
         students.append(student)

    # Get all unique columns
columns = []

for student in students:
    for key in student.keys():
        if key not in columns:
            columns.append(key)

# Print header

for col in columns:
    print(f"{col:<15}", end="")
print()

print("-" * (15 * len(columns)))


# Print rows
for student in students:
    for col in columns:
        print(f"{str(student.get(col, '')):<15}", end="")
    print()
