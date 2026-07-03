import os
from pathlib import Path
from datetime import datetime
from typing import Dict, List

import PyPDF2
from docx import Document

def get_file_metadata(filepath: str) -> Dict:
    """
    Returns metadata of a file.
    """

    path = Path(filepath)

    stat = path.stat()

    return {
        "name": path.name,
        "extension": path.suffix,
        "size": stat.st_size,
        "modified": datetime.fromtimestamp(
            stat.st_mtime
        ).strftime("%Y-%m-%d %H:%M:%S")
    }

def read_txt(filepath: str) -> str:
    """
    Reads a text file.
    """

    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()

def read_docx(filepath: str) -> str:
    """
    Reads a DOCX file.
    """

    doc = Document(filepath)

    text = []

    for para in doc.paragraphs:
        text.append(para.text)

    return "\n".join(text)

def read_pdf(filepath: str) -> str:
    """
    Reads a PDF file.
    """

    text = ""

    with open(filepath, "rb") as file:

        reader = PyPDF2.PdfReader(file)

        for page in reader.pages:

            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

    return text

def read_file(filepath: str) -> Dict:
    """
    Reads TXT, DOCX, and PDF files.
    Returns extracted content and metadata.
    """

    try:

        path = Path(filepath)

        if not path.exists():
            return {
                "success": False,
                "error": "File does not exist."
            }

        extension = path.suffix.lower()

        if extension == ".txt":
            content = read_txt(filepath)

        elif extension == ".docx":
            content = read_docx(filepath)

        elif extension == ".pdf":
            content = read_pdf(filepath)

        else:
            return {
                "success": False,
                "error": f"Unsupported file type: {extension}"
            }

        return {
            "success": True,
            "filepath": filepath,
            "metadata": get_file_metadata(filepath),
            "content": content
        }

    except Exception as e:

        return {
            "success": False,
            "error": str(e)
        }

if __name__ == "__main__":

    result = read_file("resume/resume1.txt")

    print(result)
