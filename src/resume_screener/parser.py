from pathlib import Path

from .models import ResumeDocument
from .preprocessing import infer_candidate_name


def read_text_file(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def read_pdf_file(path: Path) -> str:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise RuntimeError("Install pypdf to read PDF resumes.") from exc

    reader = PdfReader(str(path))
    pages = [page.extract_text() or "" for page in reader.pages]
    return "\n".join(pages)


def load_resume(path: Path) -> ResumeDocument:
    suffix = path.suffix.lower()
    if suffix == ".txt":
        text = read_text_file(path)
    elif suffix == ".pdf":
        text = read_pdf_file(path)
    else:
        raise ValueError(f"Unsupported resume format: {path.suffix}")

    return ResumeDocument(
        candidate_name=infer_candidate_name(path.name),
        text=text,
        source=path.name,
    )


def load_resumes_from_directory(directory: Path) -> list[ResumeDocument]:
    paths = sorted(
        path for path in directory.iterdir() if path.suffix.lower() in {".txt", ".pdf"}
    )
    return [load_resume(path) for path in paths]

