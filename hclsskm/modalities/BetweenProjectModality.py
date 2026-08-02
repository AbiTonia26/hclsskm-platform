"""Modality 3 - between-project routing (FP project).

The flexible packaging Control-phase and sustainment outputs needed downstream
(the control plan, the OCAP logic, the Week 8 lesson, the project-level lesson)
route into the Define phase of the next improvement project.
"""
class BetweenProjectModality:
    def __init__(self, model):
        self.model = model
    def run(self, item):
        if item["phase"] == "Control" and item["needed"] == "Yes":
            self.model.audit.send("next-project Define", "ROUTE", f"carry {item['id']} forward")
            self.model.audit.log("route Control->next-project Define", item["id"])
            return True
        return False
