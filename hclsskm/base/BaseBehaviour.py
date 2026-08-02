"""Base behaviour: the unit of work an agent performs on a knowledge item."""
class BaseBehaviour:
    def __init__(self, agent):
        self.agent = agent
    def action(self, item):
        raise NotImplementedError
