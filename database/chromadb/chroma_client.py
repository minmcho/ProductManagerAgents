import chromadb
from chromadb.config import Settings
from typing import List, Dict, Any
import json
from datetime import datetime

class ChromaDBClient:
    """
    ChromaDB client for handling vector storage and retrieval
    for biomedical, genomic, and clinical data
    """
    
    def __init__(self, persist_directory: str = "./chroma_data"):
        """
        Initialize ChromaDB client
        
        Args:
            persist_directory: Directory to store persistent data
        """
        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collections = {}
        
    def create_collection(self, collection_name: str, metadata: Dict[str, Any] = None):
        """
        Create a new collection in ChromaDB
        
        Args:
            collection_name: Name of the collection
            metadata: Additional metadata for the collection
        """
        try:
            collection = self.client.create_collection(
                name=collection_name,
                metadata=metadata
            )
            self.collections[collection_name] = collection
            return collection
        except Exception as e:
            print(f"Error creating collection {collection_name}: {e}")
            return None
    
    def get_collection(self, collection_name: str):
        """
        Get an existing collection
        
        Args:
            collection_name: Name of the collection to retrieve
        """
        if collection_name in self.collections:
            return self.collections[collection_name]
        
        try:
            collection = self.client.get_collection(name=collection_name)
            self.collections[collection_name] = collection
            return collection
        except Exception as e:
            print(f"Collection {collection_name} does not exist: {e}")
            return None
    
    def add_embeddings(self, collection_name: str, documents: List[str], 
                      embeddings: List[List[float]], metadatas: List[Dict[str, Any]] = None, 
                      ids: List[str] = None):
        """
        Add embeddings to a collection
        
        Args:
            collection_name: Name of the collection
            documents: List of documents to embed
            embeddings: List of embedding vectors
            metadatas: List of metadata dictionaries
            ids: List of IDs for the embeddings
        """
        collection = self.get_collection(collection_name)
        if not collection:
            collection = self.create_collection(collection_name)
        
        if not ids:
            # Generate IDs if not provided
            ids = [f"doc_{i}" for i in range(len(documents))]
        
        try:
            collection.add(
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas,
                ids=ids
            )
            return True
        except Exception as e:
            print(f"Error adding embeddings to {collection_name}: {e}")
            return False
    
    def query_embeddings(self, collection_name: str, query_embeddings: List[List[float]], 
                        n_results: int = 10, where: Dict[str, Any] = None):
        """
        Query embeddings in a collection
        
        Args:
            collection_name: Name of the collection
            query_embeddings: List of query embedding vectors
            n_results: Number of results to return
            where: Filter conditions
        """
        collection = self.get_collection(collection_name)
        if not collection:
            return None
        
        try:
            results = collection.query(
                query_embeddings=query_embeddings,
                n_results=n_results,
                where=where
            )
            return results
        except Exception as e:
            print(f"Error querying {collection_name}: {e}")
            return None
    
    def delete_collection(self, collection_name: str):
        """
        Delete a collection
        
        Args:
            collection_name: Name of the collection to delete
        """
        try:
            self.client.delete_collection(name=collection_name)
            if collection_name in self.collections:
                del self.collections[collection_name]
            return True
        except Exception as e:
            print(f"Error deleting collection {collection_name}: {e}")
            return False
    
    def list_collections(self):
        """List all collections"""
        return self.client.list_collections()


# Example usage
if __name__ == "__main__":
    # Initialize the client
    chroma_client = ChromaDBClient()
    
    # Create a collection for genomic data
    genomic_collection = chroma_client.create_collection(
        "genomic_data", 
        metadata={"description": "Genomic sequences and annotations"}
    )
    
    # Sample genomic data
    documents = [
        "ATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCGATCG",
        "GGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCCGGCC",
        "TAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCTAGCT"
    ]
    
    # Mock embeddings (in real scenario, these would be generated from the documents)
    embeddings = [
        [0.1, 0.2, 0.3, 0.4],
        [0.5, 0.6, 0.7, 0.8],
        [0.9, 0.1, 0.2, 0.3]
    ]
    
    # Metadata for each document
    metadatas = [
        {"sequence_type": "DNA", "organism": "human", "created_at": datetime.now().isoformat()},
        {"sequence_type": "DNA", "organism": "bacteria", "created_at": datetime.now().isoformat()},
        {"sequence_type": "RNA", "organism": "virus", "created_at": datetime.now().isoformat()}
    ]
    
    # Add embeddings to the collection
    chroma_client.add_embeddings(
        collection_name="genomic_data",
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )
    
    # Query the collection
    query_result = chroma_client.query_embeddings(
        collection_name="genomic_data",
        query_embeddings=[[0.1, 0.2, 0.3, 0.4]],
        n_results=2
    )
    
    print("Query Results:", query_result)