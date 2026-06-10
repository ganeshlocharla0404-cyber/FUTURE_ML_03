from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from .models import CandidateScore, ResumeDocument
from .preprocessing import clean_text
from .skills import extract_skills, normalize_skill


def score_resumes(
    job_description: str,
    required_skills: list[str],
    resumes: list[ResumeDocument],
    similarity_weight: float = 0.6,
) -> list[CandidateScore]:
    if not resumes:
        return []

    required = sorted({normalize_skill(skill) for skill in required_skills if skill})
    skill_weight = 1 - similarity_weight

    corpus = [clean_text(job_description)] + [clean_text(resume.text) for resume in resumes]
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(corpus)
    similarities = cosine_similarity(matrix[0:1], matrix[1:]).flatten()

    scores = []
    for resume, similarity in zip(resumes, similarities, strict=True):
        extracted = extract_skills(resume.text)
        matched = sorted(set(extracted).intersection(required))
        missing = sorted(set(required).difference(matched))
        skill_score = len(matched) / len(required) if required else 0.0
        final_score = similarity_weight * similarity + skill_weight * skill_score

        scores.append(
            CandidateScore(
                candidate_name=resume.candidate_name,
                final_score=round(final_score * 100, 2),
                similarity_score=round(float(similarity) * 100, 2),
                skill_score=round(skill_score * 100, 2),
                matched_skills=matched,
                missing_skills=missing,
                source=resume.source,
            )
        )

    return sorted(scores, key=lambda score: score.final_score, reverse=True)

