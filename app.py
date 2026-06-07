import streamlit as st
import pandas as pd
import io
from ats import process_resumes

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(page_title="ATS System", layout="wide")

st.title("📄 ATS Resume Screening System")
st.markdown("Upload resumes and paste Job Description to get ranking results")

# =========================
# INPUT SECTION
# =========================

st.header("📤 Upload Resumes")
uploaded_files = st.file_uploader(
    "Upload Resume Files (PDF or TXT)",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

st.header("📝 Job Description")
jd_text = st.text_area("Paste Job Description here")

# =========================
# RUN BUTTON
# =========================

if st.button("🚀 Run ATS Analysis"):

    if not uploaded_files or not jd_text:
        st.error("Please upload resumes and enter Job Description")
    else:

        with st.spinner("Analyzing resumes..."):

            results = process_resumes(uploaded_files, jd_text)

            df = pd.DataFrame(results)

        # =========================
        # RESULTS TABLE
        # =========================

        st.subheader("📊 ATS Results")
        st.dataframe(df, use_container_width=True)

        # =========================
        # DOWNLOAD EXCEL
        # =========================

        output = io.BytesIO()

        with pd.ExcelWriter(output, engine='openpyxl') as writer:
            df.to_excel(writer, index=False, sheet_name="ATS Results")

        st.download_button(
            label="📥 Download Excel Report",
            data=output.getvalue(),
            file_name="ATS_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        # =========================
        # SUMMARY
        # =========================

        st.success("Analysis Completed Successfully!")