import streamlit as st
from Student_management_system import students, load_data, save_data, Student

# Load data once
if "loaded" not in st.session_state:
    load_data()
    st.session_state.loaded = True

st.title("Student Management System")

menu = st.sidebar.radio("Menu", ["Add Student", "Search Student", "Update Student", "Show All Students"])

# ---------------------------
# ADD STUDENT
# ---------------------------
if menu == "Add Student":
    st.header("Add Student")

    reg = st.text_input("Register Number")
    roll = st.text_input("Roll Number")
    name = st.text_input("Name")
    age = st.text_input("Age")
    grade = st.text_input("Grade")
    parent = st.text_input("Parent Name")
    contact = st.text_input("Contact Number")
    address = st.text_input("Address")

    if st.button("Add"):
        if any(s.reg == reg for s in students):
            st.error("Register number already exists!")
        elif any(s.roll == roll for s in students):
            st.error("Roll number already exists!")
        else:
            new_student = Student(reg, roll, name, age, grade, parent, contact, address)
            students.append(new_student)
            save_data()
            st.success("Student added successfully!")

# ---------------------------
# SEARCH STUDENT
# ---------------------------
elif menu == "Search Student":
    st.header("Search Student")

    reg = st.text_input("Enter Register Number")

    if st.button("Search"):
        found = None
        for s in students:
            if s.reg == reg:
                found = s
                break
        
        if found:
            st.success("Student Found!")
            st.json(found.to_dict())
        else:
            st.error("No student found!")

# ---------------------------
# UPDATE STUDENT
# ---------------------------
elif menu == "Update Student":
    st.header("Update Student Details")

    reg = st.text_input("Enter Register Number to Update")

    if st.button("Fetch Details"):
        st.session_state.to_update = None
        for s in students:
            if s.reg == reg:
                st.session_state.to_update = s
                break

        if st.session_state.to_update is None:
            st.error("No student found!")

    if "to_update" in st.session_state and st.session_state.to_update:
        s = st.session_state.to_update
        
        st.subheader("Current Details")
        st.json(s.to_dict())

        st.subheader("Enter New Values")
        new_roll = st.text_input("Roll Number", value=s.roll)
        new_name = st.text_input("Name", value=s.name)
        new_age = st.text_input("Age", value=s.age)
        new_grade = st.text_input("Grade", value=s.grade)
        new_parent = st.text_input("Parent Name", value=s.parent)
        new_contact = st.text_input("Contact", value=s.contact)
        new_address = st.text_input("Address", value=s.address)

        if st.button("Save Changes"):
            s.roll = new_roll
            s.name = new_name
            s.age = new_age
            s.grade = new_grade
            s.parent = new_parent
            s.contact = new_contact
            s.address = new_address

            save_data()
            st.success("Student updated successfully!")

# ---------------------------
# SHOW ALL STUDENTS
# ---------------------------
elif menu == "Show All Students":
    st.header("All Students")

    if not students:
        st.warning("No students found!")
    else:
        st.table([s.to_dict() for s in students])
