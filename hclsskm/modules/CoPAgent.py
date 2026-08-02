"""CoPAgent: hosts the cross-shift communities-of-practice forums.

The flexible packaging line runs three shifts, seven days; the CoP forums carry
knowledge across shift boundaries that would otherwise stay with one crew.
"""
from hclsskm.base.BaseAgent import BaseAgent

class CoPAgent(BaseAgent):
    def __init__(self, model):
        super().__init__(model, "CoPAgent", "module")
    def handle(self, item):
        self.log("hosts cross-shift exchange", item["id"]); return True
