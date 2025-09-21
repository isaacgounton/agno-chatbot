from pathlib import Path
from typing import List, Optional
import json
import os
from datetime import datetime

class DocumentKnowledgeConfig:
    """Configuration for document knowledge base"""

    def __init__(self):
        # Vector database configuration
        self.vector_db_type = os.getenv("VECTOR_DB_TYPE", "qdrant")  # "qdrant" or "pgvector"
        self.qdrant_url = os.getenv("QDRANT_URL", "")
        self.qdrant_api_key = os.getenv("QDRANT_API_KEY", "")
        self.qdrant_host = os.getenv("QDRANT_HOST", "localhost")
        self.qdrant_port = os.getenv("QDRANT_PORT", "6333")

        # PostgreSQL configuration (fallback)
        self.db_host = os.getenv("DB_HOST", "localhost")
        self.db_port = os.getenv("DB_PORT", "5432")
        self.db_name = os.getenv("DB_NAME", "knowledge_base")
        self.db_user = os.getenv("DB_USER", "postgres")
        self.db_password = os.getenv("DB_PASSWORD", "password")

        # Knowledge base configuration
        self.knowledge_dir = Path("knowledge")
        self.documents_dir = self.knowledge_dir / "documents"
        self.data_dir = self.knowledge_dir / "data"
        self.config_dir = self.knowledge_dir / "config"

        # Vector database configuration
        self.collection_name = "document_embeddings"
        self.embedding_model = "all-MiniLM-L6-v2"
        self.chunk_size = 1000
        self.chunk_overlap = 200

        # Supported file types
        self.supported_extensions = {
            '.txt', '.md', '.pdf', '.docx', '.html', '.htm'
        }

        # Create directories if they don't exist
        self.documents_dir.mkdir(parents=True, exist_ok=True)
        self.data_dir.mkdir(parents=True, exist_ok=True)
        self.config_dir.mkdir(parents=True, exist_ok=True)

    def get_db_url(self) -> str:
        """Get PostgreSQL database URL (fallback)"""
        return f"postgresql+psycopg://{self.db_user}:{self.db_password}@{self.db_host}:{self.db_port}/{self.db_name}"

    def get_qdrant_url(self) -> str:
        """Get Qdrant URL"""
        if self.qdrant_url:
            return self.qdrant_url
        return f"http://{self.qdrant_host}:{self.qdrant_port}"

    def save_config(self):
        """Save configuration to file"""
        config_data = {
            "database": {
                "host": self.db_host,
                "port": self.db_port,
                "name": self.db_name,
                "user": self.db_user
            },
            "knowledge_base": {
                "vector_db_type": self.vector_db_type,
                "embedding_model": self.embedding_model,
                "chunk_size": self.chunk_size,
                "chunk_overlap": self.chunk_overlap,
                "supported_extensions": list(self.supported_extensions),
                "qdrant_config": {
                    "host": self.qdrant_host,
                    "port": self.qdrant_port,
                    "collection_name": self.collection_name
                }
            },
            "updated_at": datetime.now().isoformat()
        }

        config_file = self.config_dir / "knowledge_config.json"
        with open(config_file, 'w') as f:
            json.dump(config_data, f, indent=2)

    def load_config(self):
        """Load configuration from file"""
        config_file = self.config_dir / "knowledge_config.json"
        if config_file.exists():
            with open(config_file, 'r') as f:
                config_data = json.load(f)

            # Update configuration
            if "database" in config_data:
                db_config = config_data["database"]
                self.db_host = db_config.get("host", self.db_host)
                self.db_port = db_config.get("port", self.db_port)
                self.db_name = db_config.get("name", self.db_name)
                self.db_user = db_config.get("user", self.db_user)

            if "knowledge_base" in config_data:
                kb_config = config_data["knowledge_base"]
                self.embedding_model = kb_config.get("embedding_model", self.embedding_model)
                self.chunk_size = kb_config.get("chunk_size", self.chunk_size)
                self.chunk_overlap = kb_config.get("chunk_overlap", self.chunk_overlap)

                extensions = kb_config.get("supported_extensions", [])
                if extensions:
                    self.supported_extensions = set(extensions)

    def get_document_paths(self) -> List[Path]:
        """Get all document paths in the documents directory"""
        document_paths = []

        for ext in self.supported_extensions:
            document_paths.extend(self.documents_dir.glob(f"*{ext}"))
            document_paths.extend(self.documents_dir.glob(f"*{ext.upper()}"))

        return sorted(document_paths)

    def is_supported_file(self, file_path: Path) -> bool:
        """Check if file is supported"""
        return file_path.suffix.lower() in self.supported_extensions