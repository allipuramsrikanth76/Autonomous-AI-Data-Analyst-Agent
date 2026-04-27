import streamlit as st
import sys
import os

# Fix module path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.agent import agent

st.title("🤖 AI Data Analyst Agent")

uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

if uploaded_file:
    os.makedirs("data", exist_ok=True)

    file_path = "data/input.csv"

    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())

    if st.button("Run AI Agent"):
        result = agent.invoke({
            "goal": "Analyze dataset and generate report",
            "file_path": file_path
        })

        st.success("✅ Done!")

        # Show report
        st.subheader("📊 Report")
        with open(result["report"], "r") as f:
            st.text(f.read())

        # Show chart
        st.subheader("📉 Chart")
        st.image(result["chart"])