from app.agent import agent

if __name__ == "__main__":
    state = {
        "goal": "Analyze sales dataset and generate insights",
        "file_path": "data/sales.csv"
    }

    result = agent.invoke(state)

    print("\n✅ FINAL OUTPUT:")
    print(result)