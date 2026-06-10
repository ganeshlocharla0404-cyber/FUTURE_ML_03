from src.resume_screener.models import ResumeDocument
from src.resume_screener.scoring import score_resumes
from src.resume_screener.skills import extract_skills, parse_required_skills


def test_extract_skills_normalizes_aliases():
    text = "Built NLP models with Python and sklearn."

    skills = extract_skills(text)

    assert "nlp" in skills
    assert "python" in skills
    assert "scikit-learn" in skills


def test_score_resumes_ranks_best_match_first():
    job = "Need Python machine learning, SQL, pandas, and model evaluation."
    required = parse_required_skills("Python, Machine Learning, SQL, Pandas, Model Evaluation")
    resumes = [
        ResumeDocument(
            candidate_name="Strong Candidate",
            text="Python machine learning projects with SQL, pandas, and model evaluation.",
            source="strong.txt",
        ),
        ResumeDocument(
            candidate_name="Weak Candidate",
            text="Java backend developer with REST API experience.",
            source="weak.txt",
        ),
    ]

    scores = score_resumes(job, required, resumes)

    assert scores[0].candidate_name == "Strong Candidate"
    assert scores[0].final_score > scores[1].final_score
    assert "sql" in scores[0].matched_skills

