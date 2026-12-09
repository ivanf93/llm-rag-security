from pathlib import Path
from pypdf import PdfReader
import markdown
import re


def load_txt(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def load_md(path: Path) -> str:
    raw = path.read_text(encoding="utf-8", errors="ignore")
    html = markdown.markdown(raw)
    text = re.sub("<[^<]+?>", "", html)
    return text


def load_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    pages = []

    for page in reader.pages:
        text = page.extract_text()
        if text:
            pages.append(text)

    return "\n".join(pages)


def load_document(path: Path) -> str:
    suffix = path.suffix.lower()

    if suffix == ".txt":
        return load_txt(path)

    if suffix == ".md":
        return load_md(path)

    if suffix == ".pdf":
        return load_pdf(path)

    raise ValueError(f"Unsupported file type: {path}")
