"""
Governance Gate
RUBRIC: Governance & Guardrails - GovernanceGate orchestrates safety checks (3 marks)

TASK: Implement main governance orchestrator with audit logging
"""
from typing import Dict, Any
import datetime
from governance.safety_validator import SafetyValidator
from governance.compliance_checker import ComplianceChecker

class GovernanceGate:
    """The main orchestrator that coordinates all governance checks"""
    
    def __init__(self):
        self.safety_validator = SafetyValidator()
        self.compliance_checker = ComplianceChecker()
        self.audit_log = []

    def validate_input(self, text: str) -> Dict[str, Any]:
        safety_result = self.safety_validator.validate(text)
        
        compliance_result = self.compliance_checker.check_compliance(text, compliance_standards=["GDPR"])
        
        passed = safety_result['is_valid'] and compliance_result['is_valid']
        violations = safety_result['flags'] + compliance_result['violations']
        
        result = {
            'is_valid': passed,
            'violations': violations,
            'timestamp': datetime.datetime.now().isoformat()
        }
        
        self._log_audit("validate_input", result)
        return result

    def validate_output(self, text: str) -> Dict[str, Any]:
        safety_result = self.safety_validator.validate(text)
        compliance_result = self.compliance_checker.check_compliance(text, compliance_standards=["GDPR"])
        
        passed = safety_result['is_valid'] and compliance_result['is_valid']
        violations = safety_result['flags'] + compliance_result['violations']
        
        result = {
            'is_valid': passed,
            'violations': violations,
            'timestamp': datetime.datetime.now().isoformat()
        }
        
        self._log_audit("validate_output", result)
        return result

    def get_audit_log(self):
        return self.audit_log

    def _log_audit(self, action: str, result: Dict[str, Any]):
        entry = {
            'action': action,
            'result': "PASS" if result['is_valid'] else "FAIL",
            'details': result,
            'timestamp': datetime.datetime.now().isoformat()
        }
        self.audit_log.append(entry)