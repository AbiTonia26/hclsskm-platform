"""
HCLSS-KM Platform — Flexible Packaging demonstration instance
Run:  streamlit run hclsskm_app.py
Light blue / white theme. Pre-filled and FULLY CAPTURED with the flexible packaging
project's forty knowledge items: each item opens already carrying its artefact and
rationale, the store shows every item institutionalised, and the metrics reflect the
platform demonstration state. This is the FP worked example as held by the platform.
"""
import os, sqlite3, datetime, sys
import streamlit as st
import pandas as pd
import numpy as np
from openpyxl import load_workbook

HERE = os.path.dirname(os.path.abspath(__file__))
# the HKP platform sits on the Mesa agent engine; import it as the routing engine
sys.path.insert(0, HERE)
try:
    from hclsskm.Model import HCLSSKMModel, PHASES as ENGINE_PHASES
    ENGINE = True
except Exception:
    ENGINE = False
INV  = os.path.join(HERE, "Decomposed_Knowledge_Inventory_v1.xlsx")
DB   = os.path.join(HERE, "hclsskm_live.db")

# ---- light blue theme ----
BLUE   = "#2F77B6"   # primary
BLUEDK = "#1F5C90"
BLUELT = "#EaF2Fb"   # light panel
BLUEBG = "#F4F9FE"   # sidebar
GREEN  = "#2e8b2e"

PHASES = ["Define","Measure","Analyse","Improve","Control"]
ESTATE = {
 "Define":  [("D-101","Project Charter"),("D-102","SIPOC"),("D-103","Voice of the Customer"),("D-104","Stakeholder & Team Mapping"),("D-105","Learning Loop")],
 "Measure": [("M-101","Data Collection Plan"),("M-102","Baseline Measurement (DPMO/Sigma)"),("M-103","Measurement System Analysis"),("M-104","Process Capability"),("M-105","Learning Loop")],
 "Analyse": [("A-101","Pareto Analysis"),("A-102","Fishbone / Cause & Effect"),("A-103","FMEA"),("A-104","Hypothesis Testing"),("A-105","Learning Loop")],
 "Improve": [("I-101","Solution Generation"),("I-102","Design of Experiments"),("I-103","Pilot & Countermeasures"),("I-104","Implementation Plan"),("I-105","Learning Loop")],
 "Control": [("C-101","Control Plan"),("C-102","SPC Charts & Sustainment Monitoring"),("C-103","OCAP"),("C-104","Standardisation, Documentation & Handover"),("C-105","Learning Loop")],
}
LOOP_Q = ["What decisions did this phase take, and on what grounds?",
          "What did the team learn that is not yet written anywhere?",
          "What must the next phase know before it starts?",
          "What would be lost if this team changed tomorrow?"]
ROLE_RIGHTS = {"Operator":"Contribute","Process Engineer":"Author / Review","Improvement Lead":"Edit / Review / Report"}

def conn(): return sqlite3.connect(DB, check_same_thread=False)

@st.cache_data
def load_items():
    wb=load_workbook(INV); ws=wb["Decomposed Inventory"]; rows=[]
    for r in range(2,ws.max_row+1):
        v=[ws.cell(row=r,column=c).value for c in range(1,15)]
        if v[0]:
            rows.append(dict(id=v[0],phase=v[1],slot=v[2],itype=v[3],desc=v[4],entail=v[5],
                             score=v[6],form=v[8],needed=v[9],where=v[10],role=v[11],risk=v[12]))
    return rows

def init_db(seed_items):
    c=conn(); cur=c.cursor()
    cur.execute("""CREATE TABLE IF NOT EXISTS store(
        item_id TEXT PRIMARY KEY, phase TEXT, slot TEXT, itype TEXT, artefact TEXT,
        rationale TEXT, holder_role TEXT, captured INTEGER, modality TEXT, ts TEXT)""")
    cur.execute("SELECT COUNT(*) FROM store"); n=cur.fetchone()[0]
    if n==0:
        # FULLY CAPTURED FP demonstration state: seed artefact + rationale from the inventory
        ts=datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        for it in seed_items:
            artefact = it.get('entail') or "Recorded"
            rationale= it['desc']
            cur.execute("INSERT OR IGNORE INTO store VALUES(?,?,?,?,?,?,?,?,?,?)",
                (it['id'],it['phase'],it['slot'],it['itype'],artefact,rationale,it['role'],1,"M1",ts))
    c.commit(); c.close()

