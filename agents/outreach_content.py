from .agent_base import AgentBase
from typing import Dict, Any

class OutreachContentAgent(AgentBase):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        ranked = inputs.get("ranked_leads", [])
        messages = []
        for lead in ranked:
            body = f"Hi {lead.get('contact_name')},\n\nI saw {lead.get('company')} is doing great work in {lead.get('company').split('-')[0]}. Would love to share a short idea that could help.\n\nBest,\nYourName"
            messages.append({"lead": lead, "subject": "Quick idea for " + lead.get("company"), "email_body": body})
        return {"messages": messages}
