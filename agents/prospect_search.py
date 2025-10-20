from .agent_base import AgentBase
from typing import Dict, Any
import random

class ProspectSearchAgent(AgentBase):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        # A mock: produce 3 fake leads based on ICP
        icp = inputs.get("icp", {})
        leads = []
        for i in range(3):
            leads.append({
                "company": f"{icp.get('industry','Company')}-Co-{i+1}",
                "contact_name": f"Contact {i+1}",
                "email": f"contact{i+1}@{icp.get('industry','example').lower()}.com",
                "linkedin": f"https://linkedin.com/in/contact{i+1}",
                "signal": random.choice(inputs.get("signals", ["none"]))
            })
        return {"leads": leads}
