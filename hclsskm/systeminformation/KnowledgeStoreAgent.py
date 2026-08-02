"""KnowledgeStoreAgent: the system-information provider for the FP project.

Holds the organisational knowledge store. Seeded from FPProjectData (the forty
flexible packaging items) and updated as agents capture and route them. Mirrors
the MAS SystemInformationProviderAgent and its database.
"""
import sqlite3, datetime
from hclsskm.base.BaseAgent import BaseAgent
from hclsskm.systeminformation.FPProjectData import FP_ITEMS

class KnowledgeStoreAgent(BaseAgent):
    def __init__(self, model, db_path=":memory:"):
        super().__init__(model, "KnowledgeStoreAgent", "module")
        self.con = sqlite3.connect(db_path)
        self.con.execute("""CREATE TABLE IF NOT EXISTS knowledge(
            item_id TEXT, phase TEXT, slot TEXT, itype TEXT,
            rationale_captured INTEGER, holder_role TEXT, modality TEXT, ts TEXT)""")
        self.con.commit()
        self.expected = len(FP_ITEMS)   # the FP project holds forty items

    def write(self, item, modality):
        self.con.execute("INSERT INTO knowledge VALUES(?,?,?,?,?,?,?,?)",
            (item["id"], item["phase"], item["slot"], item["itype"], 1,
             item["role"], modality, datetime.datetime.now().isoformat()))
        self.con.commit()
