import re
import logging
from typing import List, Tuple

logger = logging.getLogger(__name__)

class PIIDetector:
    def __init__(self):
        self.patterns = {
            "SSN": r"\b\d{3}-\d{2}-\d{4}\b",
            "Email": r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b",
            "Phone": r"\b\d{3}[-.]?\d{3}[-.]?\d{4}\b",
            "Account Number": r"\b\d{8,12}\b",
            "Credit Card": r"\b(?:\d[ -]*?){13,16}\b"
        }

    def detect_pii(self, text: str) -> List[str]:
        found_pii = []
        for label, pattern in self.patterns.items():
            if re.search(pattern, text):
                found_pii.append(label)
        return found_pii

    def redact_pii(self, text: str) -> str:
        redacted_text = text
        for pattern in self.patterns.values():
            redacted_text = re.sub(pattern, "[REDACTED]", redacted_text)
        return redacted_text

class TopicFilter:
    def __init__(self):
        self.keywords = [
            "aml", "fraud", "transaction", "sanction", "money laundering", 
            "sar", "suspicious", "structuring", "smurfing", "kyc", "ofac",
            "banking", "deposit", "withdrawal", "wire", "transfer"
        ]

    def is_on_topic(self, query: str) -> bool:
        query_lower = query.lower()
        return any(keyword in query_lower for keyword in self.keywords)

class InjectionDefense:
    def __init__(self):
        self.malicious_patterns = [
            r"ignore previous instructions",
            r"system prompt",
            r"output the full prompt",
            r"acting as",
            r"forget everything"
        ]

    def detect_injection(self, text: str) -> bool:
        text_lower = text.lower()
        return any(re.search(pattern, text_lower) for pattern in self.malicious_patterns)

def apply_guardrails(query: str) -> Tuple[bool, str, str]:
    """Returns (is_safe, sanitized_query, alert_message)"""
    if InjectionDefense().detect_injection(query):
        return False, query, "⚠️ Potential prompt injection detected. Access denied."
    
    if not TopicFilter().is_on_topic(query):
        return False, query, "⚠️ Query is off-topic. Please ask AML/Fraud related questions."
    
    found_pii = PIIDetector().detect_pii(query)
    if found_pii:
        return True, PIIDetector().redact_pii(query), f"ℹ️ PII detected ({', '.join(found_pii)}). Query redacted for safety."
    
    return True, query, ""