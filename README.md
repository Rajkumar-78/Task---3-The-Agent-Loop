# Week 8 Day 1 - Task 1: The Agent Loop

Run:
```bash
python agent_loop.py
```

The solution prints Thought, Action, and Observation for each iteration. It tests the March sales task and returns:
- March sales: 482000
- 12% of sales: 57840
- Final status: completed

It also contains an impossible-goal mode that repeats a mock search until the 15-iteration limit is reached. The included mock LLM makes the assignment runnable without an API key. Replace `MockLLM.respond()` with an actual LLM API integration for a live agent.
