from grades import calculate_average, get_letter

print("=== Grade Calculator ===")

name = input("Student name: ")

while True:
    try:
        count = int(input("How many subjects? "))
        if count > 0:
            break
        print("Please enter a number greater than zero.")
    except ValueError:
        print("Please enter a valid number.")

marks = []
for i in range(count):
    while True:
        try:
            mark = float(input("Mark for subject " + str(i + 1) + ": "))
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            print("Mark must be between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

average = calculate_average(marks)
letter = get_letter(average)

print()
print("Student:", name)
print("Average:", round(average, 2))
print("Grade:", letter)
