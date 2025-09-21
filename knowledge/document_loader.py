from pathlib import Path
from typing import List, Dict, Any, Optional
import os
import json
from datetime import datetime

class DocumentLoader:
    """Load and process various document types"""

    def __init__(self, config):
        self.config = config

    def load_documents(self) -> List[Dict[str, Any]]:
        """Load all documents from the documents directory"""
        documents = []
        document_paths = self.config.get_document_paths()

        for doc_path in document_paths:
            try:
                doc_data = self.load_single_document(doc_path)
                if doc_data:
                    documents.append(doc_data)
                    print(f"✅ Loaded: {doc_path.name}")
                else:
                    print(f"⚠️ Failed to load: {doc_path.name}")
            except Exception as e:
                print(f"❌ Error loading {doc_path.name}: {e}")

        return documents

    def load_single_document(self, doc_path: Path) -> Optional[Dict[str, Any]]:
        """Load a single document"""
        if not doc_path.exists():
            return None

        file_extension = doc_path.suffix.lower()
        content = ""

        try:
            if file_extension == '.txt':
                content = self._load_text_file(doc_path)
            elif file_extension == '.md':
                content = self._load_markdown_file(doc_path)
            elif file_extension == '.pdf':
                content = self._load_pdf_file(doc_path)
            elif file_extension == '.docx':
                content = self._load_docx_file(doc_path)
            elif file_extension in ['.html', '.htm']:
                content = self._load_html_file(doc_path)
            else:
                print(f"Unsupported file type: {file_extension}")
                return None

            if content:
                return {
                    "source": str(doc_path),
                    "filename": doc_path.name,
                    "content": content,
                    "file_type": file_extension,
                    "size": doc_path.stat().st_size,
                    "modified": datetime.fromtimestamp(doc_path.stat().st_mtime).isoformat(),
                    "loaded_at": datetime.now().isoformat()
                }

        except Exception as e:
            print(f"Error loading {doc_path.name}: {e}")
            return None

    def _load_text_file(self, doc_path: Path) -> str:
        """Load text file"""
        try:
            with open(doc_path, 'r', encoding='utf-8') as f:
                return f.read()
        except UnicodeDecodeError:
            try:
                with open(doc_path, 'r', encoding='latin-1') as f:
                    return f.read()
            except Exception as e:
                print(f"Failed to decode {doc_path.name}: {e}")
                return ""

    def _load_markdown_file(self, doc_path: Path) -> str:
        """Load markdown file"""
        return self._load_text_file(doc_path)

    def _load_pdf_file(self, doc_path: Path) -> str:
        """Load PDF file"""
        try:
            import fitz  # PyMuPDF
            content = ""
            with fitz.open(doc_path) as doc:
                for page_num in range(len(doc)):
                    page = doc[page_num]
                    content += page.get_text() + "\n"
            return content
        except ImportError:
            try:
                # Fallback to pypdf
                import pypdf
                content = ""
                with open(doc_path, 'rb') as f:
                    pdf_reader = pypdf.PdfReader(f)
                    for page_num in range(len(pdf_reader.pages)):
                        page = pdf_reader.pages[page_num]
                        content += page.extract_text() + "\n"
                return content
            except ImportError:
                print("Neither PyMuPDF nor pypdf installed. Install with: pip install pypdf")
                return ""
        except Exception as e:
            print(f"Error reading PDF {doc_path.name}: {e}")
            return ""

    def _load_docx_file(self, doc_path: Path) -> str:
        """Load Word document"""
        try:
            from docx import Document
            doc = Document(doc_path)
            content = ""
            for paragraph in doc.paragraphs:
                content += paragraph.text + "\n"
            return content
        except ImportError:
            print("python-docx not installed. Install with: pip install python-docx")
            return ""
        except Exception as e:
            print(f"Error reading DOCX {doc_path.name}: {e}")
            return ""

    def _load_html_file(self, doc_path: Path) -> str:
        """Load HTML file"""
        try:
            from bs4 import BeautifulSoup
            with open(doc_path, 'r', encoding='utf-8') as f:
                soup = BeautifulSoup(f.read(), 'html.parser')
                # Remove script and style elements
                for script in soup(["script", "style"]):
                    script.decompose()
                return soup.get_text(separator='\n', strip=True)
        except ImportError:
            print("beautifulsoup4 not installed. Install with: pip install beautifulsoup4")
            return ""
        except Exception as e:
            print(f"Error reading HTML {doc_path.name}: {e}")
            return ""

    def get_document_info(self) -> Dict[str, Any]:
        """Get information about loaded documents"""
        document_paths = self.config.get_document_paths()

        info = {
            "total_documents": len(document_paths),
            "document_types": {},
            "total_size": 0,
            "documents": []
        }

        for doc_path in document_paths:
            ext = doc_path.suffix.lower()
            info["document_types"][ext] = info["document_types"].get(ext, 0) + 1
            info["total_size"] += doc_path.stat().st_size
            info["documents"].append({
                "filename": doc_path.name,
                "size": doc_path.stat().st_size,
                "modified": datetime.fromtimestamp(doc_path.stat().st_mtime).isoformat(),
                "type": ext
            })

        return info