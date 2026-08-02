"""CaptureRationaleBehaviour: convert a tacit recognition into an explicit, stored rationale."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class CaptureRationaleBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("convert", item['id'])
        return True
