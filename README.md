# Resume Screening and Candidate Ranking System

An explainable NLP project that screens resumes against a job description, ranks candidates by role fit, and highlights missing skills. Built for Future Interns Machine Learning Task 3.

## Project Highlights

- Reads resume text from `.txt` files and optional uploaded PDFs
- Cleans and preprocesses unstructured resume text
- Extracts technical and professional skills from resumes
- Compares resumes with a job description using TF-IDF cosine similarity
- Calculates skill coverage for required job skills
- Ranks candidates with a transparent weighted score
- Explains why each candidate ranked higher or lower
- Provides a Streamlit dashboard for recruiter-friendly review

## Dashboard Preview

![Resume screening dashboard](screenshots/dashboard.png)

## Scoring Logic

Each candidate receives a final score from two signals:

- **Semantic match, 60%**: TF-IDF cosine similarity between the job description and resume text.
- **Skill coverage, 40%**: Percentage of required job skills found in the resume.

This keeps the system practical and explainable. A candidate ranks higher when their resume is similar to the job role and includes more of the required skills.

## Project Structure

```text
resume-screening-system/
├── app.py
├── data/
│   ├── job_description.txt
│   └── sample_resumes/
├── src/
│   └── resume_screener/
│       ├── __init__.py
│       ├── models.py
│       ├── parser.py
│       ├── preprocessing.py
│       ├── scoring.py
│       └── skills.py
├── tests/
│   └── test_scoring.py
├── requirements.txt
└── README.md
```

## Run Locally in VS Code

1. Open this folder in VS Code.
2. Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

3. Install dependencies:

```powershell
pip install -r requirements.txt
```

4. Start the app:

```powershell
streamlit run app.py
```

## Run Tests

```powershell
pytest
```

## How to Use

1. Paste or edit the job description in the sidebar.
2. Add required skills as comma-separated values.
3. Upload resumes as `.txt` or `.pdf` files, or use the provided sample resumes.
4. Review the ranked candidate table.
5. Open each candidate explanation to see matched skills, missing skills, and score components.

## Resume Value

This project demonstrates:

- Natural Language Processing
- Text preprocessing
- TF-IDF vectorization
- Cosine similarity
- Skill extraction
- Explainable candidate ranking
- Streamlit dashboard development
- Clean Python project structure

## Future Improvements

- Add named entity recognition for education, experience, and companies
- Store results in a database
- Add role-specific skill weighting
- Export ranked results to CSV or PDF
- Add LLM-assisted resume feedback with human review
