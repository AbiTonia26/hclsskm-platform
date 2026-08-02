"""Modality 1 - within-phase: the KM cycle iterates inside each FP phase.

For each flexible packaging item, Acquisition -> Storage -> Distribution ->
Utilisation completes before the phase closes, subject to Loop-entry compliance.
Each step is emitted as a captured agent-to-agent message so the run can be
rendered as a sequence diagram by the message sniffer.
"""
class WithinPhaseModality:
    def __init__(self, model):
        self.model = model
    def run(self, item, compliance):
        captured = self.model.rng.random() < compliance
        if captured:
            role = self.model.role_agent_for(item)
            role.send("RepositoryAgent", "REQUEST", f"submit {item['id']}")
            self.model.repository.send("KnowledgeStoreAgent", "CAPTURE", "store (Acq->Sto)")
            self.model.repository.send("AccessLayerAgent", "REQUEST", "distribute")
            self.model.access.send(item["role"], "INFORM", "grant role access (Dist)")
            if item["form"] == "Tacit":
                self.model.reasoning.send("KnowledgeStoreAgent", "CAPTURE", "rationale tacit->explicit")
            self.model.repository.handle(item)
            self.model.access.handle(item)
            self.model.reasoning.handle(item)
        return captured
