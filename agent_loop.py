from agent_project import run_agent

if __name__ == "__main__":
    goal = "What were total sales in March, and what is 12% of that?"
    state = run_agent(goal, mode="sales")
    print("\nFinal status:", state["status"])