def store_df():
    c=conn(); df=pd.read_sql_query("SELECT * FROM store",c); c.close(); return df
def save_entry(item_id, artefact, rationale, role):
    c=conn(); c.execute("UPDATE store SET artefact=?,rationale=?,captured=1,modality='M1',ts=? WHERE item_id=?",
        (artefact,rationale,datetime.datetime.now().strftime("%Y-%m-%d %H:%M"),item_id)); c.commit(); c.close()
def reset_db():
    if os.path.exists(DB): os.remove(DB)

items=load_items(); init_db(items)
DESC={i['id']:i['desc'] for i in items}; META={i['id']:i for i in items}

st.set_page_config(page_title="HCLSS-KM Platform — Flexible Packaging", layout="wide", initial_sidebar_state="expanded")
st.markdown(f"""
<style>
.stApp {{ background:#ffffff; }}
section[data-testid="stSidebar"] {{ background:{BLUEBG}; border-right:1px solid #d8e6f3; }}
.topbar {{ background:{BLUE}; color:white; padding:14px 20px; border-radius:6px; font-size:20px; font-weight:700; margin-bottom:14px; }}
.modrow {{ border:1px solid #dbe7f2; border-left:6px solid {BLUE}; padding:10px 14px; border-radius:4px; margin-bottom:8px; background:#fff; }}
.modrow.done {{ border-left:6px solid {GREEN}; background:#f4faf4; }}
.loopq {{ background:{BLUELT}; border:1px solid #c5dcf0; padding:10px 14px; border-radius:4px; margin-bottom:8px; }}
.pill {{ display:inline-block; background:#eef4fa; border-radius:10px; padding:2px 10px; font-size:12px; color:#33627f; margin-left:4px; }}
.pill.ok {{ background:#dff0df; color:#2e7d32; }}
.metricbig {{ font-size:30px; font-weight:700; color:{BLUE}; }}
.stButton>button {{ background:{BLUE}; color:white; border:none; }}
.stButton>button:hover {{ background:{BLUEDK}; color:white; }}
</style>""", unsafe_allow_html=True)

st.sidebar.markdown(f"<div style='font-weight:700;color:{BLUE};font-size:18px'>HCLSS-KM Platform</div>", unsafe_allow_html=True)
st.sidebar.caption("Flexible Packaging demonstration instance")
role = st.sidebar.selectbox("Logged in as", ["Improvement Lead","Process Engineer","Operator"])
st.sidebar.caption(f"Rights: {ROLE_RIGHTS[role]}")
page = st.sidebar.radio("Navigate", ["Course home"]+PHASES+["Learning Loop review","Knowledge store","Run the mechanism","Metrics"])
df = store_df(); done=int(df['captured'].sum())
st.sidebar.progress(done/len(items), text=f"{done}/{len(items)} items captured")
if st.sidebar.button("Reset to full FP demonstration"):
    reset_db(); st.cache_data.clear(); st.rerun()

def topbar(t): st.markdown(f"<div class='topbar'>{t}</div>", unsafe_allow_html=True)
def slot_status(slot):
    s=df[df['slot']==slot]; return int(s['captured'].sum()), len(s)

if page=="Course home":
    topbar("HCLSS-KM: Flexible Packaging Project Knowledge System")
    st.write("The flexible packaging improvement project, held by the HCLSS-KM platform. Five DMAIC phases, "
             "twenty-five modules, each phase closing with a Learning Loop. This instance is fully populated: "
             "every one of the project's forty knowledge items is captured, with its rationale held and routed.")
    cols=st.columns(5)
    for c,ph in zip(cols,PHASES):
        cap=int(df[df['phase']==ph]['captured'].sum()); tot=len(df[df['phase']==ph])
        with c:
            st.markdown(f"<div class='modrow done'><b>{ph}</b><span class='pill ok'>{cap}/{tot}</span><br>"
                        f"<span style='font-size:13px;color:#666'>{tot} items institutionalised</span></div>", unsafe_allow_html=True)
    st.info("This is the platform demonstration state: the FP project's knowledge as the platform would hold it. "
            "Switch role (sidebar) to see role-sensitive access; open any module to read the captured item and its rationale.")

