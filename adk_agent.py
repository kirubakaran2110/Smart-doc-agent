# agents/adk_agent.py
# Base Agent class for simple state + tools invocation

class Agent:
    def __init__(self, name: str):
        self.name = name
        self.memory = {}

    def call_tool(self, tool_fn, *args, **kwargs):
        """Call a tool function provided by orchestrator."""
        return tool_fn(*args, **kwargs)

    def run(self, *args, **kwargs):
        raise NotImplementedError("Agent.run must be implemented by subclasses")
