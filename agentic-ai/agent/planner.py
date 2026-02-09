import ollama
from config.settings import MODEL_NAME
from agent.prompts import decision_prompt
from agent.memory import memory_to_text


def decide_action(user_input: str) -> str:
    memory_text = memory_to_text()

    prompt = decision_prompt(user_input, memory_text)

    response = ollama.chat(
        model=MODEL_NAME,
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"].strip()
