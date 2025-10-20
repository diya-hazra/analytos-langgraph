from .agent_base import AgentBase
from typing import Dict, Any

class DataEnrichmentAgent(AgentBase):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        leads = inputs.get("leads", [])
        enriched = []
        for lead in leads:
            enriched.append({**lead, "role": "Head of Sales", "technologies": ["CRM", "AWS"]})
        return {"enriched_leads": enriched}
