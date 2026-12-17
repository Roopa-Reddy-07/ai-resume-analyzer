# AI Resume Analyzer and Job Recommendation System

## 📌 Project Overview

The **AI Resume Analyzer and Job Recommendation System** is an NLP-based application that analyzes a candidate's resume and compares it with predefined job-role requirements.

The system extracts resume text, identifies technical skills, calculates job-role match scores, recommends suitable roles, identifies missing skills, and generates a personalized learning roadmap.

It features a modern, interactive **Streamlit dashboard** styled with a custom light-indigo theme, tabbed navigation, KPI summary metrics, hoverable recommendation cards, skill pill badges, and downloadable PDF analysis reports.

---

## 🎯 Project Objective

The main objective of this project is to help students understand how well their resume matches different technical job roles.

The system focuses on:
- Technical skills
- Projects
- Education
- Relevant experience
- Job-role requirements

The generated match score is an educational estimate and should not be considered an automatic hiring or rejection decision.

---

## ❗ Problem Statement

Students often do not know whether their resumes contain the skills expected for a particular job role. This project provides a simple, explainable system that analyzes resume content and compares it with predefined job-role requirements to help users:

- Understand suitable job roles
- Identify existing skills
- Find missing skills and skill gaps
- Follow a personalized weekly learning roadmap

---

## ✨ Key Features

- 📄 Upload **PDF** and **DOCX** resumes
- 🔍 Extract, clean, and normalize resume text
- 🧠 Identify technical skills using a controlled skill dictionary
- 💼 Compare resumes against 8 predefined technical job roles
- 📊 Calculate weighted job-role match scores (Skill Coverage + TF-IDF Similarity)
- 🎨 Modern UI with a custom light-indigo theme, gradient hero banner, KPI metrics, hoverable recommendation cards, and styled skill pill badges
- 🗂️ Clean **tabbed navigation** (`Role Matches`, `Skill Gap Analysis`, `Learning Roadmap`, `Report & Text`)
- 🏆 Recommend the top three suitable roles
- ⚠️ Highlight matched and missing skills for any selected target role
- 📚 Generate personalized weekly learning roadmaps
- 📈 Interactive Plotly match-score bar chart
- 📥 Download a formatted PDF analysis report

---

## 🔄 Project Workflow

```text
Upload Resume (PDF / DOCX)
      ↓
Extract Resume Text
      ↓
Clean and Normalize Text
      ↓
Extract Technical Skills
      ↓
Load Job-Role Requirements
      ↓
Calculate Skill Coverage & TF-IDF Similarity
      ↓
Calculate Final Match Score & Rank Job Roles
      ↓
Display Interactive Tabbed Dashboard
  ├── Tab 1: Top 3 Role Matches, Skill Pills & Plotly Chart
  ├── Tab 2: Target-Role Skill Gap Analysis
  ├── Tab 3: Personalized Learning Roadmap
  └── Tab 4: Downloadable PDF Report & Extracted Text
```

---

## 🏗️ System Architecture

The project workflow is represented in the architecture diagram below.

![System Architecture](architecture_diagram.png)

---

## 🛠️ Technologies Used

- **Programming Language:** Python
- **Resume Processing:** pypdf, python-docx
- **Data Processing:** Pandas, NumPy
- **NLP & Matching:** Scikit-learn, TF-IDF, Cosine Similarity, Keyword-based Skill Extraction
- **Visualization:** Plotly
- **User Interface:** Streamlit (with custom CSS & `.streamlit/config.toml` theming)
- **Report Generation:** ReportLab

---

## 💼 Supported Job Roles

Job-role requirements are stored in `data/job_roles.csv`:

1. Data Analyst
2. Data Scientist
3. Python Developer
4. Full Stack Developer
5. Machine Learning Engineer
6. AI Engineer
7. NLP Engineer
8. Computer Vision Engineer

---

## 🧠 Skill Extraction

The system uses a controlled skill dictionary (`data/skill_dictionary.csv`) to identify technical skills across categories such as:

- Programming
- Databases
- Data Science
- Machine Learning
- Deep Learning
- Computer Vision
- NLP
- Web Development
- Cloud & DevOps
- Tools

---

## 📊 Job Matching Method

The final match score combines two components:

1. **Skill Coverage (70%)** — percentage of required skills for a job role found in the resume:
   `Skill Coverage = (Matched Required Skills / Total Required Skills) × 100`
2. **TF-IDF Similarity (30%)** — cosine similarity between TF-IDF vectors of the resume text and job description.

**Final Match Score:**
`Final Match Score = 0.70 × Skill Coverage + 0.30 × TF-IDF Similarity`

---

