"""HostForumBehaviour: host informal cross-shift knowledge exchange."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class HostForumBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("host", item['id'])
        return True
