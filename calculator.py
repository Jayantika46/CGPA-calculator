"""CGPA calculation logic, shared by the terminal and web versions."""

# Assumed 10-point scale. Check these against your college regulations.
GRADE_POINTS = {
    "O": 10,
    "A+": 9,
    "A": 8,
    "B+": 7,
    "B": 6,
    "C": 5,
    "F": 0,
}


def calculate_cgpa(subjects):
    """Return the CGPA for a list of (credit, grade) pairs."""
    total_credits = 0
    total_points = 0
    for credit, grade in subjects:
        total_credits += credit
        total_points += credit * GRADE_POINTS[grade]

    if total_credits == 0:
        raise ValueError("Total credits must be greater than 0.")
    return total_points / total_credits
