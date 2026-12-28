import streamlit as st
import pandas as pd
from payroll_logic import calculate_payroll

st.set_page_config(
    page_title="Employee Payroll Calculator",
    page_icon="💰",
    layout="wide"
)

st.title("💰 Employee Payroll Calculator")
st.write("Calculate and manage employee salaries")

st.divider()

if "employees" not in st.session_state:
    st.session_state.employees = []

st.subheader("Add Employee")

with st.form("employee_form"):

    name = st.text_input("Employee Name")

    basic = st.number_input(
        "Basic Salary (JD)", min_value=0.0
    )

    allowance = st.number_input(
        "Allowances (JD)", min_value=0.0
    )

    deduction = st.number_input(
        "Deductions (JD)", min_value=0.0
    )

    submitted = st.form_submit_button("Add Employee")

    if submitted:
        if name.strip():
            st.session_state.employees.append({
                "name": name,
                "basic": basic,
                "allowance": allowance,
                "deduction": deduction
            })
            st.success("Employee added successfully!")
        else:
            st.error("Enter employee name")

st.divider()

st.subheader("Payroll Report")

if st.session_state.employees:

    rows, total, average, highest_name, highest = (
        calculate_payroll(st.session_state.employees)
    )

    df = pd.DataFrame(rows)

    st.dataframe(df, use_container_width=True)

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Net Payroll", f"{total:.2f} JD")
    col2.metric("Average Salary", f"{average:.2f} JD")
    col3.metric("Highest Salary", f"{highest:.2f} JD")

    csv = df.to_csv(index=False).encode("utf-8-sig")

    st.download_button(
        "Download Payroll Report",
        csv,
        "payroll_report.csv",
        "text/csv"
    )

else:
    st.info("No employees added yet.")