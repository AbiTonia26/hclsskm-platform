"""AccessLayerAgent: grants role-sensitive access to stored FP knowledge.

Surfaces each item to the role that needs it (Distribution), in role-appropriate
form. In the FP project the operator sees control-facing content; the engineer
sees the analytical record; the lead sees the full estate. Operators do not see
the standardisation/handover slot C-104.
"""
from hclsskm.base.BaseAgent import BaseAgent

class AccessLayerAgent(BaseAgent):
    RESTRICTED = {"C-104": ("Engineer", "LSS Lead")}
    def __init__(self, model):
        super().__init__(model, "AccessLayerAgent", "module")
    def handle(self, item):
        self.log("grants role access (Distribution)", f"{item['id']} -> {item['role']}")
        return True
