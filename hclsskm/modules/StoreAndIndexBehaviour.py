"""StoreAndIndexBehaviour: store the entry and index it (Acquisition -> Storage)."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class StoreAndIndexBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("store", item['id'])
        return True
