"""RepositoryAgent: stores and indexes captured FP knowledge.

Stores each captured flexible packaging item against its phase and slot
(Acquisition -> Storage) and indexes it for retrieval. Mirrors the MAS data
store that held the order and stock records.
"""
from hclsskm.base.BaseAgent import BaseAgent

class RepositoryAgent(BaseAgent):
    def __init__(self, model):
        super().__init__(model, "RepositoryAgent", "module")
    def handle(self, item):
        self.log("stores entry (Acquisition->Storage)", f"{item['id']} -> slot {item['slot']}")
        if self.model.store is not None:
            self.model.store.write(item, "M1")
        return True
