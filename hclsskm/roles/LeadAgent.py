"""LeadAgent: the improvement lead as custodian for the FP project.

The lead sets the charter, owns the bridge decisions, and curates the record.
In the flexible packaging project these are the items below: the project scope,
the improvement target, the team composition, the Analyse-to-Improve bridge
decision, the handover, and the control-reading judgement.
"""
from hclsskm.base.BaseAgent import BaseAgent
from hclsskm.roles.ReviewAndReportBehaviour import ReviewAndReportBehaviour

class LeadAgent(BaseAgent):
    # FP knowledge items this role owns and curates
    FP_LEAD_ITEMS = [
        "KI-001: Project scope set as defect reduction on the flexible packaging line, bounded to the lamin",
        "KI-004: Improvement target adopted at charter (sigma/DPMO goal the project committed to)",
        "KI-005: Team composition and role allocation (lead, process engineers, operator involvement)",
        "KI-017: Bridge decision: Improve effort focused on lamination/registration parameters",
        "KI-028: Pilot/verification approach before Control: how countermeasures were trialled",
        "KI-036: Handover: who owns monitoring and response after project close",
        "KI-038: Control reading: DPMO 6,310 / sigma ~4.0 judged against the charter target",
        "KI-039: Sustainment window design: 12 weeks Apr-Jul 2024 as the monitoring scope",
    ]

    def __init__(self, model):
        super().__init__(model, "LeadAgent", "role")
        self.behaviour = ReviewAndReportBehaviour(self)

    def act(self, item):
        return self.behaviour.action(item)
