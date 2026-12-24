# CGPA Calculator

Calculates CGPA from the credit and grade of each subject. Runs in the terminal or as a web app.

## Grade points

| Grade | O | A+ | A | B+ | B | C | F |
|-------|---|----|---|----|---|---|---|
| Point | 10 | 9 | 8 | 7 | 6 | 5 | 0 |

These assume a common 10-point scale; check your college regulations.
The grades Ab, I, W and * are not supported.

**Formula:** CGPA = sum of (credit x grade point) / total credits

## Run

Terminal version:

    python main.py

Web version:

    pip install -r requirements.txt
    streamlit run app.py

## Files

- `calculator.py`: calculation logic
- `main.py`: terminal interface
- `app.py`: web interface
