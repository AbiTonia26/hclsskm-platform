"""ReasoningJournalAgent: captures the rationale, converting tacit to explicit.

For the flexible packaging project this is the agent that holds the reasoning
conventional documentation loses: why off-registration was prioritised, why the
laminate parameters sit where they do, what caused the Week 8 excursion and why
the response worked. Addresses the lowest-rated survey item (reasoning vs
procedure capture).
"""
from hclsskm.base.BaseAgent import BaseAgent

class ReasoningJournalAgent(BaseAgent):
    def __init__(self, model):
        super().__init__(model, "ReasoningJournalAgent", "module")
    def handle(self, item):
        if item["form"] == "Tacit":
            self.log("converts rationale (tacit->explicit)", item["id"])
            return True
        return False
