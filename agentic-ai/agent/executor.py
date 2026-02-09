import ollama
from config.settings import MODEL_NAME
from agent.tools import read_file, write_file, search_file
from agent.prompts import response_prompt
from agent.memory import memory_to_text


def execute_action(decision: str, user_input: str) -> str:

    if decision.startswith("ACTION:READ_FILE"):
        filename = decision.split(":", 2)[2]
        return read_file(filename)

    elif decision.startswith("ACTION:WRITE_FILE"):
        parts = decision.split(":", 3)
        filename = parts[2]
        content = parts[3]
        return write_file(filename, content)

    elif decision.startswith("ACTION:SEARCH_FILE"):
        parts = decision.split(":", 3)
        filename = parts[2]
        keyword = parts[3]
        return search_file(filename, keyword)

    else:
        memory_text = memory_to_text()

        response = ollama.chat(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": response_prompt(user_input, memory_text)},
                {"role": "user", "content": user_input}
            ]
        )

        return response["message"]["content"]
