from .agent_base import AgentBase
from typing import Dict, Any

class ScoringAgent(AgentBase):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        leads = inputs.get("enriched_leads") or inputs.get("leads") or []
        # scoring_criteria is a dict with weights
        criteria = inputs.get("scoring_criteria") or {"revenue_weight":0.4,"employee_weight":0.3,"signal_weight":0.3}
        # We'll do a very simple fake score: length of company name * weight sum
        ranked = []
        for lead in leads:
            score = len(lead.get("company","")) * (criteria.get("revenue_weight",0.4)+criteria.get("employee_weight",0.3))
            ranked.append({**lead, "score": score})
        ranked.sort(key=lambda x: x["score"], reverse=True)
        return {"ranked_leads": ranked}
