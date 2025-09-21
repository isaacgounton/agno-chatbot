from pathlib import Path
from typing import List, Dict, Any, Optional
import os
from datetime import datetime

from agno.knowledge.knowledge import Knowledge
from agno.vectordb.pgvector import PgVector
from agno.vectordb.qdrant import Qdrant
from agno.knowledge.embedder.fastembed import FastEmbedEmbedder

from .config import DocumentKnowledgeConfig
from .document_loader import DocumentLoader

class DocumentKnowledgeBase:
    """Document-based knowledge base with vector storage"""

    def __init__(self, config: Optional[DocumentKnowledgeConfig] = None):
        self.config = config or DocumentKnowledgeConfig()
        self.loader = DocumentLoader(self.config)
        self.knowledge = None
        self.vector_db = None
        self.embedder = None

    def initialize(self, use_database: bool = True) -> bool:
        """Initialize the knowledge base"""
        try:
            if use_database:
                # Initialize embedder
                self.embedder = FastEmbedEmbedder()

                # Initialize vector database based on configuration
                if self.config.vector_db_type == "qdrant":
                    qdrant_kwargs = {
                        "collection": self.config.collection_name,
                        "url": self.config.get_qdrant_url(),
                        "embedder": self.embedder,
                    }

                    # Add API key if provided
                    if self.config.qdrant_api_key:
                        qdrant_kwargs["api_key"] = self.config.qdrant_api_key

                    self.vector_db = Qdrant(**qdrant_kwargs)
                    print("✅ Knowledge base initialized with Qdrant vector database")
                else:
                    # Fallback to PostgreSQL
                    self.vector_db = PgVector(
                        table_name=self.config.collection_name,
                        db_url=self.config.get_db_url(),
                        embedder=self.embedder,
                    )
                    print("✅ Knowledge base initialized with PostgreSQL vector database")

                # Initialize knowledge base with vector database
                self.knowledge = Knowledge(vector_db=self.vector_db)
            else:
                # Initialize knowledge base without vector database (in-memory)
                self.knowledge = Knowledge()
                print("✅ Knowledge base initialized (in-memory mode)")

            return True

        except Exception as e:
            print(f"❌ Failed to initialize knowledge base: {e}")
            return False

    def load_documents(self) -> bool:
        """Load and add documents to knowledge base"""
        if not self.knowledge:
            print("❌ Knowledge base not initialized")
            return False

        try:
            # Get document information
            doc_info = self.loader.get_document_info()
            print(f"📚 Found {doc_info['total_documents']} documents")

            if doc_info['total_documents'] == 0:
                print("⚠️ No documents found in knowledge/documents directory")
                return False

            # Load all documents
            documents = self.loader.load_documents()

            if not documents:
                print("⚠️ No documents could be loaded")
                return False

            # Add documents to knowledge base
            for doc in documents:
                try:
                    self.knowledge.add_content(
                        content=doc['content'],
                        source=doc['source'],
                        document_name=doc['filename'],
                        content_type=doc['file_type']
                    )
                    print(f"✅ Added to knowledge base: {doc['filename']}")
                except Exception as e:
                    print(f"❌ Failed to add {doc['filename']} to knowledge base: {e}")

            print(f"✅ Successfully loaded {len(documents)} documents into knowledge base")
            return True

        except Exception as e:
            print(f"❌ Error loading documents: {e}")
            return False

    def add_single_document(self, doc_path: Path) -> bool:
        """Add a single document to the knowledge base"""
        if not self.knowledge:
            print("❌ Knowledge base not initialized")
            return False

        try:
            doc_data = self.loader.load_single_document(doc_path)
            if not doc_data:
                print(f"❌ Failed to load document: {doc_path}")
                return False

            self.knowledge.add_content(
                content=doc_data['content'],
                source=doc_data['source'],
                document_name=doc_data['filename'],
                content_type=doc_data['file_type']
            )

            print(f"✅ Added document: {doc_data['filename']}")
            return True

        except Exception as e:
            print(f"❌ Error adding document: {e}")
            return False

    def search_knowledge(self, query: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Search the knowledge base"""
        if not self.knowledge:
            return []

        try:
            # Use Agno's built-in search functionality
            results = []

            # For now, we'll rely on the agent's built-in knowledge search
            # This will be enhanced based on the Agno framework's capabilities
            return results

        except Exception as e:
            print(f"❌ Error searching knowledge base: {e}")
            return []

    def get_knowledge_info(self) -> Dict[str, Any]:
        """Get information about the knowledge base"""
        doc_info = self.loader.get_document_info()

        return {
            "initialized": self.knowledge is not None,
            "vector_db_enabled": self.vector_db is not None,
            "documents": doc_info,
            "config": {
                "embedding_model": self.config.embedding_model,
                "chunk_size": self.config.chunk_size,
                "chunk_overlap": self.config.chunk_overlap,
                "supported_extensions": list(self.config.supported_extensions)
            },
            "updated_at": datetime.now().isoformat()
        }

    def update_knowledge(self) -> bool:
        """Update knowledge base with new documents"""
        try:
            # Load configuration
            self.config.load_config()

            # Reload documents
            return self.load_documents()

        except Exception as e:
            print(f"❌ Error updating knowledge base: {e}")
            return False

    def clear_knowledge(self) -> bool:
        """Clear all documents from knowledge base"""
        try:
            if self.knowledge:
                # This would need to be implemented based on Agno's API
                print("⚠️ Knowledge base clearing not fully implemented")
                return True
            return False
        except Exception as e:
            print(f"❌ Error clearing knowledge base: {e}")
            return False