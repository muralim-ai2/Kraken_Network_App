from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List, Union
import logging

logger = logging.getLogger(__name__)

class EmbeddingService:
    _instance = None
    _model = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(EmbeddingService, cls).__new__(cls)
            # Initialize model (singleton)
            # In production, this might be loaded from a specific path or service
            logger.info("Loading SentenceTransformer model...")
            cls._model = SentenceTransformer('all-MiniLM-L6-v2')
            logger.info("Model loaded successfully.")
        return cls._instance

    def encode(self, text: Union[str, List[str]]) -> np.ndarray:
        """
        Generates embeddings for a single string or a list of strings.
        Returns a numpy array.
        """
        if not self._model:
             self._model = SentenceTransformer('all-MiniLM-L6-v2')
             
        embeddings = self._model.encode(text, convert_to_numpy=True, show_progress_bar=False)
        
        # Ensure float32 for consistency
        if isinstance(embeddings, np.ndarray):
            return embeddings.astype(np.float32)
        return np.array(embeddings).astype(np.float32)

    def calculate_similarity(self, embedding1: np.ndarray, embedding2: np.ndarray) -> float:
        """
        Calculates cosine similarity between two embeddings.
        """
        from sklearn.metrics.pairwise import cosine_similarity
        
        # Reshape if 1D arrays
        if len(embedding1.shape) == 1:
            embedding1 = embedding1.reshape(1, -1)
        if len(embedding2.shape) == 1:
            embedding2 = embedding2.reshape(1, -1)
            
        return float(cosine_similarity(embedding1, embedding2)[0][0])

# Global instance
embedding_service = EmbeddingService()
