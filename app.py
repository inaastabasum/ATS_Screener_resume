import streamlit as st
import pandas as pd
import io
from ats import process_resumes
st.sidebar.write("ATS Version: v2.0")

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

/* Page Background */
.stApp {
    background: linear-gradient(
        135deg,
        #b794d4 0%,
        #d8b4e2 100%
    );
}
/* Buttons */
.stButton > button {
    width: 100%;
    background-color: #2563eb;
    color: white;
    border-radius: 12px;
    height: 50px;
    font-size: 18px;
    font-weight: bold;
    border: none;
}

.stButton > button:hover {
    background-color: #1d4ed8;
}

/* File uploader */
[data-testid="stFileUploader"] {
    background: white;
    border-radius: 15px;
    padding: 15px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.08);
}

textarea {
    border-radius: 15px !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    background: white;
    border-radius: 12px;
    padding: 10px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HERO SECTION
# =========================

st.markdown("""
<div style="
padding:30px;
border-radius:25px;
background: linear-gradient(
135deg,
#dbeafe 0%,
#93c5fd 100%
);
text-align:center;
color:#111827;
box-shadow:0px 10px 25px rgba(0,0,0,0.12);
margin-bottom:30px;
">

<h1 style="
font-size:54px;
font-weight:700;
margin-bottom:15px;
">
🤖 ATS Resume Screening System
</h1>

<p style="
font-size:20px;
color:#374151;
margin:0;
">
Upload resumes, compare them against a job description,
and rank candidates automatically using AI-powered matching.
</p>

</div>
""", unsafe_allow_html=True)

# =========================
# INPUT SECTION
# =========================

col1, col2 = st.columns(2)

with col1:

    st.subheader("📤 Upload Resumes")

    uploaded_files = st.file_uploader(
        "Upload Resume Files (PDF or TXT)",
        type=["pdf", "txt"],
        accept_multiple_files=True
    )

with col2:

    st.subheader("📝 Job Description")

    jd_text = st.text_area(
        "Paste Job Description Here",
        height=250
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
        # TOP CANDIDATE
        # =========================

        if len(df) > 0:

            top_candidate = df.iloc[0]

            st.markdown("## 🏆 Best Candidate")

            st.success(
                f"""
Resume: {top_candidate['Resume']}

Score: {top_candidate['Score']:.2f}%

Status: {top_candidate['Status']}
"""
            )

        # =========================
        # DASHBOARD METRICS
        # =========================

        st.markdown("---")

        c1, c2, c3, c4 = st.columns(4)

        with c1:
            st.metric(
                "📄 Resumes",
                len(df)
            )

        with c2:
            st.metric(
                "🏆 Highest Score",
                f"{df['Score'].max():.2f}%"
            )

        with c3:
            st.metric(
                "📊 Average Score",
                f"{df['Score'].mean():.2f}%"
            )

        with c4:
            st.metric(
                "⭐ Strong Matches",
                len(df[df["Score"] >= 70])
            )

        # =========================
        # CHART
        # =========================

        st.markdown("---")

        st.subheader("📈 Candidate Ranking")

        chart_df = df[["Resume", "Score"]].copy()
        chart_df = chart_df.set_index("Resume")

        st.bar_chart(chart_df)

        # =========================
        # RESULTS TABLE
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