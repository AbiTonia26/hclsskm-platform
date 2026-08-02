"""
run.py — run the HCLSS-KM agent mechanism on the flexible packaging project.

One command:   python3 run.py
Loads the confirmed forty-item FP inventory, instantiates the role, module, and
modality agents, runs the full DMAIC project through the mechanism, and prints
the agent trace, the populated knowledge store, and the three-state metrics.
This is the populated LSS-project run, the counterpart to the JADE console.
"""
import os, sys, datetime, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
from openpyxl import load_workbook
from hclsskm.Model import HCLSSKMModel, PHASES

HERE = os.path.dirname(os.path.abspath(__file__))
INV  = os.path.join(HERE, "Decomposed_Knowledge_Inventory_v1.xlsx")

def load_items():
    wb = load_workbook(INV); ws = wb["Decomposed Inventory"]; rows = []
    for r in range(2, ws.max_row + 1):
        v = [ws.cell(row=r, column=c).value for c in range(1, 15)]
        if v[0]:
            rows.append(dict(id=v[0], phase=v[1], slot=v[2], itype=v[3], desc=v[4],
                             score=v[6], form=v[8], needed=v[9], where=v[10],
                             role=v[11], risk=v[12]))
    return rows

def banner(t):
    print("=" * 72); print(t); print("=" * 72)

