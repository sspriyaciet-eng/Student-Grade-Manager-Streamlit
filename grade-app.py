
import streamlit as st
import pandas as pd

# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Student Grade Manager",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Student Grade Manager")
st.write("Add students, calculate grades and view class performance.")

# --------------------------------
# 2. SESSION STATE
# --------------------------------

if "students" not in st.session_state:
    st.session_state.students = []

# --------------------------------
# 3. GRADING FUNCTION
# --------------------------------

def get_grade(mark):

    if mark >= 90:
        return "A"

    elif mark >= 80:
        return "B"

    elif mark >= 70:
        return "C"

    elif mark >= 60:
        return "D"

    else:
        return "F"

# --------------------------------
# 4. ADD STUDENT FORM
# --------------------------------

st.header("Add New Student")

with st.form("add_student"):

    name = st.text_input("Student Name")

    mark = st.number_input(
        "Student Mark",
        min_value=0,
        max_value=100,
        step=1
    )

    submitted = st.form_submit_button("Add Student")

    if submitted:

        if name.strip() == "":
            st.error("Please enter the student name.")

        else:

            student = {
                "Name": name.strip(),
                "Mark": int(mark),
                "Grade": get_grade(int(mark))
            }

            st.session_state.students.append(student)

            st.success(f"{name} added successfully!")

# --------------------------------
# 5. DISPLAY STUDENT TABLE
# --------------------------------

st.header("Student Records")

if st.session_state.students:

    df = pd.DataFrame(st.session_state.students)

    st.dataframe(df, use_container_width=True)

# --------------------------------
# 6. CLASS PERFORMANCE
# --------------------------------

    marks = [student["Mark"]
             for student in st.session_state.students]

    average = sum(marks) / len(marks)

    highest = max(marks)

    lowest = min(marks)

    st.header("Class Performance")

    col1, col2, col3 = st.columns(3)

    col1.metric("Class Average", f"{average:.2f}")

    col2.metric("Highest Mark", highest)

    col3.metric("Lowest Mark", lowest)

else:

    st.info("No students added yet. Please add a student.")

# --------------------------------
# 7. TOTAL STUDENT COUNT
# --------------------------------

st.write(
    "Total Students:",
    len(st.session_state.students)
)
