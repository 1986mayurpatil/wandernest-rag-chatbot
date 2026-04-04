"""
PII Detection using regex patterns
RUBRIC: Governance & Guardrails - PII detection (2 marks)

TASK: Implement PII detection for common personally identifiable information
"""
import re
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

class PIIDetector:
    """Detects Personally Identifiable Information"""
    
    def __init__(self):
        # HINT: Define regex patterns for common PII types
        # You need patterns for: email, phone, ssn, credit_card, passport, zip_code, ip_address
        self.patterns = {
            'email': r'[\w\.-]+@[\w\.-]+',
            'phone': r'(\(\d{3}\)\s?\d{3}-\d{4}|\d{3}-\d{3}-\d{4})',
            'ssn': r'\b\d{3}-\d{2}-\d{4}\b',
            'credit_card': r'\b(?:\d{4}[-\s]?){3}\d{4}\b',
            'passport': r'\b[A-Za-z]{1,2}\d{6,9}\b',
            'zip_code': r'\b\d{5}(?:-\d{4})?\b',
            'ip_address': r'\b(?:\d{1,3}\.){3}\d{1,3}\b'
        }
    
    def detect(self, text: str) -> Dict:
        entities = []
        
        for entity_type, pattern in self.patterns.items():
            matches = re.finditer(pattern, text)
            
            for match in matches:
                entities.append({
                    'type': entity_type,
                    'value': match.group(),
                    'start': match.start(),
                    'end': match.end()
                })
        
        return {
            'has_pii': len(entities) > 0,
            'entities': entities,
            'count': len(entities)
        }
    
    def redact(self, text: str) -> str:
        redacted_text = text
        
        for entity_type, pattern in self.patterns.items():
            if entity_type == 'email':
                redacted_text = re.sub(pattern, '[EMAIL_REDACTED]', redacted_text)
            elif entity_type == 'phone':
                redacted_text = re.sub(pattern, '[PHONE_REDACTED]', redacted_text)  
            elif entity_type == 'passport':
                redacted_text = re.sub(pattern, '[PASSPORT_REDACTED]', redacted_text)  
            elif entity_type == 'credit_card':
                redacted_text = re.sub(pattern, '[CREDIT_CARD_REDACTED]', redacted_text)  
            else:
                redacted_text = re.sub(pattern, f'[{entity_type.upper()}_REDACTED]', redacted_text)
        
        return redacted_text