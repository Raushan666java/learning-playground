import io
import re
import os
import tempfile
from pathlib import Path
from typing import Optional

import pdfplumber
from docx import Document


class OCRService:
    SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".doc", ".txt"}

    def extract_text(self, file_path: str) -> str:
        ext = Path(file_path).suffix.lower()
        if ext not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(
                f"Unsupported file format '{ext}'. "
                f"Supported: {', '.join(self.SUPPORTED_EXTENSIONS)}"
            )
        extractor = {
            ".pdf": self._extract_pdf,
            ".docx": self._extract_docx,
            ".doc": self._extract_docx,
            ".txt": self._extract_txt,
        }
        return extractor[ext](file_path)

    def extract_text_from_bytes(
        self, content: bytes, filename: str
    ) -> str:
        ext = Path(filename).suffix.lower()
        if ext not in self.SUPPORTED_EXTENSIONS:
            raise ValueError(f"Unsupported file format '{ext}'")
        if ext == ".pdf":
            return self._extract_pdf_bytes(content)
        elif ext in (".docx", ".doc"):
            return self._extract_docx_bytes(content)
        elif ext == ".txt":
            return content.decode("utf-8", errors="replace")
        return ""

    def _extract_pdf(self, file_path: str) -> str:
        text_parts = []
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
                tables = page.extract_tables()
                for table in tables:
                    for row in table:
                        row_text = " | ".join(
                            cell if cell else "" for cell in row
                        )
                        text_parts.append(row_text)
        raw = "\n".join(text_parts)
        return self._clean_text(raw)

    def _extract_pdf_bytes(self, content: bytes) -> str:
        text_parts = []
        with pdfplumber.open(io.BytesIO(content)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text_parts.append(page_text)
                tables = page.extract_tables()
                for table in tables:
                    for row in table:
                        row_text = " | ".join(
                            cell if cell else "" for cell in row
                        )
                        text_parts.append(row_text)
        raw = "\n".join(text_parts)
        return self._clean_text(raw)

    def _extract_docx(self, file_path: str) -> str:
        doc = Document(file_path)
        return self._extract_docx_inner(doc)

    def _extract_docx_bytes(self, content: bytes) -> str:
        doc = Document(io.BytesIO(content))
        return self._extract_docx_inner(doc)

    def _extract_docx_inner(self, doc: Document) -> str:
        paragraphs = []
        for para in doc.paragraphs:
            if para.text.strip():
                paragraphs.append(para.text)
        tables = []
        for table in doc.tables:
            for row in table.rows:
                cells = [cell.text.strip() for cell in row.cells]
                tables.append(" | ".join(cells))
        raw = "\n".join(paragraphs + tables)
        return self._clean_text(raw)

    def _extract_txt(self, file_path: str) -> str:
        with open(file_path, "r", encoding="utf-8", errors="replace") as f:
            return self._clean_text(f.read())

    def _clean_text(self, text: str) -> str:
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = re.sub(r"[ \t]{2,}", " ", text)
        text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f]", "", text)
        return text.strip()


ocr_service = OCRService()
