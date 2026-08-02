"""HostCurriculumBehaviour: present role-appropriate training content."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class HostCurriculumBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("present", item['id'])
        return True
