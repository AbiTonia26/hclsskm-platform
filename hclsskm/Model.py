"""HCLSSKMModel: runs the FP project through the agent mechanism.

Instantiates the four role agents, six module agents, the knowledge store, and
the three modality behaviours, then runs the forty flexible packaging items
(from FPProjectData) through the mechanism. Mirrors the MAS model that ran the
food-distribution case through its agents.
"""
import numpy as np
from mesa import Model
from hclsskm.roles.OperatorAgent import OperatorAgent
from hclsskm.roles.EngineerAgent import EngineerAgent
from hclsskm.roles.LeadAgent import LeadAgent
from hclsskm.modules.RepositoryAgent import RepositoryAgent
from hclsskm.modules.ReasoningJournalAgent import ReasoningJournalAgent
from hclsskm.modules.AccessLayerAgent import AccessLayerAgent
from hclsskm.modules.TrainingAgent import TrainingAgent
from hclsskm.modules.CoPAgent import CoPAgent
from hclsskm.modules.AuditLoopAgent import AuditLoopAgent
from hclsskm.modalities.WithinPhaseModality import WithinPhaseModality
from hclsskm.modalities.WithinProjectModality import WithinProjectModality
from hclsskm.modalities.BetweenProjectModality import BetweenProjectModality
from hclsskm.systeminformation.KnowledgeStoreAgent import KnowledgeStoreAgent
from hclsskm.systeminformation.FPProjectData import FP_ITEMS

PHASES = ["Define", "Measure", "Analyse", "Improve", "Control"]

class HCLSSKMModel(Model):
    def __init__(self, items=None, compliance=0.85, seed=None):
        super().__init__(seed=seed)
        self.items = items if items is not None else FP_ITEMS
        self.compliance = compliance
        self.rng = np.random.default_rng(seed)
        self.trace = []
        self.messages = []   # captured agent-to-agent messages (sniffer log)
        self.operator = OperatorAgent(self)
        self.engineer = EngineerAgent(self)
        self.lead = LeadAgent(self)
        self.repository = RepositoryAgent(self)
        self.reasoning = ReasoningJournalAgent(self)
        self.access = AccessLayerAgent(self)
        self.training = TrainingAgent(self)
        self.cop = CoPAgent(self)
        self.audit = AuditLoopAgent(self)
        self.store = KnowledgeStoreAgent(self)
        self.m_phase = WithinPhaseModality(self)
        self.m_project = WithinProjectModality(self)
        self.m_between = BetweenProjectModality(self)
        self.m1 = self.m2f = self.m2b = self.m3 = 0

    def role_agent_for(self, item):
        return {"Operator": self.operator, "Engineer": self.engineer,
                "LSS Lead": self.lead}.get(item["role"], self.lead)

    def run(self):
        for pi, phase in enumerate(PHASES):
            for item in [i for i in self.items if i["phase"] == phase]:
                if self.m_phase.run(item, self.compliance):
                    self.m1 += 1
                    if self.m_project.backward(item): self.m2b += 1
                    if self.m_between.run(item): self.m3 += 1
            if pi < len(PHASES) - 1:
                self.m_project.forward(phase, PHASES[pi+1]); self.m2f += 1
        return self
