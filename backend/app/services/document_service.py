"""
Document service - Handle file upload and processing
"""
from pathlib import Path
from typing import List
from fastapi import UploadFile
from app.rag.loader import DocumentLoader
from app.rag.splitter import TextSplitter
from app.rag.vector_store import VectorStore
from app.core.config import settings
from app.utils.logger import logger

class DocumentService:
    """Service for document upload and processing"""
    
    def __init__(self):
        self.upload_dir = Path(settings.UPLOAD_DIR)
        self.upload_dir.mkdir(parents=True, exist_ok=True)
        
        self.text_splitter = TextSplitter()
        self.vector_store = VectorStore()
        
        # Load existing vector store if available
        self.vector_store.load()
    
    async def upload_and_process(
        self,
        file: UploadFile,
        user_id: int
    ) -> dict:
        """
        Upload file and process for RAG
        
        Args:
            file: Uploaded file
            user_id: User ID
        
        Returns:
            Processing result
        """
        try:
            # Save file
            file_path = self.upload_dir / f"{user_id}_{file.filename}"
            
            with open(file_path, "wb") as f:
                content = await file.read()
                f.write(content)
            
            logger.info(f"Saved file: {file_path}")
            
            # Load and process document
            documents = DocumentLoader.load_document(str(file_path))
            
            # Split into chunks
            chunks = self.text_splitter.split_documents(documents)
            
            # Add metadata
            for chunk in chunks:
                chunk.metadata["user_id"] = user_id
                chunk.metadata["filename"] = file.filename
                chunk.metadata["source"] = str(file_path)
            
            # Add to vector store
            self.vector_store.add_documents(chunks)
            
            # Save vector store to disk (persist)
            self.vector_store.save()
            
            logger.info(f"Processed {len(chunks)} chunks from {file.filename}")
            
            return {
                "status": "success",
                "filename": file.filename,
                "chunks_created": len(chunks),
                "message": "File uploaded and processed successfully. Data persisted to disk."
            }
        
        except Exception as e:
            logger.error(f"Error processing file: {str(e)}")
            raise
    
    def search_documents(self, query: str, k: int = 5) -> List[dict]:
        """
        Search documents by query
        
        Args:
            query: Search query
            k: Number of results
        
        Returns:
            List of relevant documents with metadata
        """
        try:
            results = self.vector_store.similarity_search(query, k=k)
            
            return [
                {
                    "content": doc.page_content,
                    "metadata": doc.metadata
                }
                for doc in results
            ]
        
        except Exception as e:
            logger.error(f"Error searching documents: {str(e)}")
            raise
    
    def get_context_for_query(self, query: str, max_tokens: int = 3000) -> str:
        """
        Get relevant context for a query (for RAG)
        
        Args:
            query: User query
            max_tokens: Maximum context length
        
        Returns:
            Concatenated context string
        """
        try:
            results = self.search_documents(query, k=5)
            
            context_parts = []
            total_length = 0
            
            for doc in results:
                content = doc["content"]
                if total_length + len(content) <= max_tokens:
                    context_parts.append(content)
                    total_length += len(content)
                else:
                    break
            
            context = "\n\n".join(context_parts)
            logger.info(f"Retrieved {len(context_parts)} documents as context")
            
            return context
        
        except Exception as e:
            logger.error(f"Error getting context: {str(e)}")
            return ""

# Singleton instance
document_service = DocumentService()
