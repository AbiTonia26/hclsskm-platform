"""GrantRoleAccessBehaviour: surface the item to the role that needs it (Distribution)."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class GrantRoleAccessBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("surface", item['id'])
        return True
