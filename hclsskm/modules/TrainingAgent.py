"""TrainingAgent: hosts the blended LSS-KM curriculum for the FP project."""
from hclsskm.base.BaseAgent import BaseAgent

class TrainingAgent(BaseAgent):
    def __init__(self, model):
        super().__init__(model, "TrainingAgent", "module")
    def handle(self, item):
        self.log("hosts training content", item["slot"]); return True
