from .agent_base import AgentBase
from typing import Dict, Any
import random

class ResponseTrackerAgent(AgentBase):
    def run(self, inputs: Dict[str, Any]) -> Dict[str, Any]:
        # fake: randomly mark some replies
        campaign_id = inputs.get("campaign_id")
        responses = []
        for i in range(3):
            if random.random() < 0.3:
                responses.append({"lead_index": i, "response": "interested"})
        return {"responses": responses}
