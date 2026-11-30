import streamlit as st
import pandas as pd

def feedback_dashboard():
    st.header("📝 Student Feedback Dashboard")
    st.write("Share feedback about teaching, course content and laboratories.")

    with st.form("feedback_form"):
        name = st.text_input("Student Name")
        department = st.selectbox("Department", ["CSE", "ISE", "ECE", "EEE", "ME", "Other"])
        subject = st.selectbox(
            "Subject",
            ["Python Programming", "Data Structures", "Java Programming",
             "Database Management", "Computer Networks", "Other"]
        )
        teaching = st.slider("Teaching Rating", 1, 5, 3)
        content = st.slider("Course Content Rating", 1, 5, 3)
        laboratory = st.slider("Laboratory Rating", 1, 5, 3)
        suggestions = st.text_area("Suggestions / Comments")
        submitted = st.form_submit_button("Submit Feedback", use_container_width=True)

    if "feedback_records" not in st.session_state:
        st.session_state.feedback_records = []

    if submitted:
        if not name.strip():
            st.warning("Please enter your name before submitting.")
        else:
            record = {
                "Student": name.strip(), "Department": department,
                "Subject": subject, "Teaching": teaching,
                "Content": content, "Laboratory": laboratory,
                "Average": round((teaching + content + laboratory) / 3, 2),
                "Suggestions": suggestions
            }
            st.session_state.feedback_records.append(record)
            st.success("Feedback submitted successfully!")

    records = st.session_state.feedback_records
    if records:
        st.divider()
        st.subheader("Submitted Feedback")
        df = pd.DataFrame(records)
        st.dataframe(df, use_container_width=True)
        st.subheader("Average Ratings")
        averages = df[["Teaching", "Content", "Laboratory"]].mean().round(2)
        cols = st.columns(3)
        for col, label in zip(cols, averages.index):
            col.metric(f"Average {label} Rating", f"{averages[label]:.2f}/5")
        st.line_chart(averages)
