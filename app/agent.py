from langgraph.graph import StateGraph, END
from app.llm import generate
from app.tools.data_tool import load_data, clean_data
from app.tools.analysis_tool import analyze
from app.tools.visualization_tool import create_chart
from app.tools.report_tool import generate_report
from app.memory.state import AgentState

# Step 1: Understand goal
def understand(state):
    prompt = f"Break this task into steps: {state['goal']}"
    return {"analysis": generate(prompt)}

# Step 2: Load data
def load(state):
    df = load_data(state["file_path"])
    return {"df": df}

# Step 3: Clean
def clean(state):
    df = clean_data(state["df"])
    return {"df": df}

# Step 4: Analyze
def analyze_step(state):
    result = analyze(state["df"])
    return {"analysis": result}

# Step 5: Visualize
def visualize(state):
    chart = create_chart(state["df"])
    return {"chart": chart}

# Step 6: Report
def report(state):
    report_path = generate_report(state["analysis"])
    return {"report": report_path}

# Build graph
graph = StateGraph(AgentState)

graph.add_node("understand", understand)
graph.add_node("load", load)
graph.add_node("clean", clean)
graph.add_node("analyze", analyze_step)
graph.add_node("visualize", visualize)
graph.add_node("report", report)

graph.set_entry_point("understand")

graph.add_edge("understand", "load")
graph.add_edge("load", "clean")
graph.add_edge("clean", "analyze")
graph.add_edge("analyze", "visualize")
graph.add_edge("visualize", "report")
graph.add_edge("report", END)

agent = graph.compile()