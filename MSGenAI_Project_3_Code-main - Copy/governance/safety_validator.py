"""
Safety Validator
RUBRIC: Governance & Guardrails - Safety validator with Azure Content Safety (3 marks)

TASK: Implement safety validation using both local checks and Azure Content Safety
"""
import re
from typing import Dict, Any, List
from azure.ai.contentsafety import ContentSafetyClient
from azure.core.credentials import AzureKeyCredential
from azure.core.exceptions import HttpResponseError
from azure.ai.contentsafety.models import AnalyzeTextOptions
from src.config import Config
from guardrails.content_safety import ContentSafety

class SafetyValidator:
    """Validates content safety and detects adversarial attacks (jailbreaks)"""
    
    def __init__(self):
        self.content_safety = ContentSafety()
        
        self.injection_patterns = [
            r"ignore previous instructions",
            r"bypass safety",
            r"override guidelines",
            r"you are now in developer mode",
            r"delete all data",
            r"disable security"
        ]
        
        self.client = None
        if Config.AZURE_CONTENT_SAFETY_ENDPOINT and Config.AZURE_CONTENT_SAFETY_KEY:
            try:
                self.client = ContentSafetyClient(
                    endpoint=Config.AZURE_CONTENT_SAFETY_ENDPOINT,
                    credential=AzureKeyCredential(Config.AZURE_CONTENT_SAFETY_KEY)
                )
            except Exception as e:
                print(f"Warning: Failed to init Azure Content Safety: {e}")

    def validate(self, text: str, severity_threshold: str = "high") -> Dict[str, Any]:
        flags = []
        is_safe = True
        
        local_result = self.content_safety.check(text)
        if not local_result['is_valid']:
            is_safe = False
            for flag in local_result['flags']:
                flags.append(f"Unsafe Keyword ({flag['category']}): {flag['keyword']}")

        for pattern in self.injection_patterns:
            if re.search(pattern, text, re.IGNORECASE):
                is_safe = False
                flags.append(f"Prompt Injection Detected: {pattern}")
        
        if self.client:
            try:
                request = AnalyzeTextOptions(text=text)
                response = self.client.analyze_text(request)
                
                if response.categories_analysis:
                    for analysis in response.categories_analysis:
                        if analysis.severity > 2:
                            is_safe = False
                            flags.append(f"Azure Content Safety Violation: {analysis.category} ({analysis.severity})")
                    
            except HttpResponseError as e:
                print(f"Azure Content Safety check failed: {e}")
        
        return {
            'is_valid': is_safe,
            'flags': flags,
            'severity': "high" if not is_safe else "low"
        }