elif page in PHASES:
    topbar(f"Phase: {page}  —  Flexible Packaging")
    for code,name in ESTATE[page]:
        if role=="Operator" and code=="C-104": continue
        is_loop=code.endswith("105"); cap,tot=slot_status(code)
        cls="modrow done" if (tot>0 and cap==tot) else "modrow"
        badge=f"<span class='pill ok'>{cap}/{tot} captured</span>" if tot else ""
        st.markdown(f"<div class='{cls}'><b>{code}  {name}</b>"
                    f"<span class='pill'>{'Learning Loop' if is_loop else 'Tool slot'}</span>"
                    f"<span class='pill'>{ROLE_RIGHTS[role]}</span>{badge}</div>", unsafe_allow_html=True)
        with st.expander(f"Open {code}"):
            slot_rows=df[df['slot']==code]
            if is_loop:
                st.caption(f"Learning Loop — captures the {page} phase transition")
                for qi,q in enumerate(LOOP_Q):
                    st.markdown(f"<div class='loopq'>{q}</div>", unsafe_allow_html=True)
                    pre = slot_rows.iloc[0]['rationale'] if len(slot_rows) and qi==0 else ""
                    st.text_area("r", value=pre, key=f"loop_{code}_{qi}", label_visibility="collapsed", placeholder="(captured response)")
                if st.button("Submit Loop record", key=f"sub_{code}"):
                    for _,r in slot_rows.iterrows():
                        save_entry(r['item_id'], r['artefact'] or "Loop record", r['rationale'] or "captured at phase close", role)
                    st.success("Loop record stored."); st.rerun()
            else:
                if slot_rows.empty:
                    st.caption("No knowledge items decomposed to this slot in the FP sample.")
                for _,r in slot_rows.iterrows():
                    iid=r['item_id']; m=META.get(iid,{})
                    st.markdown(f"**{iid}** — {DESC.get(iid,'')}")
                    a=st.text_input("Artefact / value", value=r['artefact'], key=f"a_{iid}")
                    rat=st.text_area("Rationale (required)", value=r['rationale'], key=f"r_{iid}", placeholder="why this decision was made")
                    cc1,cc2=st.columns([1,3])
                    with cc1:
                        if st.button("Save entry", key=f"save_{iid}"):
                            if rat.strip(): save_entry(iid,a,rat,role); st.rerun()
                            else: st.error("Rationale required.")
                    with cc2:
                        st.caption(f"Form at origin: {m.get('form','-')} · needed downstream: {m.get('needed','-')} · status: captured")
                    st.divider()
    if role=="Operator" and page=="Control":
        st.caption("C-104 Standardisation, Documentation & Handover is held at Engineer / Lead access.")

elif page=="Learning Loop review":
    topbar("Learning Loop review — Flexible Packaging")
    if role=="Operator": st.warning("Loop review is available to the Process Engineer and Improvement Lead.")
    lr=df[df['slot'].str.endswith('105')]
    show=lr[['item_id','phase','captured','ts']].copy(); show['captured']=show['captured'].map({1:'submitted',0:'open'})
    st.dataframe(show.rename(columns={'item_id':'Loop item','phase':'Phase','captured':'Status','ts':'Submitted'}), use_container_width=True, hide_index=True)
    st.caption("Loop records are stored against the phase transition and retrievable by permitted roles.")

elif page=="Knowledge store":
    topbar("Knowledge store — Flexible Packaging (live)")
    show=df[['item_id','phase','slot','itype','holder_role','captured','ts']].copy()
    show['captured']=show['captured'].map({1:'captured',0:'pending'})
    st.dataframe(show.rename(columns={'item_id':'Item','holder_role':'Holder role','ts':'Captured at'}), use_container_width=True, hide_index=True, height=520)
    st.caption(f"{done}/{len(items)} items institutionalised. Open any item in the phase pages to read its artefact and rationale.")