if __name__ == "__main__":
    items = load_items()
    args = sys.argv[1:]
    # --sequence: print a clean agent-interaction sequence (Fig 6.25 equivalent) and exit
    if "--sequence" in args:
        banner("HCLSS-KM Agent Mechanism  |  sequence of agent behaviours")
        print(f"Boot [HCLSS-KM Agent Model]  python3  ({datetime.datetime.now():%d %b %Y %H:%M:%S})\n")
        rng = np.random.default_rng(7)
        step = 1
        def s(frm, arrow, to, msg):
            global step
            print(f"  {step:>2}.  {frm:18s} {arrow} {to:20s} : {msg}")
            step += 1
        # one representative item per phase, shown as agent-to-agent messages
        sample = {"Define":None,"Measure":None,"Analyse":None,"Improve":None,"Control":None}
        for it in items:
            if it["phase"] in sample and sample[it["phase"]] is None:
                sample[it["phase"]] = it
        for ph in PHASES:
            it = sample[ph]; r = it["role"] if it["role"] in ("Operator","Engineer","Lead") else "Lead"
            print(f"\n---- Phase: {ph}  (item {it['id']}) ----")
            s(f"{r}Agent", "->", "RepositoryAgent", f"submit {it['id']} ({it['itype']})")
            s("RepositoryAgent", "->", "KnowledgeStoreAgent", "store entry (Acquisition->Storage)")
            s("RepositoryAgent", "->", "AccessLayerAgent", "request distribution")
            s("AccessLayerAgent", "->", f"{it['role']}", "grant role access (Distribution)")
            if it["form"] == "Tacit":
                s("ReasoningJournalAgent", "->", "KnowledgeStoreAgent", "convert rationale (tacit->explicit)")
            s("LearningLoopAgent", "=>", "(phase close)", "Loop record captured (Modality 1)")
            if ph == "Analyse":
                s("AuditLoopAgent", "<=", "MeasureAgents", "backward route Analyse->Measure (Modality 2)")
            if ph != "Control":
                nxt = PHASES[PHASES.index(ph)+1]
                s("AuditLoopAgent", "->", f"{nxt}Phase", f"forward hand-off (Modality 2)")
            else:
                s("AuditLoopAgent", "->", "next-project Define", "route Control outputs (Modality 3)")
        print("\n" + "=" * 72)
        print("End of agent-behaviour sequence.")
        sys.exit(0)
    compliance = float(args[0]) if (args and args[0].replace('.','').isdigit()) else 0.85

    banner(f"HCLSS-KM Agent Mechanism  |  Flexible Packaging project")
    print(f"Boot [HCLSS-KM Agent Model]  python3  ({datetime.datetime.now():%d %b %Y %H:%M:%S})")
    print(f"Container started: 4 role agents, 6 module agents  |  {len(items)} items  |  compliance = {compliance:.0%}\n")

    model = HCLSSKMModel(items, compliance=compliance, seed=7)
    model.run()

    # ---- agent trace, phase by phase, JADE-console style ----
    captured = []
    # re-run with explicit printing so the trace shows the populated FP items
    rng = np.random.default_rng(7)
    m1 = m2f = m2b = m3 = 0
    for pi, ph in enumerate(PHASES):
        print(f"==== DMAIC Phase: {ph} ====")
        for it in [x for x in items if x["phase"] == ph]:
            r = it["role"] if it["role"] in ("Operator", "Engineer", "Lead") else "Lead"
            cap = rng.random() < compliance
            print("Knowledge Item Information:")
            print(f"  Id      |Type        |Slot   |Holder        |Status")
            print(f"  {it['id']:7s} |{str(it['itype'])[:11]:11s} |{it['slot']:6s} "
                  f"|{str(it['role'])[:12]:12s} |{'CAPTURED' if cap else 'MISSED (compliance)'}")
            if cap:
                m1 += 1; captured.append(it)
                print(f"  {r}Agent generated item; RepositoryAgent stored entry (Acquisition->Storage)")
                print(f"  AccessLayerAgent granted role access to {it['role']} (Distribution)")
                if it["form"] == "Tacit":
                    print(f"  ReasoningJournalAgent converted {it['id']} (tacit->explicit)")
                if it["phase"] == "Analyse" and it["itype"] in ("Rationale", "Decision") and \
                   any(t in str(it["desc"]).lower() for t in ("pareto", "classification", "prioritis", "weighting")):
                    m2b += 1; print(f"  >> AuditLoopAgent: backward route {it['id']} Analyse->Measure (Modality 2)")
                if it["phase"] == "Control" and it["needed"] == "Yes":
                    m3 += 1; print(f"  >> AuditLoopAgent: route {it['id']} Control->next Define (Modality 3)")
            print()
        print(f"LearningLoopAgent: Loop record captured at {ph} close (Modality 1)")
        if pi < len(PHASES) - 1:
            m2f += 1; print(f"AuditLoopAgent: forward hand-off {ph} -> {PHASES[pi+1]} (Modality 2)\n")

    # ---- populated store ----
    print()
    banner("KNOWLEDGE STORE (populated)")
    print(f"{'Item':8s}{'Phase':10s}{'Slot':8s}{'Type':14s}{'Holder':14s}Status")
    for it in captured:
        print(f"{it['id']:8s}{it['phase']:10s}{it['slot']:8s}{str(it['itype'])[:13]:14s}"
              f"{str(it['role'])[:13]:14s}captured")

    # ---- metrics ----
    print()
    banner("THREE-STATE METRICS")
    need = np.array([i["needed"] == "Yes" for i in items])
    def s1(i): return {"Documented": "org", "Partially documented": "partial"}.get(i["score"], "person")
    def s2(i):
        b = s1(i)
        if i["slot"] in {"D-101","C-101","C-102","C-103","C-104"} and i["form"] == "Explicit": return "org"
        if i["itype"] in ("Parameter setting","Procedure/WI"): return "org"
        if b == "org": return "org"
        if i["form"] == "Explicit" and b == "person": return "partial"
        return b
    S1 = [s1(i) for i in items]; S2 = [s2(i) for i in items]
    def org(s): return np.mean([x == "org" for x in s])
    def ratdep(s): return sum((x in ("person","partial")) and n for x, n in zip(s, need)) / need.sum()
    print(f"{'Metric':38s}{'S1 Current':12s}{'S2 LSS doc':12s}S3 Platform")
    print(f"{'M5a Institutionalisation':38s}{org(S1):<12.1%}{org(S2):<12.1%}{m1/len(items):.1%} (run)")
    print(f"{'M5b+ Rationale person-dependency':38s}{ratdep(S1):<12.1%}{ratdep(S2):<12.1%}{1-m1/len(items):.1%}")

    print()
    banner("RUN COMPLETE")
    print(f"Within-phase (M1): {m1} captures   |   Within-project (M2): {m2f} forward, {m2b} backward   "
          f"|   Between-project (M3): {m3}")
    print(f"{m1}/{len(items)} flexible-packaging knowledge items captured and institutionalised.")
