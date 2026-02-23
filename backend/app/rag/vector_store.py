"""
Vector store using FAISS
"""
from typing import List, Optional
from pathlib import Path
from langchain_community.vectorstores import FAISS
from langchain_core.documents import Document
from app.rag.embeddings import get_embeddings
from app.core.config import settings
from app.utils.logger import logger

class VectorStore:
    """FAISS vector store for document retrieval"""
    
    def __init__(self, store_path: str = None):
        """
        Initialize vector store
        
        Args:
            store_path: Path to save/load vector store (default: from settings)
        """
        self.store_path = store_path or settings.VECTOR_STORE_PATH
        self.embeddings = get_embeddings()
        self.vectorstore: Optional[FAISS] = None
        
        # Create directory if not exists
        Path(self.store_path).mkdir(parents=True, exist_ok=True)
    
    def create_from_documents(self, documents: List[Document]) -> FAISS:
        """
        Create vector store from documents
        
        Args:
            documents: List of Document objects
        
        Returns:
            FAISS vectorstore
        """
        try:
            self.vectorstore = FAISS.from_documents(
                documents=documents,
                embedding=self.embeddings
            )
            logger.info(f"Created vector store with {len(documents)} documents")
            return self.vectorstore
        
        except Exception as e:
            logger.error(f"Error creating vector store: {str(e)}")
            raise
    
    def add_documents(self, documents: List[Document]) -> None:
        """
        Add documents to existing vector store
        
        Args:
            documents: List of Document objects
        """
        try:
            if self.vectorstore is None:
                self.create_from_documents(documents)
            else:
                self.vectorstore.add_documents(documents)
            
            logger.info(f"Added {len(documents)} documents to vector store")
        
        except Exception as e:
            logger.error(f"Error adding documents: {str(e)}")
            raise
    
    def similarity_search(
        self,
        query: str,
        k: int = 4,
        score_threshold: float = 0.5
    ) -> List[Document]:
        """
        Search for similar documents
        
        Args:
            query: Search query
            k: Number of results to return
            score_threshold: Minimum similarity score
        
        Returns:
            List of relevant Document objects
        """
        try:
            if self.vectorstore is None:
                logger.warning("Vector store is empty")
                return []
            
            results = self.vectorstore.similarity_search_with_score(query, k=k)
            
            # Filter by score threshold
            filtered_results = [
                doc for doc, score in results 
                if score >= score_threshold
            ]
            
            logger.info(f"Found {len(filtered_results)} relevant documents for query")
            return filtered_results
        
        except Exception as e:
            logger.error(f"Error searching vector store: {str(e)}")
            raise
    
    def save(self, path: str = None) -> None:
        """
        Save vector store to disk
        
        Args:
            path: Path to save (default: self.store_path)
        """
        try:
            if self.vectorstore is None:
                logger.warning("No vector store to save")
                return
            
            save_path = path or self.store_path
            self.vectorstore.save_local(save_path)
            logger.info(f"Saved vector store to {save_path}")
        
        except Exception as e:
            logger.error(f"Error saving vector store: {str(e)}")
            raise
    
    def load(self, path: str = None) -> FAISS:
        """
        Load vector store from disk
        
        Args:
            path: Path to load from (default: self.store_path)
        
        Returns:
            FAISS vectorstore
        """
        try:
            load_path = path or self.store_path
            index_file = Path(load_path) / "index.faiss"
            
            if not index_file.exists():
                logger.warning(f"Vector store index not found at {index_file}, creating empty store")
                self.vectorstore = None
                return None
            
            self.vectorstore = FAISS.load_local(
                load_path,
                embeddings=self.embeddings,
                allow_dangerous_deserialization=True
            )
            
            logger.info(f"Loaded vector store from {load_path}")
            return self.vectorstore
        
        except Exception as e:
            logger.error(f"Error loading vector store: {str(e)}")
            raise
