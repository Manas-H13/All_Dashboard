import streamlit as st

def profile_dashboard():
    st.header("👤 Student Profile Dashboard")
    st.write("Enter student details and submit to view the saved profile.")

    with st.form("student_profile_form"):
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        mobile = st.text_input("Mobile Number")
        dob = st.date_input("Date of Birth")
        c1, c2 = st.columns(2)
        with c1:
            department = st.selectbox("Department", ["CSE", "ISE", "ECE", "EEE", "ME", "Other"])
            semester = st.selectbox("Semester", [1, 2, 3, 4, 5, 6, 7, 8])
        with c2:
            gender = st.radio("Gender", ["Male", "Female", "Other"], horizontal=True)
            skills = st.multiselect(
                "Technical Skills",
                ["Python", "C", "C++", "Java", "HTML", "CSS", "JavaScript", "SQL", "Other"]
            )
        description = st.text_area("About / Description")
        submitted = st.form_submit_button("Save Profile", use_container_width=True)

    if submitted:
        if not name.strip() or not email.strip() or not mobile.strip():
            st.warning("Please fill in Name, Email and Mobile Number.")
        else:
            st.session_state.student_profile = {
                "Name": name, "Email": email, "Mobile": mobile,
                "Date of Birth": dob, "Department": department,
                "Semester": semester, "Gender": gender,
                "Technical Skills": ", ".join(skills),
                "Description": description
            }
            st.success("Student profile saved successfully!")

    if st.session_state.get("student_profile"):
        st.divider()
        st.subheader("Saved Student Profile")
        profile = st.session_state.student_profile
        a, b = st.columns(2)
        for i, (key, value) in enumerate(profile.items()):
            (a if i % 2 == 0 else b).write(f"**{key}:** {value}")
