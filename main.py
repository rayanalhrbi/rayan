from grades import calculate_average, get_letter

print("=== Grade Calculator ===")

name = input("Student name: ")

count = int(input("How many subjects? "))
while count <= 0:
    print("Please enter a number greater than zero.")
    count = int(input("How many subjects? "))

marks = []
for i in range(count):
    mark = float(input("Mark for subject " + str(i + 1) + ": "))
    while mark < 0 or mark > 100:
        print("Mark must be between 0 and 100.")
        mark = float(input("Mark for subject " + str(i + 1) + ": "))
    marks.append(mark)

average = calculate_average(marks)
letter = get_letter(average)

print()
print("Student:", name)
print("Average:", round(average, 2))
print("Grade:", letter)
