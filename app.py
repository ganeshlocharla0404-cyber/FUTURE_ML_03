from pathlib import Path
import tempfile

import pandas as pd
import streamlit as st

from src.resume_screener.models import ResumeDocument
from src.resume_screener.parser import load_resume, load_resumes_from_directory
from src.resume_screener.scoring import score_resumes
from src.resume_screener.skills import parse_required_skills


ROOT = Path(__file__).parent
SAMPLE_DIR = ROOT / "data" / "sample_resumes"
DEFAULT_JOB_DESCRIPTION = (ROOT / "data" / "job_description.txt").read_text(
    encoding="utf-8"
)
DEFAULT_SKILLS = (
    "Python, Machine Learning, Data Preprocessing, SQL, Pandas, NumPy, "
    "Scikit-learn, NLP, Data Visualization, Model Evaluation"
)


st.set_page_config(page_title="Resume Screening System", layout="wide")

st.title("Resume Screening and Candidate Ranking System")
st.caption("Explainable NLP dashboard for ranking resumes against a job role.")

with st.sidebar:
    st.header("Job Role")
    job_description = st.text_area(
        "Job description",
        value=DEFAULT_JOB_DESCRIPTION,
        height=260,
    )
    required_skills_raw = st.text_area(
        "Required skills",
        value=DEFAULT_SKILLS,
        height=110,
        help="Enter comma-separated skills.",
    )
    use_samples = st.toggle("Use sample resumes", value=True)
    uploaded_files = st.file_uploader(
        "Upload resumes",
        type=["txt", "pdf"],
        accept_multiple_files=True,
    )


def load_uploaded_resumes() -> list[ResumeDocument]:
    resumes = []
    for uploaded_file in uploaded_files:
        suffix = Path(uploaded_file.name).suffix
        with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as temp_file:
            temp_file.write(uploaded_file.getbuffer())
            temp_path = Path(temp_file.name)

        resume = load_resume(temp_path)
        resumes.append(
            ResumeDocument(
                candidate_name=Path(uploaded_file.name).stem.replace("_", " ").title(),
                text=resume.text,
                source=uploaded_file.name,
            )
        )
        temp_path.unlink(missing_ok=True)
    return resumes


resumes = []
if use_samples:
    resumes.extend(load_resumes_from_directory(SAMPLE_DIR))
if uploaded_files:
    resumes.extend(load_uploaded_resumes())

required_skills = parse_required_skills(required_skills_raw)
scores = score_resumes(job_description, required_skills, resumes)

metric_cols = st.columns(3)
metric_cols[0].metric("Resumes screened", len(resumes))
metric_cols[1].metric("Required skills", len(required_skills))
metric_cols[2].metric("Top score", f"{scores[0].final_score:.2f}%" if scores else "N/A")

if not scores:
    st.info("Add at least one resume to generate rankings.")
    st.stop()

results_df = pd.DataFrame(
    [
        {
            "Rank": index + 1,
            "Candidate": score.candidate_name,
            "Final Score": score.final_score,
            "Text Similarity": score.similarity_score,
            "Skill Coverage": score.skill_score,
            "Matched Skills": ", ".join(score.matched_skills),
            "Missing Skills": ", ".join(score.missing_skills),
        }
        for index, score in enumerate(scores)
    ]
)

st.subheader("Candidate Ranking")
st.dataframe(results_df, use_container_width=True, hide_index=True)

csv = results_df.to_csv(index=False).encode("utf-8")
st.download_button(
    "Download ranked candidates CSV",
    data=csv,
    file_name="ranked_candidates.csv",
    mime="text/csv",
)

st.subheader("Candidate Explanations")
for index, score in enumerate(scores, start=1):
    with st.expander(f"#{index} {score.candidate_name} - {score.final_score:.2f}%"):
        left, right, third = st.columns(3)
        left.metric("Final score", f"{score.final_score:.2f}%")
        right.metric("Text similarity", f"{score.similarity_score:.2f}%")
        third.metric("Skill coverage", f"{score.skill_score:.2f}%")

        st.write("Matched skills")
        st.success(", ".join(score.matched_skills) if score.matched_skills else "No required skills matched.")

        st.write("Missing skills")
        st.warning(", ".join(score.missing_skills) if score.missing_skills else "No required skills missing.")

