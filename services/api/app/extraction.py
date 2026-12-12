"""Local text extraction from uploaded .docx and .pdf files.

Files are read in memory and discarded after the request; nothing is written
to disk or sent anywhere. Only the text layer is extracted: scanned PDFs
without a text layer return a warning instead of guessed text.
"""

import io
import zipfile

from docx import Document
from pydantic import BaseModel
from pypdf import PdfReader
from pypdf.errors import PdfReadError

from .clauses import MAX_CONTRACT_CHARACTERS

MAX_UPLOAD_BYTES = 5_000_000
MAX_DOCX_UNCOMPRESSED_BYTES = 50_000_000
MAX_PDF_PAGES = 300


class ExtractionRejected(ValueError):
    pass


class ExtractedText(BaseModel):
    title: str
    file_type: str
    text: str
    characters: int
    truncated: bool
    warnings: list[str]


def _docx_text(data: bytes) -> str:
    try:
        with zipfile.ZipFile(io.BytesIO(data)) as archive:
            if "word/document.xml" not in archive.namelist():
                raise ExtractionRejected("This .docx file has no document body.")
            if sum(info.file_size for info in archive.infolist()) > MAX_DOCX_UNCOMPRESSED_BYTES:
                raise ExtractionRejected("This .docx file expands to more than 50 MB and was not opened.")
    except zipfile.BadZipFile as exc:
        raise ExtractionRejected("This file is not a valid .docx document.") from exc
    document = Document(io.BytesIO(data))
    parts = [p.text for p in document.paragraphs]
    for table in document.tables:
        for row in table.rows:
            parts.append(" | ".join(cell.text for cell in row.cells))
    return "\n".join(part for part in parts if part.strip())


def _pdf_text(data: bytes, warnings: list[str]) -> str:
    try:
        reader = PdfReader(io.BytesIO(data))
        if reader.is_encrypted:
            raise ExtractionRejected("Password-protected PDFs cannot be read. Remove the password and upload again.")
        pages = reader.pages
        if len(pages) > MAX_PDF_PAGES:
            warnings.append(f"Only the first {MAX_PDF_PAGES} of {len(pages)} pages were read.")
        texts = [page.extract_text() or "" for page in list(pages)[:MAX_PDF_PAGES]]
    except PdfReadError as exc:
        raise ExtractionRejected("This file is not a readable PDF.") from exc
    if any(not t.strip() for t in texts):
        empty = sum(not t.strip() for t in texts)
        warnings.append(f"{empty} page(s) had no text layer (likely scanned); their content is missing.")
    return "\n".join(texts)


def extract_text(filename: str, data: bytes) -> ExtractedText:
    if len(data) > MAX_UPLOAD_BYTES:
        raise ExtractionRejected("Files are limited to 5 MB.")
    warnings: list[str] = []
    if data.startswith(b"%PDF-"):
        file_type, text = "pdf", _pdf_text(data, warnings)
    elif data.startswith(b"PK\x03\x04"):
        file_type, text = "docx", _docx_text(data)
    else:
        raise ExtractionRejected("Upload a .docx or .pdf file.")

    text = text.replace("\x00", "").strip()
    if not text:
        raise ExtractionRejected("No text could be extracted from this file.")
    truncated = len(text) > MAX_CONTRACT_CHARACTERS
    if truncated:
        text = text[:MAX_CONTRACT_CHARACTERS]
        warnings.append(f"Text was cut to the first {MAX_CONTRACT_CHARACTERS:,} characters.")
    title = (filename.rsplit("/", 1)[-1].rsplit("\\", 1)[-1] or "Uploaded contract")[:200]
    return ExtractedText(title=title, file_type=file_type, text=text, characters=len(text),
                         truncated=truncated, warnings=warnings)
