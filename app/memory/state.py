from typing import TypedDict

class AgentState(TypedDict):
    goal: str
    file_path: str
    df: any
    analysis: str
    chart: str
    report: str
    


