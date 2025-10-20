from .agent_base import AgentBase
from typing import Dict, Any
import uuid

class OutreachExecutorAgent(AgentBase):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        messages = inputs.get("messages", [])
        sent = []
        campaign_id = str(uuid.uuid4())
        for m in messages:
            # dry-run: create fake sent status
            sent.append({"lead_email": m["lead"].get("email"), "status": "dry_run_sent"})
        return {"campaign_id": campaign_id, "sent_status": sent}
