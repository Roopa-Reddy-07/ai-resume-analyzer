import streamlit as st
import plotly.express as px
from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from reportlab.lib import colors

from resume_parser import extract_resume_text
from text_cleaner import clean_resume_text
from skill_extractor import (
    load_skill_dictionary,
    extract_skills
)
from job_matcher import (
    load_job_roles,
    rank_job_roles,
    analyze_skill_gap
)
from roadmap_generator import (
    generate_learning_roadmap
)


# =========================================
# PAGE CONFIGURATION
# =========================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# =========================================
# CUSTOM CSS STYLING
# =========================================

st.markdown("""
<style>
    /* Hero Banner */
    .hero-box {
        background: linear-gradient(135deg, #4F46E5 0%, #0EA5E9 100%);
        padding: 2rem 2.5rem;
        border-radius: 16px;
        color: white;
        margin-bottom: 1.5rem;
        box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.25);
    }
    .hero-box h1 {
        color: white !important;
        margin: 0;
        font-size: 2.1rem;
    }
    .hero-box p {
        color: #E0F2FE;
        margin-top: 0.5rem;
        font-size: 1.05rem;
    }

    /* Role Recommendation Cards */
    .role-card {
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
        padding: 1.25rem;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
        margin-bottom: 1rem;
    }
    .role-card:hover {
        transform: translateY(-4px);
        box-shadow: 0 12px 24px rgba(79, 70, 229, 0.12);
        border-color: #C7D2FE;
    }
    .role-rank {
        color: #64748B;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.05em;
    }
    .role-title {
        color: #0F172A;
        font-size: 1.2rem;
        font-weight: 600;
        margin: 4px 0;
    }
    .score-big {
        font-size: 1.85rem;
        font-weight: 700;
        color: #4F46E5;
    }
    .role-meta {
        color: #475569;
        font-size: 0.88rem;
        margin-top: 6px;
        line-height: 1.5;
    }

    /* Skill Pills */
    .skill-pill {
        display: inline-block;
        padding: 6px 14px;
        margin: 4px 6px 4px 0;
        border-radius: 999px;
        font-size: 0.88rem;
        font-weight: 500;
        transition: transform 0.15s ease;
    }
    .skill-pill:hover {
        transform: scale(1.05);
    }
    .pill-found {
        background-color: #DCFCE7;
        color: #166534;
        border: 1px solid #BBF7D0;
    }
    .pill-missing {
        background-color: #FEE2E2;
        color: #991B1B;
        border: 1px solid #FECACA;
    }
    .pill-neutral {
        background-color: #EEF2FF;
        color: #3730A3;
        border: 1px solid #C7D2FE;
    }
</style>
""", unsafe_allow_html=True)


# =========================================
# HELPER FUNCTIONS
# =========================================

def render_pills(skills, css_class="pill-neutral"):
    """Render a list of skill strings as styled pill badges."""
    html = "".join(
        f'<span class="skill-pill {css_class}">{skill}</span>'
        for skill in skills
    )
    st.markdown(html, unsafe_allow_html=True)


# =========================================
# HERO HEADER
# =========================================

st.markdown("""
<div class="hero-box">
    <h1>📄 AI Resume Analyzer & Job Recommendation System</h1>
    <p>Upload your resume to uncover top-matching roles, visualize skill gaps, and generate a personalized learning roadmap.</p>
</div>
""", unsafe_allow_html=True)


# =========================================
# RESUME UPLOAD
# =========================================

st.subheader("📤 Upload Your Resume")

uploaded_file = st.file_uploader(
    "Supported formats: PDF and DOCX",
    type=["pdf", "docx"],
    help="Upload a PDF or DOCX resume to begin analysis."
)


# =========================================
# PROCESS RESUME
# =========================================

