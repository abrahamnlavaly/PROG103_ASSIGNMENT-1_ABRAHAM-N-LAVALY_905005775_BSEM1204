# Simple Attendance System

total_classes = float(input("Enter total number of classes: "))

names = []
percentages = []
eligible = 0

while True:
    name = input("Enter student name: ")
    attended = float(input("Enter classes attended: "))

    percent = (attended / total_classes) * 100

    names.append(name)
    percentages.append(percent)

    # Changed from 75 to 50
    if percent >= 50:
        eligible += 1

    more = input("Add another student? (yes/no): ")
    if more != "yes":
        break

print("\n--- Student Results ---")
10
total = 0
for i in range(len(names)):
    print(names[i], "-", percentages[i], "%")

    # Changed here too
    if percentages[i] >= 50:
        print("Eligible")
    else:
        print("Not Eligible")

    total += percentages[i]

average = total / len(names)

print("\nAverage:", average, "%")
print("Total Students:", len(names))
print("Eligible Students:", eligible)