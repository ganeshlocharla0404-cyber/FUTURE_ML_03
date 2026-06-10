from .preprocessing import clean_text


DEFAULT_SKILLS = [
    "python",
    "machine learning",
    "deep learning",
    "data preprocessing",
    "feature engineering",
    "sql",
    "pandas",
    "numpy",
    "scikit-learn",
    "sklearn",
    "nlp",
    "natural language processing",
    "data visualization",
    "matplotlib",
    "seaborn",
    "power bi",
    "excel",
    "statistics",
    "model evaluation",
    "classification",
    "regression",
    "git",
    "docker",
    "api",
    "streamlit",
]


ALIASES = {
    "natural language processing": "nlp",
    "sklearn": "scikit-learn",
}


def normalize_skill(skill: str) -> str:
    cleaned = clean_text(skill)
    return ALIASES.get(cleaned, cleaned)


def parse_required_skills(raw_skills: str) -> list[str]:
    skills = [normalize_skill(skill) for skill in raw_skills.split(",")]
    return sorted({skill for skill in skills if skill})


def extract_skills(text: str, vocabulary: list[str] | None = None) -> list[str]:
    cleaned_text = clean_text(text)
    skills = vocabulary or DEFAULT_SKILLS
    found = set()

    for skill in skills:
        normalized = normalize_skill(skill)
        pattern = rf"(?<![a-z0-9]){re_escape_skill(skill)}(?![a-z0-9])"
        if skill in cleaned_text or normalized in cleaned_text:
            found.add(normalized)
        elif __import__("re").search(pattern, cleaned_text):
            found.add(normalized)

    return sorted(found)


def re_escape_skill(skill: str) -> str:
    return __import__("re").escape(clean_text(skill))

