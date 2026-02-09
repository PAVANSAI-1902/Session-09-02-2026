from agent.agent import run_agent
import sys

if len(sys.argv) < 2:
    print("Usage: python -m scripts.cli \"your query\"")
else:
    query = " ".join(sys.argv[1:])
    print(run_agent(query))