## ⚠️ Skill-Gap Analysis & Learning Roadmap

After selecting a target job role in the **Skill Gap Analysis** tab, the app displays:
- **Skills Found** (green pill badges)
- **Missing / Not Detected Skills** (red pill badges)

In the **Learning Roadmap** tab, missing skills are mapped to a rule-based weekly study plan with actionable topics and resources.

---

## 🖥️ Streamlit Dashboard

The upgraded dashboard is organized into four interactive tabs:

1. **🏆 Role Matches:** Top 3 hoverable role recommendation cards, detected skill pills, and a horizontal Plotly bar chart of match scores.
2. **🎯 Skill Gap Analysis:** Target-role selector showing matched and missing skills.
3. **📚 Learning Roadmap:** Expandable weekly roadmap cards tailored to the selected role's skill gaps.
4. **📥 Report & Text:** One-click downloadable PDF analysis report (including resume file name, detected skills, role rankings, skill-gap analysis, roadmap, and Responsible AI disclaimer) plus an expandable view of the cleaned resume text.

---

## 🧪 Testing and Evaluation

The application was tested using five fictional sample resumes representing different technical job roles. Detailed functional test cases are documented in `tests/testing_sheet.csv`.

| Test | Resume Type | Expected Role | Actual Role | Match Score | Result |
|---|---|---|---|---:|---|
| 1 | Data Analyst | Data Analyst | Data Analyst | 66.61% | ✅ PASS |
| 2 | Machine Learning | Machine Learning Engineer | Machine Learning Engineer | 84.33% | ✅ PASS |
| 3 | NLP | NLP Engineer | NLP Engineer | 79.94% | ✅ PASS |
| 4 | Full Stack | Full Stack Developer | Full Stack Developer | 78.70% | ✅ PASS |
| 5 | AI Engineer | AI Engineer | AI Engineer | 71.45% | ✅ PASS |

**Result: 5 out of 5 functional role-matching tests passed.**

Testing also covered PDF/DOCX uploads, text extraction, skill extraction, match-score calculation, skill-gap analysis, roadmap generation, Plotly visualization, PDF report generation, invalid file rejection, and Responsible AI checks.

> These tests are functional validation using controlled sample resumes. They do not represent real-world hiring accuracy.

---

## 📁 Project Structure

```text
ai_resume_analyzer/
│
├── .streamlit/
│   └── config.toml
│
├── data/
│   ├── job_roles.csv
│   └── skill_dictionary.csv
│
├── sample_resumes/
│   ├── resume_data_analyst.pdf
│   ├── resume_ml_engineer.pdf
│   ├── resume_nlp_engineer.pdf
│   ├── resume_full_stack.pdf
│   └── resume_ai_engineer.pdf
│
├── reports/
├── tests/
│   └── testing_sheet.csv
│
├── app.py
├── resume_parser.py
├── text_cleaner.py
├── skill_extractor.py
├── job_matcher.py
├── roadmap_generator.py
├── architecture_diagram.png
├── requirements.txt
├── README.md
└── .gitignore
```

---

## ⚙️ Installation & Running Locally

### 1. Clone the Repository
```bash
git clone [https://github.com/Roopa-Reddy-07/ai-resume-analyzer.git](https://github.com/Roopa-Reddy-07/ai-resume-analyzer.git)
cd ai-resume-analyzer
```

### 2. Create and Activate a Virtual Environment
```bash
python -m venv venv
```
- **Windows (PowerShell):** `.\venv\Scripts\Activate.ps1`
- **Mac / Linux:** `source venv/bin/activate`

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
```bash
streamlit run app.py
```

---

## 🚀 Live Demo

**Live Application:**  
https://ai-resume-analyzer-bkukrmjraegv6ppmehrrjc.streamlit.app/

---

## 🚀 Future Enhancements

- Semantic matching using Sentence Transformers
- Improved NLP-based skill extraction (e.g., spaCy)
- Custom job-description upload
- Resume section detection and LLM-powered feedback
- FastAPI backend and Docker deployment
- Database support and user authentication
- Larger and more diverse evaluation datasets

---

## 🛡️ Responsible AI & Disclaimer

This application is designed strictly for educational and career-guidance purposes.

- It does **not** make automatic hiring or rejection decisions.
- It does **not** evaluate protected personal information.
- It focuses solely on job-related information such as skills, projects, education, and relevant experience.
- Match scores are estimates based on keyword/skill matching and text similarity; a missing keyword does not necessarily mean a candidate lacks the underlying ability.
- All sample resumes used for testing are fictional.

---

## 👩‍💻 Project Type

**Student Project / NLP / Machine Learning / Career Guidance Application**
