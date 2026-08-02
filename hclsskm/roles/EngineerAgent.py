"""EngineerAgent: the process engineer as analytical author for the FP project.

The engineer authors the measurement and analytical record. In the flexible
packaging project these are the items below: the opportunity model, the DPMO
to sigma conventions, the FMEA prioritisation, the DOE factor and level
selection, and the per-family countermeasure justifications.
"""
from hclsskm.base.BaseAgent import BaseAgent
from hclsskm.roles.AuthorAnalysisBehaviour import AuthorAnalysisBehaviour

class EngineerAgent(BaseAgent):
    # FP knowledge items this role authors
    FP_ENGINEER_ITEMS = [
        "KI-006: Opportunity model: nine defect opportunities per unit, and what the nine are",
        "KI-008: Sampling frame: 405 units across 15 production days, 3-shift coverage",
        "KI-009: Calculation conventions adopted: DPU to DPMO to sigma conversion (incl. shift convention)",
        "KI-011: Yield definitions: QY 92.59% vs FPY 90.86% distinction and what each was used for",
        "KI-012: Measurement trust decision: how defect counting was checked before baselining (MSA approac",
        "KI-016: FMEA prioritisation: highest-ranked failure modes and the ranking grounds",
        "KI-018: DOE factor selection: which laminate process variables were chosen and why",
        "KI-019: DOE level selection: the levels tested per factor and why those ranges",
        "KI-020: DOE outcome interpretation: which setting won and the evidence reading",
        "KI-023: Cell filling countermeasure and grounds (reduced to 2)",
        "KI-024: Adhesive speckling countermeasure and grounds (reduced to 1)",
        "KI-025: Delamination countermeasure and grounds (reduced to 2)",
        "KI-027: Multi-defect handling rule: how multi-defect units were classified and addressed",
        "KI-030: SPC chart selection and subgrouping rationale (np-chart approach)",
        "KI-031: Control limit derivation: how the limits were set from the data",
        "KI-037: Post-Control verification design: repeat 405 units / 15 days for comparability with baseli",
    ]

    def __init__(self, model):
        super().__init__(model, "EngineerAgent", "role")
        self.behaviour = AuthorAnalysisBehaviour(self)

    def act(self, item):
        return self.behaviour.action(item)
