"""AuditLoopAgent: triggers the Learning Loop modalities for the FP project.

Carries the modality triggers. The canonical within-project backward route in
the flexible packaging project is the Analyse Pareto/classification reading
returning to Measure for reconciliation; the between-project route carries the
Control and sustainment outputs into the next project's Define.
"""
from hclsskm.base.BaseAgent import BaseAgent

class AuditLoopAgent(BaseAgent):
    def __init__(self, model):
        super().__init__(model, "AuditLoopAgent", "module")
    def log_event(self, action, detail):
        self.log(action, detail)
