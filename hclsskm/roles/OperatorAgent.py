"""OperatorAgent: the line operator as knowledge source for the FP project.

The operator contributes the situated recognitions only the line position
produces. In the flexible packaging project these are the items below: the
adopted laminate parameter setting, the control-plan monitoring points, the
OCAP response steps, and the standardised work changes.
"""
from hclsskm.base.BaseAgent import BaseAgent
from hclsskm.roles.ContributeKnowledgeBehaviour import ContributeKnowledgeBehaviour

class OperatorAgent(BaseAgent):
    # FP knowledge items this role holds and contributes
    FP_OPERATOR_ITEMS = [
        "KI-021: Adopted laminate parameter setting and its justification",
        "KI-029: Control plan content: what is monitored, by whom, at what frequency",
        "KI-032: OCAP triggers and response logic: what conditions trigger action and the prescribed respon",
        "KI-035: Standardisation: which process changes entered SOPs/work instructions",
    ]

    def __init__(self, model):
        super().__init__(model, "OperatorAgent", "role")
        self.behaviour = ContributeKnowledgeBehaviour(self)

    def act(self, item):
        return self.behaviour.action(item)