elif page=="Run the mechanism":
    topbar("Run the mechanism — Flexible Packaging")
    st.caption("The platform runs the flexible packaging project through its underlying Mesa agent engine. The console below reports the engine's autonomous agent sequence.")
    comp=st.slider("Loop-entry compliance",0.50,1.00,0.85,0.05)
    if st.button("Run", type="primary"):
        now=datetime.datetime.now(); log=[]
        log.append(("boot", f"Boot [HCLSS-KM Platform : Mesa agent engine]  ({now.strftime('%d %b %Y %H:%M:%S')})"))
        if ENGINE:
            # genuinely call the engine: the platform face drives the Mesa model
            model = HCLSSKMModel(compliance=comp, seed=7)
            model.run()
            m1, m2f, m2b, m3 = model.m1, model.m2f, model.m2b, model.m3
            cap = m1
            log.append(("boot", f"Engine instantiated: 4 role agents, 6 module agents, knowledge store  |  compliance = {comp:.0%}"))
            log.append(("blank",""))
            # render the engine's real captured message log (sniffer-style)
            phase_now=None
            for msg in model.messages:
                # group by inferring phase from periodic ROUTE hand-offs is complex; show messages directly
                perf=msg["performative"]; frm=msg["from"]; to=msg["to"]; content=msg["content"]
                kind={"REQUEST":"act","CAPTURE":"conv","INFORM":"act","ROUTE":"fwd"}.get(perf,"act")
                log.append((kind, f"  {msg['n']:>3}  {frm} -> {to} : {perf} ({content})"))
            log.append(("blank",""))
            # update the live store to reflect the engine's captured items
            c=conn()
            for it in items[:cap]:
                c.execute("UPDATE store SET captured=1,modality='M1',ts=? WHERE item_id=?",(now.strftime('%H:%M:%S'),it['id']))
            c.commit(); c.close()
            log.append(("done", f"Run complete. {cap}/{len(items)} FP items captured and institutionalised by the engine."))
        else:
            log.append(("done","Engine package not found alongside the app; place the hclsskm/ package next to hclsskm_app.py."))
            m1=m2f=m2b=m3=cap=0
        a,b,d,e=st.columns(4)
        a.markdown(f"<div class='metricbig'>{cap}/{len(items)}</div>captured",unsafe_allow_html=True)
        b.markdown(f"<div class='metricbig'>{m1}</div>within-phase (M1)",unsafe_allow_html=True)
        d.markdown(f"<div class='metricbig'>{m2f}f-{m2b}b</div>within-project (M2)",unsafe_allow_html=True)
        e.markdown(f"<div class='metricbig'>{m3}</div>between-project (M3)",unsafe_allow_html=True)
        st.divider()
        cm={"boot":"#555","hdr":BLUEDK,"rec":BLUEDK,"row":"#222","act":"#222",
            "conv":"#1f6fae","back":"#15489f","fwd":BLUEDK,"fwd2":BLUEDK,
            "loop":BLUEDK,"done":BLUEDK,"blank":"#fff"}
        h=("<div style='font-family:\"Courier New\",monospace;font-size:12.5px;line-height:1.45;"
           "background:#ffffff;border:1px solid #c8c8c8;padding:14px;border-radius:3px;"
           "max-height:520px;overflow:auto;white-space:pre'>")
        for k,l in log:
            txt = l if l else "&nbsp;"
            weight = "font-weight:700;" if k in ("hdr","done","boot") else ""
            h+=f"<div style='color:{cm.get(k,'#222')};{weight}margin:0'>{txt}</div>"
        st.markdown(h+"</div>",unsafe_allow_html=True)
        st.caption("This output is produced by the platform's underlying Mesa agent engine. The store is updated — open Knowledge store or Metrics.")

elif page=="Metrics":
    topbar("Three-state comparison — Flexible Packaging")
    need=np.array([i['needed']=="Yes" for i in items])
    def s1(i): return {"Documented":"org","Partially documented":"partial"}.get(i['score'],"person")
    def s2(i):
        b=s1(i)
        if i['slot'] in {"D-101","C-101","C-102","C-103","C-104"} and i['form']=="Explicit": return "org"
        if i['itype'] in ("Parameter setting","Procedure/WI"): return "org"
        if b=="org": return "org"
        if i['form']=="Explicit" and b=="person": return "partial"
        return b
    S1=[s1(i) for i in items]; S2=[s2(i) for i in items]; live=done/len(items)
    def org(s): return np.mean([x=="org" for x in s])
    def ratdep(s): return sum((x in ("person","partial")) and n for x,n in zip(s,need))/need.sum()
    rows=[
     ["M1 Participatory capture",f"{org(S1):.1%}",f"{org(S2):.1%}",f"{live:.1%} (this instance)"],
     ["M5a Institutionalisation",f"{org(S1):.1%}",f"{org(S2):.1%}",f"{live:.1%}"],
     ["M5b+ Rationale person-dependency",f"{ratdep(S1):.1%}",f"{ratdep(S2):.1%}",f"{(1-live):.1%}"],
    ]
    st.table(pd.DataFrame(rows,columns=["Metric","S1 Current practice","S2 LSS documentation","S3 Platform (FP, this instance)"]))
    st.caption("S1 and S2 are the fixed reference states from the confirmed FP inventory. S3 reflects this fully-populated instance: "
               "the FP project's knowledge as held by the platform.")
