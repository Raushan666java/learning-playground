import os
import tempfile
from pathlib import Path
from typing import Tuple, List, Optional
from io import BytesIO

from app.models.schemas import DocumentType


class DocumentParser:
    SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".pptx", ".txt"}

    @staticmethod
    def detect_type(filename: str) -> DocumentType:
        ext = Path(filename).suffix.lower()
        mapping = {
            ".pdf": DocumentType.pdf,
            ".docx": DocumentType.docx,
            ".pptx": DocumentType.pptx,
            ".txt": DocumentType.txt,
        }
        if ext not in mapping:
            raise ValueError(f"Unsupported file type: {ext}. Supported: {list(mapping.keys())}")
        return mapping[ext]

    @staticmethod
    def parse_pdf(file_bytes: bytes) -> Tuple[str, int]:
        try:
            import PyPDF2
        except ImportError:
            raise ImportError("PyPDF2 is required for PDF parsing. Install with: pip install PyPDF2")

        reader = PyPDF2.PdfReader(BytesIO(file_bytes))
        pages = []
        for page in reader.pages:
            text = page.extract_text()
            if text.strip():
                pages.append(text)
        full_text = "\n\n".join(pages)
        return full_text, len(reader.pages)

    @staticmethod
    def parse_docx(file_bytes: bytes) -> Tuple[str, Optional[int]]:
        try:
            import docx
        except ImportError:
            raise ImportError("python-docx is required for DOCX parsing. Install with: pip install python-docx")

        doc = docx.Document(BytesIO(file_bytes))
        paragraphs = [p.text for p in doc.paragraphs if p.text.strip()]
        full_text = "\n\n".join(paragraphs)
        return full_text, None

    @staticmethod
    def parse_pptx(file_bytes: bytes) -> Tuple[str, int]:
        try:
            from pptx import Presentation
        except ImportError:
            raise ImportError("python-pptx is required for PPTX parsing. Install with: pip install python-pptx")

        prs = Presentation(BytesIO(file_bytes))
        slides_text = []
        for slide in prs.slides:
            slide_content = []
            for shape in slide.shapes:
                if shape.has_text_frame:
                    for paragraph in shape.text_frame.paragraphs:
                        text = paragraph.text.strip()
                        if text:
                            slide_content.append(text)
            if slide_content:
                slides_text.append("\n".join(slide_content))
        full_text = "\n\n---\n\n".join(slides_text)
        return full_text, len(prs.slides)

    @staticmethod
    def parse_txt(file_bytes: bytes) -> Tuple[str, Optional[int]]:
        return file_bytes.decode("utf-8", errors="replace"), None

    def parse(self, filename: str, file_bytes: bytes) -> Tuple[str, Optional[int]]:
        doc_type = self.detect_type(filename)
        parsers = {
            DocumentType.pdf: self.parse_pdf,
            DocumentType.docx: self.parse_docx,
            DocumentType.pptx: self.parse_pptx,
            DocumentType.txt: self.parse_txt,
        }
        parser = parsers[doc_type]
        return parser(file_bytes)

    def parse_to_chunks(self, filename: str, file_bytes: bytes, chunk_size: int = 1000, overlap: int = 200) -> Tuple[List[str], Optional[int]]:
        text, page_count = self.parse(filename, file_bytes)
        from app.services.chunker import TextChunker
        chunker = TextChunker(strategy="recursive", chunk_size=chunk_size, overlap=overlap)
        chunks = chunker.chunk(text)
        return chunks, page_count
