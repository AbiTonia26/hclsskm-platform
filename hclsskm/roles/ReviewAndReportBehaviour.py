"""ReviewAndReportBehaviour: review captured records and report the knowledge state (flexible packaging project)."""
from hclsskm.base.BaseBehaviour import BaseBehaviour

class ReviewAndReportBehaviour(BaseBehaviour):
    def action(self, item):
        self.agent.log("generates item", f"{item['id']} ({item['itype']}) - {item['desc'][:50]}")
        return item
