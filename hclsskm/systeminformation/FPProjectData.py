"""FPProjectData: the flexible packaging project knowledge base.

This is the system-information data source for the HCLSS-KM mechanism, holding
the forty confirmed knowledge items the flexible packaging DMAIC project
generated (Aug 2023 to Apr 2024). Each item is a real decision, rationale,
lesson, parameter setting, or countermeasure justification from the project.
Mirrors the MAS system-information provider that held the shared case data.
"""

FP_PROJECT = {
    "site": "Flexible packaging FMCG line (laminate process)",
    "period": "Aug 2023 - Apr 2024",
    "baseline": {"units": 405, "defects": 37, "opportunities": 9, "DPMO": 10151, "sigma": 3.82, "QY": 92.59, "FPY": 90.86},
    "control":  {"units": 405, "defects": 23, "DPMO": 6310, "sigma": 4.0, "QY": 94.32},
    "defect_families": ["off-registration", "cell filling", "adhesive speckling", "delamination", "curling", "multi-defect"],
    "control_defect_mix": {"off-registration": 17, "cell filling": 2, "adhesive speckling": 1, "delamination": 2, "curling": 0, "multi-defect": 1},
    "sustainment": {"weeks": 12, "period": "Apr-Jul 2024", "sigma_aggregate": 3.98, "week8": "transient OCAP breach and recovery"},
}

