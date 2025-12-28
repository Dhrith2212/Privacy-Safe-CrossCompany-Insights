import streamlit as st
import pandas as pd

st.title("Privacy-Safe Skill & Employability Insights")

# Load CSV files
students = pd.read_csv('students.csv')
jobs = pd.read_csv('jobs.csv')
results = pd.read_csv('results.csv')

st.header("Skill Gap Heatmap")
st.dataframe(results)

st.header("Recommendations")
for _, row in results.iterrows():
    st.write(f"Student {row['Student_ID']} → Job {row['Job_ID']}: Skill Gap = {row['Skill_Gap']}")
