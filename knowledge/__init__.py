"""
ChoudouAI Knowledge Base Module

This module provides document-based knowledge management for the customer service agent.
It supports multiple document types and integrates with vector databases for efficient
semantic search and retrieval.

Components:
- config: Configuration management for knowledge base settings
- document_loader: Document loading and processing utilities
- knowledge_base: Main knowledge base implementation with vector storage
"""

from .config import DocumentKnowledgeConfig
from .document_loader import DocumentLoader
from .knowledge_base import DocumentKnowledgeBase

__version__ = "1.0.0"
__author__ = "ChoudouAI"
__email__ = "hello@etugrand.com"

__all__ = [
    "DocumentKnowledgeConfig",
    "DocumentLoader",
    "DocumentKnowledgeBase"
]