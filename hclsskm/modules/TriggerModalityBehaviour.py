"""TriggerModalityBehaviour: fire the within-project and between-project routing."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class TriggerModalityBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("fire", item['id'])
        return True
