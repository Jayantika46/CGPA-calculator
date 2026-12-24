"""Terminal version of the CGPA calculator."""
from calculator import GRADE_POINTS, calculate_cgpa


def ask_positive_int(prompt):
    """Keep asking until the user enters a whole number above 0."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            value = 0
        if value > 0:
            return value
        print("Please enter a whole number greater than 0.")


def ask_grade():
    """Keep asking until the user enters a known grade."""
    while True:
        grade = input("Enter subject grade : ").strip().upper()
        if grade in GRADE_POINTS:
            return grade
        print("Valid grades:", ", ".join(GRADE_POINTS))


def main():
    print("CGPA CALCULATOR")
    num_subjects = ask_positive_int("Enter the no. of subjects : ")

    subjects = []
    for number in range(1, num_subjects + 1):
        print(f"\nSubject {number}")
        credit = ask_positive_int("Enter subject credit : ")
        subjects.append((credit, ask_grade()))

    print(f"\nYour CGPA is: {calculate_cgpa(subjects):.2f}")


if __name__ == "__main__":
    main()
