import streamlit as st
import pandas as pd
import io
from ats import process_resumes

# =========================
# PAGE CONFIG
# =========================

st.set_page_config(
    page_title="ATS Resume Screening System",
    page_icon="🤖",
    layout="wide"
)

# =========================
# CUSTOM CSS
# =========================

st.markdown("""
<style>

/* Background */
.stApp {
    background: linear-gradient(
        135deg,
        #f5f7fa 0%,
        #c3cfe2 100%
    );
}

/* Main title */
h1 {
    color: #1f2937;
    text-align: center;
}

/* Headers */
h2, h3 {
    color: #374151;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background-color: white;
    padding: 15px;
    border-radius: 12px;
    border: 1px solid #d1d5db;
}

/* Text area */
textarea {
    border-radius: 10px !important;
}

/* Buttons */
.stButton > button {
    width: 100%;
    background-color: #2563eb;
    color: white;
    border-radius: 10px;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
}

/* Hover effect */
.stButton > button:hover {
    background-color: #1d4ed8;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    background-color: white;
    border-radius: 12px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================

st.markdown("""
<h1>
🤖 ATS Resume Screening System
</h1>

<p style='text-align:center;font-size:18px;color:#4b5563;'>
Upload resumes, compare with job descriptions, and rank candidates automatically.
</p>

<br>
""", unsafe_allow_html=True)

# =========================
# INPUTS
# =========================

st.header("📤 Upload Resumes")

uploaded_files = st.file_uploader(
    "Upload Resume Files (PDF or TXT)",
    type=["pdf", "txt"],
    accept_multiple_files=True
)

st.header("📝 Job Description")

jd_text = st.text_area(
    "Paste Job Description Here",
    height=200
)

# =========================
# RUN ATS
# =========================

if st.button("🚀 Run ATS Analysis"):

    if not uploaded_files:
        st.error("Please upload at least one resume.")

    elif not jd_text.strip():
        st.error("Please enter a Job Description.")

    else:

        with st.spinner("Analyzing resumes..."):

            results = process_resumes(
                uploaded_files,
                jd_text
            )

            df = pd.DataFrame(results)

        # =========================
        # DASHBOARD STATS
        # =========================

        st.markdown("---")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "📄 Total Resumes",
                len(df)
            )

        with col2:
            st.metric(
                "🏆 Highest Score",
                f"{df['Score'].max():.2f}%"
            )

        with col3:
            st.metric(
                "📊 Average Score",
                f"{df['Score'].mean():.2f}%"
            )

        # =========================
        # RESULTS
        # =========================

        st.markdown("---")

        st.subheader("📊 ATS Results")

        st.dataframe(
            df,
            use_container_width=True
        )

        # =========================
        # DOWNLOAD REPORT
        # =========================

        output = io.BytesIO()

        with pd.ExcelWriter(
            output,
            engine="openpyxl"
        ) as writer:

            df.to_excel(
                writer,
                index=False,
                sheet_name="ATS Results"
            )

        st.download_button(
            label="📥 Download Excel Report",
            data=output.getvalue(),
            file_name="ATS_Report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

        # =========================
        # SUCCESS MESSAGE
        # =========================

        st.success(
            "✅ Analysis Completed Successfully!"
        )

# =========================
# FOOTER
# =========================

st.markdown("---")

st.caption(
    "Built with Streamlit • Sentence Transformers • Python"
)