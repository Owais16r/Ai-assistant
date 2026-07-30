import os
import PyPDF2
from docx import Document

class DocumentParser:
    @staticmethod
    def parse_file(file_path: str, file_ext: str) -> str:
        text = ""
        if file_ext.lower() == ".pdf":
            with open(file_path, "rb") as f:
                reader = PyPDF2.PdfReader(f)
                for page in reader.pages:
                    text += page.extract_text() or ""
        elif file_ext.lower() in [".docx", ".doc"]:
            doc = Document(file_path)
            for para in doc.paragraphs:
                text += para.text + "\n"
        elif file_ext.lower() == ".txt":
            with open(file_path, "r", encoding="utf-8") as f:
                text = f.read()
        return text