# The forty knowledge items the project generated, by DMAIC phase.
FP_ITEMS = [
    {"id": 'KI-001', "phase": 'Define', "slot": 'D-101', "itype": 'Decision', "desc": 'Project scope set as defect reduction on the flexible packaging line, bounded to the laminate process', "form": 'Tacit', "needed": 'Yes', "role": 'LSS Lead'},
    {"id": 'KI-002', "phase": 'Define', "slot": 'D-103', "itype": 'Rationale', "desc": 'CTQ definition: which customer-experienced failures count as defects (VOC translated to the six defect families)', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-003', "phase": 'Define', "slot": 'D-102', "itype": 'Decision', "desc": 'SIPOC process boundary: which process steps were in and out of scope', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-004', "phase": 'Define', "slot": 'D-101', "itype": 'Decision', "desc": 'Improvement target adopted at charter (sigma/DPMO goal the project committed to)', "form": 'Explicit', "needed": 'Yes', "role": 'LSS Lead'},
    {"id": 'KI-005', "phase": 'Define', "slot": 'D-104', "itype": 'Decision', "desc": 'Team composition and role allocation (lead, process engineers, operator involvement)', "form": 'Explicit', "needed": 'Yes', "role": 'LSS Lead'},
    {"id": 'KI-006', "phase": 'Measure', "slot": 'M-101', "itype": 'Decision', "desc": 'Opportunity model: nine defect opportunities per unit, and what the nine are', "form": 'Tacit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-007', "phase": 'Measure', "slot": 'M-101', "itype": 'Decision', "desc": 'Defect classification scheme: operational definitions and boundaries of the six families', "form": 'Explicit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-008', "phase": 'Measure', "slot": 'M-101', "itype": 'Decision', "desc": 'Sampling frame: 405 units across 15 production days, 3-shift coverage', "form": 'Tacit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-009', "phase": 'Measure', "slot": 'M-102', "itype": 'Decision', "desc": 'Calculation conventions adopted: DPU to DPMO to sigma conversion (incl. shift convention)', "form": 'Explicit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-010', "phase": 'Measure', "slot": 'M-102', "itype": 'Rationale', "desc": 'Baseline reading: DPMO 10,151 / sigma 3.82 interpreted as the improvement case to be made', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-011', "phase": 'Measure', "slot": 'M-102', "itype": 'Decision', "desc": 'Yield definitions: QY 92.59% vs FPY 90.86% distinction and what each was used for', "form": 'Explicit', "needed": 'No', "role": 'Engineer'},
    {"id": 'KI-012', "phase": 'Measure', "slot": 'M-103', "itype": 'Decision', "desc": 'Measurement trust decision: how defect counting was checked before baselining (MSA approach)', "form": 'Tacit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-013', "phase": 'Analyse', "slot": 'A-101', "itype": 'Rationale', "desc": 'Pareto prioritisation: off-registration identified as the dominant family to attack', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-014', "phase": 'Analyse', "slot": 'A-102', "itype": 'Lesson', "desc": 'Root-cause hypotheses per family (fishbone content) and which were carried forward', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-015', "phase": 'Analyse', "slot": 'A-102', "itype": 'Decision', "desc": 'Cause-and-effect weighting: which candidate causes were screened in/out and on what grounds', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-016', "phase": 'Analyse', "slot": 'A-103', "itype": 'Decision', "desc": 'FMEA prioritisation: highest-ranked failure modes and the ranking grounds', "form": 'Explicit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-017', "phase": 'Analyse', "slot": 'A-104', "itype": 'Decision', "desc": 'Bridge decision: Improve effort focused on lamination/registration parameters', "form": 'Tacit', "needed": 'Yes', "role": 'LSS Lead'},
    {"id": 'KI-018', "phase": 'Improve', "slot": 'I-102', "itype": 'Decision', "desc": 'DOE factor selection: which laminate process variables were chosen and why', "form": 'Tacit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-019', "phase": 'Improve', "slot": 'I-102', "itype": 'Decision', "desc": 'DOE level selection: the levels tested per factor and why those ranges', "form": 'Explicit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-020', "phase": 'Improve', "slot": 'I-102', "itype": 'Rationale', "desc": 'DOE outcome interpretation: which setting won and the evidence reading', "form": 'Tacit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-021', "phase": 'Improve', "slot": 'I-103', "itype": 'Parameter setting', "desc": 'Adopted laminate parameter setting and its justification', "form": 'Explicit', "needed": 'Yes', "role": 'Operator'},
    {"id": 'KI-022', "phase": 'Improve', "slot": 'I-103', "itype": 'Countermeasure justification', "desc": 'Off-registration countermeasure: what was changed and why (17 residual at Control implies partial success reading)', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-023', "phase": 'Improve', "slot": 'I-103', "itype": 'Countermeasure justification', "desc": 'Cell filling countermeasure and grounds (reduced to 2)', "form": 'Tacit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-024', "phase": 'Improve', "slot": 'I-103', "itype": 'Countermeasure justification', "desc": 'Adhesive speckling countermeasure and grounds (reduced to 1)', "form": 'Tacit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-025', "phase": 'Improve', "slot": 'I-103', "itype": 'Countermeasure justification', "desc": 'Delamination countermeasure and grounds (reduced to 2)', "form": 'Tacit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-026', "phase": 'Improve', "slot": 'I-103', "itype": 'Countermeasure justification', "desc": 'Curling countermeasure: the change that took the family to zero', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-027', "phase": 'Improve', "slot": 'I-103', "itype": 'Decision', "desc": 'Multi-defect handling rule: how multi-defect units were classified and addressed', "form": 'Explicit', "needed": 'No', "role": 'Engineer'},
    {"id": 'KI-028', "phase": 'Improve', "slot": 'I-104', "itype": 'Decision', "desc": 'Pilot/verification approach before Control: how countermeasures were trialled', "form": 'Tacit', "needed": 'Yes', "role": 'LSS Lead'},
    {"id": 'KI-029', "phase": 'Control', "slot": 'C-101', "itype": 'Decision', "desc": 'Control plan content: what is monitored, by whom, at what frequency', "form": 'Explicit', "needed": 'Yes', "role": 'Operator'},
    {"id": 'KI-030', "phase": 'Control', "slot": 'C-102', "itype": 'Decision', "desc": 'SPC chart selection and subgrouping rationale (np-chart approach)', "form": 'Explicit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-031', "phase": 'Control', "slot": 'C-102', "itype": 'Decision', "desc": 'Control limit derivation: how the limits were set from the data', "form": 'Explicit', "needed": 'Yes', "role": 'Engineer'},
    {"id": 'KI-032', "phase": 'Control', "slot": 'C-103', "itype": 'Decision', "desc": 'OCAP triggers and response logic: what conditions trigger action and the prescribed responses', "form": 'Explicit', "needed": 'Yes', "role": 'Operator'},
    {"id": 'KI-033', "phase": 'Control', "slot": 'C-103', "itype": 'Lesson', "desc": 'Week 8 breach diagnosis: what caused the transient excursion', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-034', "phase": 'Control', "slot": 'C-103', "itype": 'Lesson', "desc": 'Week 8 response: what was done, and why it restored control', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
    {"id": 'KI-035', "phase": 'Control', "slot": 'C-104', "itype": 'Decision', "desc": 'Standardisation: which process changes entered SOPs/work instructions', "form": 'Explicit', "needed": 'Yes', "role": 'Operator'},
    {"id": 'KI-036', "phase": 'Control', "slot": 'C-104', "itype": 'Decision', "desc": 'Handover: who owns monitoring and response after project close', "form": 'Tacit', "needed": 'Yes', "role": 'LSS Lead'},
    {"id": 'KI-037', "phase": 'Control', "slot": 'C-102', "itype": 'Decision', "desc": 'Post-Control verification design: repeat 405 units / 15 days for comparability with baseline', "form": 'Explicit', "needed": 'No', "role": 'Engineer'},
    {"id": 'KI-038', "phase": 'Control', "slot": 'C-102', "itype": 'Rationale', "desc": 'Control reading: DPMO 6,310 / sigma ~4.0 judged against the charter target', "form": 'Tacit', "needed": 'Yes', "role": 'LSS Lead'},
    {"id": 'KI-039', "phase": 'Control', "slot": 'C-102', "itype": 'Decision', "desc": 'Sustainment window design: 12 weeks Apr-Jul 2024 as the monitoring scope', "form": 'Tacit', "needed": 'No', "role": 'LSS Lead'},
    {"id": 'KI-040', "phase": 'Control', "slot": 'C-105', "itype": 'Lesson', "desc": 'Project-level lesson: which interventions the team judged decisive for the 37-to-23 reduction', "form": 'Tacit', "needed": 'Yes', "role": 'Team'},
]

def items_for_phase(phase):
    return [i for i in FP_ITEMS if i['phase'] == phase]

def items_for_role(role):
    return [i for i in FP_ITEMS if i['role'] == role]
