
import streamlit as st
from docx import Document
import tempfile

st.set_page_config(page_title="IMDO CSW Builder", layout="wide")

st.title("🏗️ IMDO CSW / TOR Builder")

st.header("Project Information")
title = st.text_input("Project Title")
campus = st.selectbox("Campus", ["TUP Manila", "TUP Taguig", "TUP Clark"])
building = st.text_input("Building Name")

st.header("Background")
problem = st.text_area("Problem Description")
beneficiaries = st.text_input("Beneficiaries")

st.header("Objectives")
objectives = st.text_area("Objectives")

st.header("Scope of Work")
scope_options = {
    "Masonry Works": "Masonry and structural works",
    "Electrical Works": "Electrical system upgrades",
    "Plumbing Works": "Plumbing system installation",
    "Roofing": "Roofing and waterproofing works",
    "Fire System": "Fire detection and alarm system"
}

selected_scope = []
for key in scope_options:
    if st.checkbox(key):
        selected_scope.append(scope_options[key])

st.header("Implementation")
duration = st.number_input("Duration (days)", value=180)

st.header("Budget")
abc = st.number_input("Approved Budget (PHP)", value=1000000)
fund = st.text_input("Source of Fund", value="Fund 101")

st.header("Signatories")
prepared_by = st.text_input("Prepared by", "Engr. Juan Paulo L. Bersamina")
recommended_by = st.text_input("Recommending Approval", "VP Admin")
approved_by = st.text_input("Approved by", "University President")

def generate_text():
    return f"""
A. BACKGROUND

Project: {title}
Location: {campus}, {building}

Problem:
{problem}

Beneficiaries:
{beneficiaries}

A.2 OBJECTIVES
{objectives}

A.3 SCOPE OF WORK
{chr(10).join(['- ' + s for s in selected_scope])}

A.5 IMPLEMENTATION
Duration: {duration} days

B. PROJECT ESTIMATE
ABC: PHP {abc:,.2f}
Source: {fund}

Prepared by: {prepared_by}
Recommended by: {recommended_by}
Approved by: {approved_by}
"""

if st.button("Generate CSW"):
    text = generate_text()
    st.text_area("Generated CSW", text, height=400)

    st.download_button("Download TXT", text, file_name="csw.txt")

    doc = Document()
    for line in text.split("\n"):
        doc.add_paragraph(line)

    with tempfile.NamedTemporaryFile(delete=False, suffix=".docx") as tmp:
        doc.save(tmp.name)
        with open(tmp.name, "rb") as f:
            st.download_button("Download DOCX", f, file_name="csw.docx")
