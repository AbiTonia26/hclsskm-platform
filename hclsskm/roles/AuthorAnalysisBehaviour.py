"""AuthorAnalysisBehaviour: author an analytical artefact with its rationale (flexible packaging project)."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class AuthorAnalysisBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("generates item", f"{item['id']} ({item['itype']}) - {item['desc'][:50]}")
        return item
