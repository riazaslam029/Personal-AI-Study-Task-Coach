import os
import json
from pathlib import Path
from typing import List, Dict

from pypdf import PdfReader
from dotenv import load_dotenv

load_dotenv()

NOTES_DIR = Path("./data/notes")
TASKS_DIR = Path("./data/tasks")
TASKS_FILE = TASKS_DIR / "tasks.json"


def ensure_dirs() -> None:
    NOTES_DIR.mkdir(parents=True, exist_ok=True)
    TASKS_DIR.mkdir(parents=True, exist_ok=True)
    if not TASKS_FILE.exists():
        TASKS_FILE.write_text(json.dumps([], indent=2))


def save_uploaded_files(uploaded_files) -> List[str]:
    ensure_dirs()
    saved = []
    for f in uploaded_files:
        dest = NOTES_DIR / f.name
        with open(dest, "wb") as out:
            out.write(f.getbuffer())
        saved.append(str(dest))
    return saved


def load_text_from_pdf(path: Path) -> str:
    reader = PdfReader(str(path))
    parts = []
    for page in reader.pages:
        txt = page.extract_text()
        if txt:
            parts.append(txt)
    return "\n\n".join(parts)


def load_text_from_file(path: Path) -> str:
    if path.suffix.lower() == ".pdf":
        return load_text_from_pdf(path)
    return path.read_text(encoding="utf-8", errors="ignore")


def load_all_notes() -> Dict[str, str]:
    ensure_dirs()
    docs = {}
    for p in NOTES_DIR.iterdir():
        if p.is_file() and (p.suffix.lower() == ".pdf" or p.suffix.lower() in {".txt", ".md", ".csv"}):
            try:
                docs[p.name] = load_text_from_file(p)
            except Exception as e:
                docs[p.name] = f"[ERROR loading {p.name}: {e}]"
    return docs
