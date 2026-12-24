"""Web version of the CGPA calculator (Streamlit)."""
import streamlit as st

from calculator import GRADE_POINTS, calculate_cgpa

st.set_page_config(page_title="CGPA Calculator", page_icon="🎓")
st.title("CGPA Calculator")

num_subjects = st.number_input("Number of subjects", min_value=1, max_value=60, value=5)

widths = [1, 3, 3]
for column, heading in zip(st.columns(widths), ["S.No.", "Credit", "Grade"]):
    column.markdown(f"**{heading}**")

subjects = []
for number in range(1, num_subjects + 1):
    serial_col, credit_col, grade_col = st.columns(widths, vertical_alignment="center")
    serial_col.write(number)
    credit = credit_col.number_input(
        f"Credit {number}", min_value=1, max_value=20, value=3,
        key=f"credit_{number}", label_visibility="collapsed",
    )
    grade = grade_col.selectbox(
        f"Grade {number}", list(GRADE_POINTS),
        key=f"grade_{number}", label_visibility="collapsed",
    )
    subjects.append((credit, grade))

if st.button("Calculate CGPA", type="primary"):
    st.metric("Your CGPA", f"{calculate_cgpa(subjects):.2f}")
