import streamlit as st
import csv
import io

# ---------------------------------------------------------
# Student Performance & Grading Management System
# Beginner-friendly Streamlit application
# ---------------------------------------------------------

st.set_page_config(
    page_title="Student Performance & Grading System",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# A small amount of CSS is used only to improve the appearance.
st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }
    [data-testid="stSidebar"] {
        background-color: #10243a;
    }
    [data-testid="stSidebar"] * {
        color: #ffffff;
    }
    .main-title {
        color: #10243a;
        font-size: 2rem;
        font-weight: 750;
        margin-bottom: 0.2rem;
    }
    .sub-title {
        color: #64748b;
        font-size: 1rem;
        margin-bottom: 1.5rem;
    }
    .section-title {
        color: #10243a;
        font-weight: 700;
    }
    div[data-testid="stMetric"] {
        background: #ffffff;
        border: 1px solid #e5eaf2;
        padding: 16px;
        border-radius: 12px;
        box-shadow: 0 2px 8px rgba(16, 36, 58, 0.04);
    }
    .grade-a { color: #16803c; font-weight: 700; }
    .grade-b { color: #3b8c55; font-weight: 700; }
    .grade-c { color: #2563a6; font-weight: 700; }
    .grade-d { color: #c07816; font-weight: 700; }
    .grade-e { color: #c03939; font-weight: 700; }
</style>
""", unsafe_allow_html=True)


# ----------------------- SESSION STATE --------------------

def initialise_session_state():
    """Create the application data the first time the app is opened."""
    if "subjects" not in st.session_state:
        st.session_state.subjects = []
    if "students" not in st.session_state:
        st.session_state.students = []
    if "subject_count" not in st.session_state:
        st.session_state.subject_count = 1
    if "confirm_reset" not in st.session_state:
        st.session_state.confirm_reset = False


initialise_session_state()


# ----------------------- GRADE LOGIC -----------------------

def calculate_grade(average):
    """Return a grade based on the student's average marks."""
    if average >= 90:
        return "A"
    elif average >= 80:
        return "B"
    elif average >= 70:
        return "C"
    elif average >= 60:
        return "D"
    else:
        return "E"


def calculate_student_result(marks):
    """Calculate total, average and grade from a list of marks."""
    total = sum(marks)
    average = total / len(marks) if marks else 0
    grade = calculate_grade(average)
    return total, average, grade


def make_student_record(name, marks):
    """Build one student's record as a dictionary."""
    total, average, grade = calculate_student_result(marks)
    record = {
        "name": name.strip(),
        "marks": marks[:],
        "total": total,
        "average": average,
        "grade": grade
    }
    return record


# ----------------------- DISPLAY HELPERS ------------------

def grade_icon(grade):
    """Return a simple visual indicator for a grade."""
    icons = {
        "A": "🟢 A",
        "B": "🟩 B",
        "C": "🔵 C",
        "D": "🟠 D",
        "E": "🔴 E"
    }
    return icons.get(grade, grade)


def build_report_rows(student_records, subject_names):
    """Create ordinary Python dictionaries for Streamlit's table."""
    rows = []
    for student in student_records:
        row = {"Student Name": student["name"]}
        for index, subject in enumerate(subject_names):
            row[subject] = student["marks"][index]
        row["Total Marks"] = student["total"]
        row["Average Marks"] = round(student["average"], 2)
        row["Grade"] = grade_icon(student["grade"])
        rows.append(row)
    return rows


def make_csv_download(student_records, subject_names):
    """Create CSV content using Python's built-in csv module."""
    output = io.StringIO()
    writer = csv.writer(output)

    headings = ["Student Name"] + subject_names + [
        "Total Marks", "Average Marks", "Grade"
    ]
    writer.writerow(headings)

    for student in student_records:
        row = [student["name"]] + student["marks"] + [
            student["total"],
            round(student["average"], 2),
            student["grade"]
        ]
        writer.writerow(row)

    return output.getvalue()


# ----------------------- SUBJECT CONFIGURATION ------------

def subject_configuration_page():
    st.markdown("## 📚 Subject Configuration")
    st.write("Set up the subjects that will be used for student marks entry.")

    with st.container(border=True):
        new_count = st.number_input(
            "Number of subjects",
            min_value=1,
            max_value=20,
            value=max(1, st.session_state.subject_count),
            step=1,
            key="subject_count_input"
        )
        st.session_state.subject_count = int(new_count)

        st.caption("Enter a unique name for each subject.")
        entered_subjects = []

        # Keep the existing subject names when possible.
        for index in range(st.session_state.subject_count):
            existing_name = (
                st.session_state.subjects[index]
                if index < len(st.session_state.subjects)
                else ""
            )
            subject_name = st.text_input(
                f"Subject {index + 1}",
                value=existing_name,
                key=f"subject_name_{index}"
            )
            entered_subjects.append(subject_name.strip())

        if st.button("💾 Save Subjects", type="primary", use_container_width=True):
            cleaned_subjects = [name for name in entered_subjects if name]

            if len(cleaned_subjects) != len(entered_subjects):
                st.error("Please enter a name for every subject.")
            elif len(set(name.casefold() for name in cleaned_subjects)) != len(cleaned_subjects):
                st.error("Duplicate subject names are not allowed.")
            elif st.session_state.students and cleaned_subjects != st.session_state.subjects:
                st.warning(
                    "Subjects cannot be changed while student records exist. "
                    "Export or reset the records first."
                )
            else:
                st.session_state.subjects = cleaned_subjects
                st.success("Subject configuration saved successfully.")
                st.rerun()

    if st.session_state.subjects:
        st.markdown("### Configured subjects")
        columns = st.columns(min(4, len(st.session_state.subjects)))
        for index, subject in enumerate(st.session_state.subjects):
            with columns[index % len(columns)]:
                st.info(f"**{index + 1}. {subject}**")


# ----------------------- STUDENT ENTRY ---------------------

def student_entry_page():
    st.markdown("## 🧑‍🎓 Student Registration & Marks Entry")

    if not st.session_state.subjects:
        st.warning("Please configure and save subjects before registering students.")
        st.button(
            "Go to Subject Configuration",
            on_click=lambda: st.session_state.update({"page": "Subject Configuration"})
        )
        return

    st.write("Enter a student's name and marks for each configured subject.")

    with st.container(border=True):
        with st.form("student_entry_form", clear_on_submit=True):
            student_name = st.text_input("Student name")
            marks = []
            mark_columns = st.columns( min(3, len(st.session_state.subjects)) )

            for index, subject in enumerate(st.session_state.subjects):
                with mark_columns[index % len(mark_columns)]:
                    mark = st.number_input(
                        f"{subject} marks",
                        min_value=0,
                        max_value=100,
                        value=0,
                        step=1,
                        key=f"new_mark_{index}"
                    )
                    marks.append(int(mark))

            submitted = st.form_submit_button(
                "➕ Save Student Details",
                type="primary",
                use_container_width=True
            )

        if submitted:
            if not student_name.strip():
                st.error("Please enter the student's name.")
            elif any(student["name"].casefold() == student_name.strip().casefold()
                     for student in st.session_state.students):
                st.error("A student with this name already exists. Use a distinct name.")
            else:
                st.session_state.students.append(
                    make_student_record(student_name, marks)
                )
                st.success(f"Student record saved for {student_name.strip()}.")
                st.rerun()

# Use Container for colour padding each strudent record based on their grade. This is a more visually appealing way to display the records.

    st.markdown("### Existing student records")

    if not st.session_state.students:
        st.info("No student records have been added yet.")
        return

# Grade-based colour configuration
    grade_colors = {
        "A": {"background": "#d4edda", "border": "#28a745"},
        "B": {"background": "#e2f0d9", "border": "#7cb342"},
        "C": {"background": "#d1ecf1", "border": "#17a2b8"},
        "D": {"background": "#fff3cd", "border": "#ffc107"},
        "E": {"background": "#f8d7da", "border": "#dc3545"}
    }

    for index, student in enumerate(st.session_state.students):

        grade = student["grade"]
        colors = grade_colors.get(grade, grade_colors["E"])

        # Coloured student record container
        with st.container(border=True):

            st.markdown(
                f"""
                <div style="
                    background-color: {colors['background']};
                    border-left: 6px solid {colors['border']};
                    padding: 12px;
                    border-radius: 6px;
                    margin-bottom: 10px;
                ">
                    <h4 style="margin: 0; color: #222;">
                        {student['name']}
                    </h4>
                    <p style="margin: 5px 0 0 0; color: #333;">
                        Average: {student['average']:.2f}%
                        &nbsp; | &nbsp;
                        Grade: <b>{grade}</b>
                    </p>
                </div>
                """,
                unsafe_allow_html=True
            )

            # Expand/collapse student details
            show_details = st.checkbox(
                "View student details",
                key=f"details_{index}"
            )

            if show_details:
                st.write("**Current marks**")

                for subject_index, subject in enumerate(
                    st.session_state.subjects
                ):
                    st.write(
                        f"- {subject}: "
                        f"{student['marks'][subject_index]}"
                    )

            edit_col, delete_col = st.columns(2)

            with edit_col:
                if st.button(
                    "✏️ Edit this student",
                    key=f"edit_open_{index}"
                ):
                    st.session_state.edit_student_index = index
                    st.rerun()

            with delete_col:
                if st.button(
                    "🗑️ Delete this student",
                    key=f"delete_{index}"
                ):
                    st.session_state.students.pop(index)

                    if "edit_student_index" in st.session_state:
                        del st.session_state["edit_student_index"]

                    st.success("Student record deleted.")
                    st.rerun()

    
    if "edit_student_index" in st.session_state:
        edit_index = st.session_state.edit_student_index
        if edit_index < len(st.session_state.students):
            student = st.session_state.students[edit_index]
            st.markdown("### ✏️ Edit student details")
            with st.form("edit_student_form"):
                edited_name = st.text_input("Student name", value=student["name"])
                edited_marks = []
                edit_columns = st.columns(min(3, len(st.session_state.subjects)))
                for index, subject in enumerate(st.session_state.subjects):
                    with edit_columns[index % len(edit_columns)]:
                        edited_mark = st.number_input(
                            f"{subject} marks",
                            min_value=0,
                            max_value=100,
                            value=int(student["marks"][index]),
                            step=1,
                            key=f"edit_mark_{edit_index}_{index}"
                        )
                        edited_marks.append(int(edited_mark))

                save_edit = st.form_submit_button("Save Changes")
                cancel_edit = st.form_submit_button("Cancel")

            if save_edit:
                if not edited_name.strip():
                    st.error("Student name cannot be empty.")
                else:
                    duplicate_found = any(
                        other_index != edit_index
                        and other["name"].casefold() == edited_name.strip().casefold()
                        for other_index, other in enumerate(st.session_state.students)
                    )
                    if duplicate_found:
                        st.error("Another student already has this name.")
                    else:
                        st.session_state.students[edit_index] = make_student_record(
                            edited_name, edited_marks
                        )
                        del st.session_state["edit_student_index"]
                        st.success("Student record updated.")
                        st.rerun()
            elif cancel_edit:
                del st.session_state["edit_student_index"]
                st.rerun()


# ----------------------- STUDENT REPORT --------------------

def student_report_page():
    st.markdown("## 📋 Student Performance Report")

    if not st.session_state.students:
        st.info("Student records will appear here after you register students.")
        return

    search_text = st.text_input("🔎 Search by student name")
    grade_options = ["All"] + ["A", "B", "C", "D", "E"]
    selected_grade = st.selectbox("Filter by grade", grade_options)
    sort_option = st.selectbox(
        "Sort records by",
        ["Student name (A–Z)", "Average (highest first)", "Average (lowest first)",
         "Total marks (highest first)"]
    )

    filtered_students = []
    for student in st.session_state.students:
        name_matches = search_text.strip().casefold() in student["name"].casefold()
        grade_matches = selected_grade == "All" or student["grade"] == selected_grade
        if name_matches and grade_matches:
            filtered_students.append(student.copy())

    if sort_option == "Student name (A–Z)":
        filtered_students.sort(key=lambda item: item["name"].casefold())
    elif sort_option == "Average (highest first)":
        filtered_students.sort(key=lambda item: item["average"], reverse=True)
    elif sort_option == "Average (lowest first)":
        filtered_students.sort(key=lambda item: item["average"])
    else:
        filtered_students.sort(key=lambda item: item["total"], reverse=True)

    st.caption(f"Showing {len(filtered_students)} of {len(st.session_state.students)} students.")
    if filtered_students:
        st.dataframe(
            build_report_rows(filtered_students, st.session_state.subjects),
            use_container_width=True,
            hide_index=True
        )
    else:
        st.warning("No students match the selected search and filter criteria.")

    st.download_button(
        label="⬇️ Download complete report (CSV)",
        data=make_csv_download(st.session_state.students, st.session_state.subjects),
        file_name="student_performance_report.csv",
        mime="text/csv",
        use_container_width=True
    )


# ----------------------- ANALYTICS -------------------------

def performance_analytics_page():
    st.markdown("## 📊 Performance Analytics")

    students = st.session_state.students
    subjects = st.session_state.subjects

    if not students:
        st.info("Add student records to view performance analytics.")
        return

    class_average = sum(student["average"] for student in students) / len(students)
    highest_average = max(student["average"] for student in students)
    lowest_average = min(student["average"] for student in students)

    metric_columns = st.columns(4)
    metric_columns[0].metric("Total students", len(students))
    metric_columns[1].metric("Total subjects", len(subjects))
    metric_columns[2].metric("Class average", f"{class_average:.2f}%")
    metric_columns[3].metric("Highest average", f"{highest_average:.2f}%")

    lower_columns = st.columns(2)
    with lower_columns[0]:
        st.metric("Lowest average", f"{lowest_average:.2f}%")

    st.markdown("### Grade-wise student distribution")
    grade_counts = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}
    for student in students:
        grade_counts[student["grade"]] += 1

    grade_chart_data = [
        {"Grade": grade, "Students": count}
        for grade, count in grade_counts.items()
    ]
    st.bar_chart(grade_chart_data, x="Grade", y="Students", use_container_width=True)

    st.markdown("### Subject-wise average marks")
    subject_averages = []
    for subject_index, subject in enumerate(subjects):
        total_for_subject = 0
        for student in students:
            total_for_subject += student["marks"][subject_index]
        average_for_subject = total_for_subject / len(students)
        subject_averages.append({
            "Subject": subject,
            "Average Marks": round(average_for_subject, 2)
        })

    st.bar_chart(
        subject_averages,
        x="Subject",
        y="Average Marks",
        use_container_width=True
    )

    st.markdown("### Grade distribution details")
    for grade, count in grade_counts.items():
        percentage = count / len(students)
        st.write(f"**Grade {grade}** — {count} student(s), {percentage:.0%}")
        st.progress(percentage)


# ----------------------- MAIN DASHBOARD --------------------

def dashboard_page():
    st.markdown('<div class="main-title">Student Performance & Grading Management System</div>',
                unsafe_allow_html=True)
    st.markdown(
        '<div class="sub-title">An interactive platform for managing student marks, '
        'calculating grades, and analysing academic performance.</div>',
        unsafe_allow_html=True
    )

    total_students = len(st.session_state.students)
    total_subjects = len(st.session_state.subjects)
    class_average = (
        sum(student["average"] for student in st.session_state.students) / total_students
        if total_students else 0
    )

    first_row = st.columns(3)
    first_row[0].metric("👨‍🎓 Total Students", total_students)
    first_row[1].metric("📚 Configured Subjects", total_subjects)
    first_row[2].metric("📈 Class Average", f"{class_average:.2f}%")

    st.markdown("### Welcome")
    st.write(
        "Use the navigation panel to configure subjects, register students, "
        "record marks and review academic performance."
    )

    progress_columns = st.columns(2)
    with progress_columns[0]:
        st.markdown("#### Getting started")
        if total_subjects:
            st.success(f"{total_subjects} subject(s) configured.")
        else:
            st.warning("Step 1: Configure your subjects.")
        if total_students:
            st.success(f"{total_students} student record(s) available.")
        else:
            st.info("Step 2: Register students and enter their marks.")

    with progress_columns[1]:
        st.markdown("#### Grading scale")
        st.write("🟢 **A** — 90 to 100")
        st.write("🟩 **B** — 80 to below 90")
        st.write("🔵 **C** — 70 to below 80")
        st.write("🟠 **D** — 60 to below 70")
        st.write("🔴 **E** — Below 60")


# ----------------------- RESET DATA ------------------------

def reset_application_data():
    st.session_state.subjects = []
    st.session_state.students = []
    st.session_state.subject_count = 1
    for key in list(st.session_state.keys()):
        if key.startswith("subject_name_") or key == "edit_student_index":
            del st.session_state[key]
    st.session_state.confirm_reset = False


# ----------------------- NAVIGATION ------------------------

st.sidebar.markdown("## 🎓 Student Grading")
st.sidebar.caption("Academic performance management")
st.sidebar.divider()

page_options = [
    "Dashboard",
    "Subject Configuration",
    "Student Registration & Marks Entry",
    "Student Performance Report",
    "Performance Analytics"
]

if "page" not in st.session_state:
    st.session_state.page = "Dashboard"

selected_page = st.sidebar.radio(
    "Navigation",
    page_options,
    index=page_options.index(st.session_state.page),
    key="navigation_radio"
)
st.session_state.page = selected_page

st.sidebar.divider()
st.sidebar.markdown("### Data management")
if st.sidebar.button("🧹 Reset application data", use_container_width=True):
    st.session_state.confirm_reset = True

if st.session_state.confirm_reset:
    st.sidebar.warning("This will permanently clear all data in this session.")
    confirm_col, cancel_col = st.sidebar.columns(2)
    with confirm_col:
        if st.button("Confirm", key="confirm_reset_button"):
            reset_application_data()
            st.rerun()
    with cancel_col:
        if st.button("Cancel", key="cancel_reset_button"):
            st.session_state.confirm_reset = False
            st.rerun()

st.sidebar.caption("Data is held for this browser session. Export reports to keep a copy.")

if selected_page == "Dashboard":
    dashboard_page()
elif selected_page == "Subject Configuration":
    subject_configuration_page()
elif selected_page == "Student Registration & Marks Entry":
    student_entry_page()
elif selected_page == "Student Performance Report":
    student_report_page()
elif selected_page == "Performance Analytics":
    performance_analytics_page()
