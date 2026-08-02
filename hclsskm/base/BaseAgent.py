"""Base class for all HCLSS-KM agents."""
from mesa import Agent

class BaseAgent(Agent):
    def __init__(self, model, name, kind):
        super().__init__(model)
        self.name = name
        self.kind = kind
    def log(self, action, detail=""):
        self.model.trace.append((self.name, action, detail))
    def send(self, to_agent, performative, content):
        """Record a real agent-to-agent message (sender -> receiver), the unit
        the message-capture renders as a sequence-diagram arrow, in the manner
        of a multi-agent platform's message sniffer."""
        self.model.messages.append({
            "n": len(self.model.messages),
            "from": self.name,
            "to": to_agent,
            "performative": performative,   # REQUEST / INFORM / CAPTURE / ROUTE
            "content": content,
        })
        return True
