import os
import json
import logging
from typing import List, Dict, Any

logger = logging.getLogger(__name__)

class KnowledgeBase:
    """
    Handles loading, indexing, and retrieving information from the
    AML and Fraud detection knowledge base using basic keyword matching.
    """
    def __init__(self):
        self.documents: List[Dict[str, Any]] = []
        
    def load_json_files(self, directory_path: str):
        """Loads policies, indicators, and regulations from JSON files."""
        self.documents = []
        files_to_load = [
            "aml_policies.json", 
            "fraud_indicators.json", 
            "sanctions_list.json", 
            "regulations.json"
        ]
        
        for filename in files_to_load:
            file_path = os.path.join(directory_path, filename)
            if not os.path.exists(file_path):
                logger.warning(f"File not found: {file_path}. Skipping.")
                continue
                
            try:
                with open(file_path, 'r') as f:
                    data = json.load(f)
                    key = list(data.keys())[0]
                    items = data[key]
                    
                    for item in items:
                        search_text = self._create_search_text(item, filename)
                        self.documents.append({
                            "source_file": filename,
                            "content": item,
                            "search_text": search_text
                        })
                logger.info(f"Loaded {len(items)} items from {filename}")
            except Exception as e:
                logger.error(f"Error loading {filename}: {e}")

    def _create_search_text(self, item: Dict[str, Any], source: str) -> str:
        """Constructs a string for embedding based on item type."""
        if "aml_policies" in source:
            return f"Policy: {item.get('title')}. Content: {item.get('content')}"
        elif "fraud_indicators" in source:
            return f"Indicator: {item.get('name')}. Description: {item.get('description')}"
        return str(item)

    def retrieve_relevant(self, query: str, top_k: int = 5) -> List[Dict[str, Any]]:
        """
        Performs basic keyword-based search to find relevant documents.
        """
        query_terms = query.lower().split()
        scored_results = []
        
        for doc in self.documents:
            text = doc["search_text"].lower()
            score = sum(1 for term in query_terms if term in text)
            if score > 0:
                scored_results.append((score, doc))
        
        # Sort by score descending and return top_k
        scored_results.sort(key=lambda x: x[0], reverse=True)
        return [doc for score, doc in scored_results[:top_k]]