if uploaded_file is not None:

    st.success(
        f"Uploaded successfully: **{uploaded_file.name}** "
        f"({uploaded_file.size / 1024:.2f} KB)"
    )

    try:
        with st.spinner("Analyzing your resume..."):
            # 1. Extract resume text
            extracted_text = extract_resume_text(uploaded_file)

            # 2. Clean resume text
            cleaned_text = clean_resume_text(extracted_text)

            # 3. Extract skills
            skill_dictionary = load_skill_dictionary()
            resume_skills = extract_skills(cleaned_text, skill_dictionary)

            # 4. Load job roles & rank
            job_roles = load_job_roles()
            results = rank_job_roles(cleaned_text, resume_skills, job_roles)

        st.toast("Analysis complete!", icon="✅")

        # -------------------------------------
        # Summary KPI Metrics Row
        # -------------------------------------
        k1, k2, k3 = st.columns(3)
        k1.metric("Skills Detected", len(resume_skills))
        k2.metric("Top Match Role", results.iloc[0]["job_role"])
        k3.metric("Highest Match Score", f"{results.iloc[0]['match_score']}%")

        st.write("")  # Light spacing

        # -------------------------------------
        # Interactive Tabs
        # -------------------------------------
        tab1, tab2, tab3, tab4 = st.tabs([
            "🏆 Role Matches",
            "🎯 Skill Gap Analysis",
            "📚 Learning Roadmap",
            "📥 Report & Text"
        ])

        # =====================================
        # TAB 1: ROLE MATCHES & SKILLS
        # =====================================
        with tab1:
            st.subheader("🏆 Top 3 Suitable Roles")

            top_cols = st.columns(3)
            for i, (_, row) in enumerate(results.head(3).iterrows()):
                with top_cols[i]:
                    st.markdown(f"""
                    <div class="role-card">
                        <div class="role-rank">#{i + 1} RECOMMENDED</div>
                        <div class="role-title">{row['job_role']}</div>
                        <div class="score-big">{row['match_score']}%</div>
                        <div class="role-meta">
                            Skill Coverage: <b>{row['skill_coverage']}%</b><br>
                            TF-IDF Similarity: <b>{row['tfidf_similarity']}%</b>
                        </div>
                    </div>
                    """, unsafe_allow_html=True)

            st.subheader("🧠 Detected Technical Skills")
            if resume_skills:
                display_names = [
                    s["display_name"] if "display_name" in s else s["skill"].title()
                    for s in resume_skills
                ]
                render_pills(display_names, "pill-neutral")
            else:
                st.warning("No technical skills were detected from this resume.")

            st.subheader("📊 Job Role Match Scores")
            chart_data = results.sort_values(by="match_score", ascending=True)

            fig = px.bar(
                chart_data,
                x="match_score",
                y="job_role",
                orientation="h",
                text="match_score",
                color="match_score",
                color_continuous_scale="Tealgrn",
                labels={
                    "match_score": "Match Score (%)",
                    "job_role": ""
                },
                title="Resume Match Score by Job Role"
            )
            fig.update_traces(
                texttemplate="%{text:.2f}%",
                textposition="outside"
            )
            fig.update_layout(
                xaxis_range=[0, 110],
                height=480,
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                coloraxis_showscale=False,
                margin=dict(l=10, r=20, t=40, b=10)
            )
            st.plotly_chart(fig, use_container_width=True)

        # =====================================
        # TAB 2: SKILL GAP ANALYSIS
        # =====================================
        with tab2:
            st.subheader("🎯 Analyze a Target Role")

            role_names = job_roles["job_role"].tolist()
            selected_role_name = st.selectbox(
                "Select the job role you want to analyze:",
                role_names
            )

            selected_role = job_roles[
                job_roles["job_role"] == selected_role_name
            ].iloc[0]

            matched_skills, missing_skills = analyze_skill_gap(
                resume_skills,
                selected_role
            )

            st.write(f"#### Analysis for: **{selected_role_name}**")

            st.write("### ✅ Skills Found")
            if matched_skills:
                render_pills([s.title() for s in matched_skills], "pill-found")
            else:
                st.info("No required skills for this role were detected in the resume.")

            st.write("### ⚠️ Missing / Not Detected Skills")
            if missing_skills:
                render_pills([s.title() for s in missing_skills], "pill-missing")
            else:
                st.success("All required skills were detected!")

        # =====================================
        # TAB 3: PERSONALIZED LEARNING ROADMAP
        # =====================================
        with tab3:
            st.subheader(f"📚 Learning Roadmap for {selected_role_name}")

            if missing_skills:
                roadmap = generate_learning_roadmap(missing_skills)
                for item in roadmap:
                    with st.expander(
                        f"Week {item['week']}: {item['topic']}",
                        expanded=(item["week"] == 1)
                    ):
                        st.write(item["resource"])
            else:
                st.success(
                    "No major skill gaps detected. "
                    "Continue strengthening your existing skills!"
                )

        # =====================================
        # TAB 4: PDF REPORT & EXTRACTED TEXT
        # =====================================
        with tab4:
            st.subheader("📥 Download Analysis Report")
            st.write(
                f"Generate a complete PDF report including your detected skills, "
                f"role rankings, skill-gap analysis for **{selected_role_name}**, "
                f"and your personalized learning roadmap."
            )

            # Create PDF in memory
            pdf_buffer = BytesIO()
            pdf = SimpleDocTemplate(
                pdf_buffer,
                pagesize=A4,
                rightMargin=40,
                leftMargin=40,
                topMargin=40,
                bottomMargin=40
            )

            styles = getSampleStyleSheet()
            title_style = styles["Title"]
            title_style.alignment = TA_CENTER
            heading_style = styles["Heading2"]
            normal_style = styles["BodyText"]

            story = []

            # PDF Title
            story.append(
                Paragraph(
                    "AI Resume Analyzer and Job Recommendation System",
                    title_style
                )
            )
            story.append(Spacer(1, 20))

            # Resume Information
            story.append(Paragraph("Resume Information", heading_style))
            story.append(
                Paragraph(f"<b>File Name:</b> {uploaded_file.name}", normal_style)
            )
            story.append(Spacer(1, 15))

            # Detected Skills
            story.append(Paragraph("Detected Skills", heading_style))
            if resume_skills:
                for skill in resume_skills:
                    label = skill.get("display_name", skill["skill"])
                    story.append(Paragraph(f"- {label}", normal_style))
            else:
                story.append(Paragraph("No skills detected.", normal_style))
            story.append(Spacer(1, 15))

            # Recommended Job Roles Table
            story.append(Paragraph("Recommended Job Roles", heading_style))
            role_table_data = [[
                "Rank",
                "Job Role",
                "Skill Coverage",
                "TF-IDF Similarity",
                "Match Score"
            ]]
            for index, row in results.iterrows():
                role_table_data.append([
                    str(index + 1),
                    row["job_role"],
                    f"{row['skill_coverage']:.2f}%",
                    f"{row['tfidf_similarity']:.2f}%",
                    f"{row['match_score']:.2f}%"
                ])

            role_table = Table(role_table_data, repeatRows=1)
            role_table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("ALIGN", (0, 0), (-1, -1), "CENTER"),
                ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                ("FONTSIZE", (0, 0), (-1, -1), 8)
            ]))
            story.append(role_table)
            story.append(Spacer(1, 20))

            # Target Role
            story.append(Paragraph("Target Role Analysis", heading_style))
            story.append(
                Paragraph(f"<b>Target Role:</b> {selected_role_name}", normal_style)
            )
            story.append(Spacer(1, 10))

            # Skills Found
            story.append(Paragraph("Skills Found", heading_style))
            if matched_skills:
                for skill in matched_skills:
                    story.append(Paragraph(f"- {skill.title()}", normal_style))
            else:
                story.append(Paragraph("No required skills detected.", normal_style))
            story.append(Spacer(1, 15))

            # Missing Skills
            story.append(Paragraph("Missing / Not Detected Skills", heading_style))
            if missing_skills:
                for skill in missing_skills:
                    story.append(Paragraph(f"- {skill.title()}", normal_style))
            else:
                story.append(Paragraph("No major skill gaps detected.", normal_style))
            story.append(Spacer(1, 15))

            # Learning Roadmap
            story.append(Paragraph("Personalized Learning Roadmap", heading_style))
            if missing_skills:
                roadmap = generate_learning_roadmap(missing_skills)
                for item in roadmap:
                    story.append(
                        Paragraph(
                            f"<b>Week {item['week']}: {item['topic']}</b>",
                            normal_style
                        )
                    )
                    story.append(Paragraph(item["resource"], normal_style))
                    story.append(Spacer(1, 8))
            else:
                story.append(
                    Paragraph(
                        "No major skill gaps detected. "
                        "Continue strengthening your existing skills!",
                        normal_style
                    )
                )
            story.append(Spacer(1, 20))

            # Responsible AI Disclaimer
            story.append(Paragraph("Responsible AI Disclaimer", heading_style))
            story.append(
                Paragraph(
                    "This analysis is an educational estimate based on job-related "
                    "skills and text similarity. It is not an automatic hiring or "
                    "rejection decision. Missing keywords do not necessarily mean "
                    "that the candidate lacks the underlying ability. The system "
                    "does not evaluate protected personal information.",
                    normal_style
                )
            )

            pdf.build(story)
            pdf_buffer.seek(0)

            st.download_button(
                label="📥 Download PDF Analysis Report",
                data=pdf_buffer,
                file_name="resume_analysis_report.pdf",
                mime="application/pdf"
            )

            st.divider()
            st.subheader("📄 Extracted Resume Text")
            with st.expander("View cleaned extracted text"):
                st.text(cleaned_text)

    # =========================================
    # ERROR HANDLING
    # =========================================
    except Exception as e:
        st.error(f"Unable to process the resume: {e}")
