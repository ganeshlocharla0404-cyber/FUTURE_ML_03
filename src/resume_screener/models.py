from dataclasses import dataclass


@dataclass(frozen=True)
class ResumeDocument:
    candidate_name: str
    text: str
    source: str


@dataclass(frozen=True)
class CandidateScore:
    candidate_name: str
    final_score: float
    similarity_score: float
    skill_score: float
    matched_skills: list[str]
    missing_skills: list[str]
    source: str

