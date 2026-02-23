"""
Document loader for RAG - PDF, DOCX, TXT, CSV
"""
from pathlib import Path
from typing import List
from langchain_community.document_loaders import (
    PyPDFLoader,
    Docx2txtLoader,
    TextLoader,
    CSVLoader
)
from langchain_core.documents import Document
from app.utils.logger import logger

class DocumentLoader:
    """Load documents for RAG training"""
    
    SUPPORTED_EXTENSIONS = {
        '.pdf': PyPDFLoader,
        '.docx': Docx2txtLoader,
        '.txt': TextLoader,
        '.csv': CSVLoader
    }
    
    @staticmethod
    def load_document(file_path: str) -> List[Document]:
        """
        Load a single document
        
        Args:
            file_path: Path to the document
        
        Returns:
            List of Document objects
        """
        try:
            path = Path(file_path)
            extension = path.suffix.lower()
            
            if extension not in DocumentLoader.SUPPORTED_EXTENSIONS:
                raise ValueError(f"Unsupported file type: {extension}")
            
            loader_class = DocumentLoader.SUPPORTED_EXTENSIONS[extension]
            loader = loader_class(file_path)
            documents = loader.load()
            
            logger.info(f"Loaded {len(documents)} documents from {file_path}")
            return documents
        
        except Exception as e:
            logger.error(f"Error loading document {file_path}: {str(e)}")
            raise
    
    @staticmethod
    def load_directory(directory: str, extensions: List[str] = None) -> List[Document]:
        """
        Load all documents from a directory
        
        Args:
            directory: Path to directory
            extensions: List of extensions to load (default: all supported)
        
        Returns:
            List of all Document objects
        """
        try:
            if extensions is None:
                extensions = list(DocumentLoader.SUPPORTED_EXTENSIONS.keys())
            
            all_documents = []
            dir_path = Path(directory)
            
            for ext in extensions:
                for file_path in dir_path.glob(f"**/*{ext}"):
                    documents = DocumentLoader.load_document(str(file_path))
                    all_documents.extend(documents)
            
            logger.info(f"Loaded {len(all_documents)} documents from {directory}")
            return all_documents
        
        except Exception as e:
            logger.error(f"Error loading directory {directory}: {str(e)}")
            raise
