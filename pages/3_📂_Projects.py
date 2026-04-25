import streamlit as st
st.title("💼 My Projects")
projects = {
    "Portfolio Website": "A simple Streamlit portfolio app.",
    "Data Visualization App": "Graphs using Matplotlib.",
    "School System": "Basic CRUD system project."
}
for project, desc in projects.items():
    st.subheader(project)
    st.write(desc)
