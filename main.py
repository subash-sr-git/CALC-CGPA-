import streamlit as st

st.set_page_config(
    page_title="CGPA Calculator",
    page_icon="📊",
    layout="centered",
    initial_sidebar_state="auto",
    menu_items={
        "Get Help": "https://github.com/Siddhesh-Agarwal/CGPA-Calculator/discussions",
        "Report a bug": "https://github.com/Siddhesh-Agarwal/CGPA-Calculator/issues/new",
        "About": "Simple CGPA calculator",
    },
)


grade_to_point = {
    "O": 10,
    "A+": 9,
    "A": 8,
    "B+": 7,
    "B": 6,
    "C": 5,
}
grades = list(grade_to_point.keys())


def calculate_cgpa(
    grade_points: list[float], credits: list[float], previous_cgpa: float = 0.0, previous_credit: float = 0.0
):
    total_credit = sum(credits) + float(previous_credit)
    if total_credit == 0:
        return 0.0
    total_grade_points = sum(gp * cr for gp, cr in zip(grade_points, credits)) + (previous_cgpa * previous_credit)
    return total_grade_points / total_credit


st.title("CGPA Calculator")

st.markdown("This is a simple CGPA calculator that calculates your CGPA based on your grades and credits")

st.latex(r"CGPA = \frac{\sum_{i=1}^{n} (grade_i * credit_i)}{\sum_{i=1}^{n} credit_i}")

with st.expander("Grade Table"):
    st.markdown(
        """
    | Marks  | Grade | Points |
    | :----: | :---: | :----: |
    | 90-100 | O     | 10     |
    | 80-89  | A+    | 9      |
    | 70-79  | A     | 8      |
    | 60-69  | B+    | 7      |
    | 50-59  | B     | 6      |
    | 40-49  | C     | 5      |
    """
    )

# Move previous semester inputs to the sidebar for a cleaner UI
st.sidebar.header("Previous Record")
previous_cgpa = st.sidebar.number_input(
    label="Previous CGPA",
    help="Enter your CGPA up to the previous semester",
    min_value=0.0,
    value=0.0,
    step=0.01,
)
previous_credit = st.sidebar.number_input(
    label="Previous Credits",
    help="Enter the total credits taken up to the previous semester",
    min_value=0.0,
    value=0.0,
    step=0.5,
)

number_of_subjects = st.number_input(
    label="Number of Subjects",
    help="Enter the number of subjects you are taking this semester",
    min_value=1,
    max_value=20,
    value=5,
)

number_of_subjects = int(number_of_subjects)

grade = [grades[0]] * number_of_subjects
credit = [0.0] * number_of_subjects
for i in range(number_of_subjects):
    st.subheader(f"Subject #{i + 1}")
    cols = st.columns(2)
    grade[i] = cols[0].selectbox(label=f"Grade (Subject {i+1})", options=grades, key=f"grade_{i}")

    credit[i] = float(
        cols[1].number_input(
            label=f"Credit (Subject {i+1})",
            min_value=0.0,
            max_value=10.0,
            value=4.0,
            step=0.5,
            key=f"credit_{i}",
        )
    )


if st.button("Calculate"):
    grade_points = [grade_to_point.get(x, 0) for x in grade]
    sem_gpa = calculate_cgpa(grade_points, credit)
    cum_gpa = calculate_cgpa(grade_points, credit, previous_cgpa, previous_credit)

    st.success(f"Semester GPA: {sem_gpa:.2f}")
    st.success(f"Cumulative GPA: {cum_gpa:.2f}")

    # show a simple table breakdown
    rows = []
    for idx, (g, c, gp) in enumerate(zip(grade, credit, grade_points), start=1):
        rows.append({"Subject": idx, "Grade": g, "Credit": c, "Points": gp})
    st.table(rows)


st.markdown("Made with ❤️ by SUBASH")
