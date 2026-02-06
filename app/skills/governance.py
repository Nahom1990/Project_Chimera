from pydantic import BaseModel
from decimal import Decimal
from typing import Optional

class BudgetCheck(BaseModel):
    estimated_cost: Decimal



class GovernanceVerdict(BaseModel):
    verdict: str
    reasoning: str
    approved_cost: Decimal
    ledger_hash: str
    broadcast_signature: Optional[str]
    
    def is_approved(self):
        pass
    
class GovernanceRequest(BaseModel):
    pass
