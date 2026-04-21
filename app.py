import os
import streamlit as st
import pandas as pd
from groq import Groq
from dotenv import load_dotenv
load_dotenv()


groq_api_key = st.secrets["GROQ_API_KEY"]


# Page Config
st.set_page_config(
    page_title="EdWise",
    page_icon="🎓",
    layout="wide"
)

# Title
st.title("🎓 EdWise")
st.subheader("AI-Powered Student Guidance Assistant")



# Load CSV Data
df = pd.read_csv("students_data.csv")

# Sidebar
st.sidebar.header("Filters")

department_filter = st.sidebar.selectbox(
    "Select Department",
    ["All"] + list(df["Department"].unique())
)

risk_filter = st.sidebar.selectbox(
    "Select Risk Level",
    ["All", "Green", "Yellow", "Red"]
)

# Apply Filters
filtered_df = df.copy()

if department_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Department"] == department_filter
    ]

if risk_filter != "All":
    filtered_df = filtered_df[
        filtered_df["Risk_Level"] == risk_filter
    ]

# Dashboard Metrics
total_students = len(filtered_df)
red_students = len(filtered_df[filtered_df["Risk_Level"] == "Red"])
yellow_students = len(filtered_df[filtered_df["Risk_Level"] == "Yellow"])
green_students = len(filtered_df[filtered_df["Risk_Level"] == "Green"])

# Metrics Section
col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("High Risk (Red)", red_students)
col3.metric("Medium Risk (Yellow)", yellow_students)
col4.metric("Safe (Green)", green_students)

st.divider()

# Student Data Table
st.subheader("📋 Student Risk Analysis")

st.dataframe(
    filtered_df,
    use_container_width=True
)
st.divider()
st.subheader("🎯 Next Action ")

selected_student = st.selectbox(
    "Select a Student for Action Recommendation",
    filtered_df["Student_Name"]
)

student_info = filtered_df[
    filtered_df["Student_Name"] == selected_student
].iloc[0]

st.markdown("### Recommended Next Step")

if student_info["Risk_Level"] == "Red":
    st.error(f"🚨 HIGH PRIORITY ACTION:\n\n{student_info['Suggested_Action']}")

elif student_info["Risk_Level"] == "Yellow":
    st.warning(f"⚠️ ATTENTION REQUIRED:\n\n{student_info['Suggested_Action']}")

else:
    st.success(f"✅ NO IMMEDIATE ACTION:\n\n{student_info['Suggested_Action']}")

st.subheader("🔄 Reset Demo Data")

if st.button("Reset All Action Status to Pending"):

    df["Action_Done"] = "Pending"

    df.to_csv("students_data.csv", index=False)

    st.success("All Action_Done values have been reset to Pending!")

    st.rerun()

st.divider()

st.subheader("🤖 AI Progress Report Generator")

report_student = st.selectbox(
    "Select Student for Progress Report",
    filtered_df["Student_Name"],
    key="report_student"
)

report_type = st.selectbox(
    "Select Report Type",
    ["Mid-Term Report", "End-Term Report"]
)

selected_data = filtered_df[
    filtered_df["Student_Name"] == report_student
].iloc[0]

if st.button("Generate AI Progress Report"):

    if not groq_api_key:
        st.error("Groq API Key not found. Please set GROQ_API_KEY in your environment.")

    else:
        client = Groq(api_key=groq_api_key)

        prompt = f"""
Generate a professional {report_type} for parents based on the following student data.

Student Name: {selected_data['Student_Name']}
Department: {selected_data['Department']}
Year: {selected_data['Year']}
Attendance Percentage: {selected_data['Attendance_Percentage']}%
Missed Assignments: {selected_data['Missed_Assignments']}
Student Issues Raised: {selected_data['Student_Issues_Raised']}
Parent Complaints: {selected_data['Parent_Complaints']}
Pending Follow-ups: {selected_data['Pending_Followups']}
Risk Level: {selected_data['Risk_Level']}

The report should include:
1. Academic Summary
2. Performance Concerns
3. Parent Guidance
4. Recommended Next Steps

Tone should be professional, supportive, and clear.
"""

        response = client.chat.completions.create(
            model="llama-3.1-8b-instant",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        report = response.choices[0].message.content

        st.success("AI Progress Report Generated Successfully!")

        st.text_area(
            "Generated Parent Progress Report",
            report,
            height=400
        )

st.subheader("📩 Bulk Parent Communication System")

# Risk students = Red + Yellow only
risk_students = df[
    (df["Risk_Level"] == "Red") |
    (df["Risk_Level"] == "Yellow")
]

pending_students = risk_students[
    risk_students["Action_Done"] == "Pending"
]

st.write(f"### Students Pending Parent Communication: {len(pending_students)}")

# If no pending students → disable button
if pending_students.empty:
    st.button(
        "All Parent Communications Completed 🎉",
        disabled=True
    )
    st.success("All parent communications are already completed.")

# Else → show active button
else:
    if st.button("Generate Parent Messages for All Risk Students"):

        messages_generated = []

        for index, student in pending_students.iterrows():

            message = f"""
Dear {student['Parent_Name']},

This is an important update regarding your child, {student['Student_Name']}.

Attendance Percentage: {student['Attendance_Percentage']}%
Missed Assignments: {student['Missed_Assignments']}
Student Issues Raised: {student['Student_Issues_Raised']}
Parent Complaints: {student['Parent_Complaints']}
Pending Follow-ups: {student['Pending_Followups']}

Risk Level: {student['Risk_Level']}

Suggested Action:
{student['Suggested_Action']}

We recommend timely support and communication to ensure better academic progress.

Regards,
Student Guidance Associate
GR University
"""

            messages_generated.append(message)

            # Update status
            df.at[index, "Action_Done"] = "Completed"

        # Save updated CSV
        df.to_csv("students_data.csv", index=False)

        st.success(
            f"Successfully generated parent messages for {len(messages_generated)} students!"
        )

        st.write("### 📩 Sample Generated Parent Message")

        st.text_area(
            "Parent Communication Preview",
            messages_generated[0],
            height=300
        )

        st.info("Refresh the page once to see updated status and disabled button.")
        st.divider()

