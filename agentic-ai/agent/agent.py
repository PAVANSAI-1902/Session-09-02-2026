from agent.planner import decide_action
from agent.executor import execute_action
from agent.memory import add_memory


def run_agent(user_input: str) -> str:
    decision = decide_action(user_input)

    print("[DEBUG]", decision)

    result = execute_action(decision, user_input)
    add_memory(user_input, result)
    return result
