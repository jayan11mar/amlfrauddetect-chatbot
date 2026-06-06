import json
import re
import logging
from typing import Any, Dict, Optional, Type
from pydantic import BaseModel, ValidationError
from response_validator import (
    TransactionAnalysisResponse,
    SARResponse,
    SanctionsScreenResponse,
    GeneralResponse
)

logger = logging.getLogger(__name__)

class ResponseProcessor:
    """Extracts, parses, and validates JSON responses from the LLM."""
    
    MODEL_MAP: Dict[str, Type[BaseModel]] = {
        "transaction_analysis": TransactionAnalysisResponse,
        "sar_generation": SARResponse,
        "sanctions_screening": SanctionsScreenResponse,
        "general": GeneralResponse
    }

    @staticmethod
    def extract_json(text: str) -> str:
        """Extracts JSON content from potentially markdown-wrapped text."""
        # Search for the outermost curly braces to extract the JSON object
        # This is more robust against nested structures and varying markdown formats
        match = re.search(r'(\{.*\})', text, re.DOTALL)
        if match:
            return match.group(1)
        return text

    def validate_response(self, category: str, raw_text: str) -> Optional[BaseModel]:
        """Parses and validates the response based on the category."""
        json_str = self.extract_json(raw_text)
        model_class = self.MODEL_MAP.get(category, GeneralResponse)
        
        try:
            data = json.loads(json_str)
            return model_class.model_validate(data)
        except json.JSONDecodeError as e:
            logger.error(f"JSON Syntax Error in {category}: {e}. Extracted: {json_str[:100]}...")
            return None
        except ValidationError as e:
            logger.error(f"Schema Validation Error in {category}: {e.json()}")
            return None