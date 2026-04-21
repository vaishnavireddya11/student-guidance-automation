import pandas as pd
import random

# Sample student names
names = [
    "Rahul Sharma", "Priya Reddy", "Arjun Kumar", "Sneha Patel", "Vikram Singh",
    "Anjali Mehta", "Rohit Verma", "Kavya Nair", "Aman Gupta", "Neha Joshi",
    "Siddharth Rao", "Pooja Das", "Kiran Yadav", "Meera Iyer", "Aditya Jain",
    "Divya Kapoor", "Nikhil Bansal", "Swathi Reddy", "Harsha Vardhan", "Deepak Mishra",
    "Tanvi Shah", "Manoj Kumar", "Ritika Singh", "Sandeep Reddy", "Ayesha Khan",
    "Varun Teja", "Lavanya Gupta", "Karthik Reddy", "Simran Kaur", "Gaurav Sharma",
    "Ishita Malhotra", "Akash Verma", "Nandini Iyer", "Pranav Joshi", "Shreya Das",
    "Rakesh Patel", "Komal Jain", "Yash Agarwal", "Snehal Patil", "Ankit Sharma",
    "Bhavya Singh", "Tejaswini Reddy", "Rohan Mehta", "Pallavi Nair", "Abhishek Kumar",
    "Sana Sheikh", "Vivek Gupta", "Anusha Rao", "Mohit Jain", "Preeti Sharma"
]

departments = ["CSE", "ECE", "MECH", "EEE", "CIVIL"]

data = []

for i in range(50):
    attendance = random.randint(55, 95)
    missed_assignments = random.randint(0, 4)
    issues = random.randint(0, 3)
    complaints = random.randint(0, 2)
    followups = random.randint(0, 3)

    # Risk Logic
    if attendance < 70 or missed_assignments >= 3 or complaints >= 2:
        risk = "Red"
        action = "Immediate intervention required: Call student, notify parents, escalate if needed"
    elif 70 <= attendance <= 80 or missed_assignments in [1, 2]:
        risk = "Yellow"
        action = "Monitor student: Send reminder and schedule follow-up"
    else:
        risk = "Green"
        action = "No immediate action required"

    # Default action tracking status
    action_done = "Pending"

    data.append([
        f"ST{101 + i}",
        names[i],
        random.choice(departments),
        random.randint(1, 4),
        f"Parent of {names[i]}",
        attendance,
        missed_assignments,
        issues,
        complaints,
        followups,
        risk,
        action,
        action_done
    ])

columns = [
    "Student_ID",
    "Student_Name",
    "Department",
    "Year",
    "Parent_Name",
    "Attendance_Percentage",
    "Missed_Assignments",
    "Student_Issues_Raised",
    "Parent_Complaints",
    "Pending_Followups",
    "Risk_Level",
    "Suggested_Action",
    "Action_Done"
]

df = pd.DataFrame(data, columns=columns)

# Save CSV
df.to_csv("students_data.csv", index=False)

print("Updated CSV file 'students_data.csv' generated successfully!")