import io
import zipfile

from docx import Document
from fastapi.testclient import TestClient
from pypdf import PdfWriter

from app.main import app

client = TestClient(app)


def upload(name: str, data: bytes):
    return client.post("/api/extract-text", files={"file": (name, data, "application/octet-stream")})


def make_docx() -> bytes:
    document = Document()
    document.add_paragraph("1. Governing Law")
    document.add_paragraph("This Agreement is governed by the laws of England.")
    table = document.add_table(rows=1, cols=2)
    table.rows[0].cells[0].text = "Fees"
    table.rows[0].cells[1].text = "Invoiced monthly"
    buffer = io.BytesIO()
    document.save(buffer)
    return buffer.getvalue()


def test_docx_paragraphs_and_tables_are_extracted() -> None:
    response = upload("msa.docx", make_docx())
    assert response.status_code == 200, response.text
    body = response.json()
    assert body["file_type"] == "docx" and body["title"] == "msa.docx"
    assert "governed by the laws of England" in body["text"]
    assert "Fees | Invoiced monthly" in body["text"]


def test_pdf_without_text_layer_is_reported() -> None:
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    buffer = io.BytesIO()
    writer.write(buffer)
    response = upload("scan.pdf", buffer.getvalue())
    assert response.status_code == 422
    assert "No text" in response.json()["detail"]


def test_encrypted_pdf_is_rejected() -> None:
    writer = PdfWriter()
    writer.add_blank_page(width=200, height=200)
    writer.encrypt("secret")
    buffer = io.BytesIO()
    writer.write(buffer)
    assert "Password-protected" in upload("locked.pdf", buffer.getvalue()).json()["detail"]


def test_other_files_and_fake_docx_are_rejected() -> None:
    assert upload("notes.txt", b"plain text contract").status_code == 422
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as z:
        z.writestr("hello.txt", "not a docx")
    assert "no document body" in upload("fake.docx", archive.getvalue()).json()["detail"]


def test_oversized_upload_is_rejected() -> None:
    assert "5 MB" in upload("big.pdf", b"%PDF-" + b"0" * 5_000_001).json()["detail"]
