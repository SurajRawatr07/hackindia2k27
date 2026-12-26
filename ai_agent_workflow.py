
from langgraph.graph import StateGraph, END
from typing import TypedDict

# Define agent state
class AgentState(TypedDict):
    task: str
    research: str
    result: str

# Research Agent
def research_agent(state: AgentState):
    print("Research Agent is working...")
    return {
        "research": f"Research completed for: {state['task']}"
    }

# Analysis Agent
def analysis_agent(state: AgentState):
    print("Analysis Agent is working...")
    return {
        "result": f"Analysis based on: {state['research']}"
    }

# Create workflow
workflow = StateGraph(AgentState)

workflow.add_node("research", research_agent)
workflow.add_node("analysis", analysis_agent)

workflow.set_entry_point("research")
workflow.add_edge("research", "analysis")
workflow.add_edge("analysis", END)

# Compile AI agent workflow
agent = workflow.compile()

# Execute workflow
response = agent.invoke({
    "task": "Analyze hackathon project performance",
    "research": "",
    "result": ""
})

print("\nAI AGENT RESULT")
print(response["result"])
