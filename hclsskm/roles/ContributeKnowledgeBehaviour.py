"""ContributeKnowledgeBehaviour: submit a line recognition for capture (flexible packaging project)."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class ContributeKnowledgeBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("generates item", f"{item['id']} ({item['itype']}) - {item['desc'][:50]}")
        return item
