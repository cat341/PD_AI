
from pathlib import Path

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"

KNOWLEDGE_DIR.mkdir(exist_ok=True)


def list_documents():
    return sorted(
        file.name
        for file in KNOWLEDGE_DIR.glob("*.txt")
        if file.is_file()
    )


def load_document(filename):
    if filename not in list_documents():
        raise FileNotFoundError(
            "Documento não encontrado."
        )

    path = KNOWLEDGE_DIR / filename
    content = path.read_text(encoding="utf-8")

    if len(content) > 5000:
        raise ValueError("Documento muito grande.")

    return content
