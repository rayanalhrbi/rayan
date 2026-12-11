# functions for calculating student grades


def calculate_average(marks):
    total = 0
    for mark in marks:
        total = total + mark
    return total / len(marks)


def get_letter(average):
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "F"
