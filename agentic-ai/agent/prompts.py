def decision_prompt(user_input, memory_text):
    return f"""
You are an AI agent with memory and file tools.

STRICT RULES:
- Never modify filename.
- Use exact filename from user.
- No extra text.

Memory:
{memory_text}

If user says "write file <filename> <content>":
ACTION:WRITE_FILE:<filename>:<content>

If user says "read file <filename>":
ACTION:READ_FILE:<filename>

If user says "search file <filename> <keyword>":
ACTION:SEARCH_FILE:<filename>:<keyword>

Else:
ACTION:LLM

User: {user_input}
"""


def response_prompt(user_input, memory_text):
    return f"""
You are a helpful assistant.

Memory:
{memory_text}

User: {user_input}
"""
