"""Modality 2 - within-project routing, both directions (FP project).

Forward: at every FP phase close the captured knowledge is handed to the next
phase. Backward: the Analyse Pareto/classification reading (which depends on the
Measure-phase defect classification and opportunity model) routes back to
Measure for reconciliation - the canonical Analyse -> Measure return.
"""
class WithinProjectModality:
    def __init__(self, model):
        self.model = model
    def forward(self, from_phase, to_phase):
        self.model.audit.send(f"{to_phase}Phase", "ROUTE", f"forward hand-off {from_phase}->{to_phase}")
        self.model.audit.log("forward hand-off (within-project)", f"{from_phase} -> {to_phase}")
        return True
    def backward(self, item):
        terms = ("pareto", "classification", "prioritis", "weighting")
        if item["phase"] == "Analyse" and item["itype"] in ("Rationale", "Decision") \
           and any(t in str(item["desc"]).lower() for t in terms):
            self.model.audit.send("MeasurePhase", "ROUTE", f"backward {item['id']} Analyse->Measure")
            self.model.audit.log("backward route Analyse->Measure (reconcile)", item["id"])
            return True
        return False
