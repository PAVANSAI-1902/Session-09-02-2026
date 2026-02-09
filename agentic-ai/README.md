# Agentic AI

A lightweight, modular AI agent framework powered by Ollama that enables autonomous decision-making, memory retention, and file operations. Built with Python, this agent can understand user requests, plan actions, execute tool-based tasks, and maintain conversational context across sessions.

## 🌟 Features

- **🧠 Intelligent Planning**: Uses LLM-based decision making to determine the best action for user requests
- **💾 Persistent Memory**: Maintains conversation history across sessions with JSON-based storage
- **🛠️ File Tools**: Built-in support for file operations (read, write, search)
- **🔄 Modular Architecture**: Clean separation between planner, executor, memory, and tools
- **🚀 Ollama Integration**: Leverages local LLMs for privacy-focused AI interactions
- **📝 Extensible Design**: Easy to add new tools and capabilities

## 🏗️ Architecture

The project follows a modular agent-based architecture:

```
┌─────────────┐
│  User Input │
└──────┬──────┘
       │
       ▼
┌─────────────┐      ┌──────────┐
│   Planner   │◄─────┤  Memory  │
└──────┬──────┘      └──────────┘
       │
       ▼
┌─────────────┐      ┌──────────┐
│  Executor   │◄─────┤   Tools  │
└──────┬──────┘      └──────────┘
       │
       ▼
┌─────────────┐
│   Response  │
└─────────────┘
```

### Core Components

- **Agent**: Main orchestrator that coordinates the planning and execution cycle
- **Planner**: Analyzes user input and decides which action to take
- **Executor**: Executes the planned action using appropriate tools
- **Memory**: Manages conversation history with configurable retention limits
- **Tools**: Provides file manipulation capabilities (read, write, search)

## 📋 Prerequisites

- Python 3.8 or higher
- [Ollama](https://ollama.ai/) installed and running
- A compatible LLM model (default: `llama3.2:3b`)

## 🚀 Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd agentic-ai
   ```

2. **Install Ollama** (if not already installed)
   - Visit [https://ollama.ai/](https://ollama.ai/)
   - Follow installation instructions for your OS

3. **Pull the required model**

   ```bash
   ollama pull llama3.2:3b
   # or
   ollama pull qwen2.5:7b
   ```

4. **Set up Python environment** (optional but recommended)

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

5. **Install dependencies**
   ```bash
   pip install ollama
   ```

## 🎮 Usage

### Running the Agent

**Option 1: Using the script**

```bash
python scripts/run_agent.py
```

**Option 2: Direct execution**

```python
from agent.agent import run_agent

response = run_agent("What can you help me with?")
print(response)
```

### Interactive Mode

Start a conversation with the agent:

```bash
python scripts/run_agent.py
```

Example interactions:

```
You: write file notes.txt Hello, this is a test file
Agent: Created and wrote to notes.txt

You: read file notes.txt
Agent: Hello, this is a test file

You: search file notes.txt test
Agent: Hello, this is a test file

You: What did I just write?
Agent: You wrote "Hello, this is a test file" to notes.txt
```

## 🛠️ Configuration

### Change the LLM Model

Edit `config/constants.py`:

```python
DEFAULT_MODEL = "qwen2.5:7b"  # or any Ollama model
```

Or set an environment variable:

```bash
export MODEL="qwen2.5:7b"  # Linux/Mac
set MODEL=qwen2.5:7b       # Windows
```

### Adjust Memory Retention

Modify the maximum number of stored conversations in `config/constants.py`:

```python
MAX_MEMORY_ITEMS = 20  # Keep last 20 exchanges
```

## 📁 Project Structure

```
agentic-ai/
├── agent/                 # Core agent logic
│   ├── agent.py          # Main agent orchestrator
│   ├── planner.py        # Decision-making logic
│   ├── executor.py       # Action execution
│   ├── memory.py         # Conversation memory
│   ├── tools.py          # File operation tools
│   └── prompts.py        # LLM prompt templates
├── config/               # Configuration
│   ├── constants.py      # Global constants
│   ├── settings.py       # Path and model settings
│   └── logging_config.py # Logging configuration
├── data/                 # Runtime data
│   ├── memory/           # Stored conversations
│   ├── outputs/          # Generated files
│   ├── logs/             # Application logs
│   └── cache/            # Temporary cache
├── scripts/              # Entry points
│   ├── run_agent.py      # Interactive CLI
│   └── cli.py            # Command-line interface
├── tests/                # Unit tests
└── docs/                 # Documentation
```

## 🧪 Available Commands

The agent recognizes the following action patterns:

| Command        | Syntax                             | Example                             |
| -------------- | ---------------------------------- | ----------------------------------- |
| Write to file  | `write file <filename> <content>`  | `write file todo.txt Buy groceries` |
| Read from file | `read file <filename>`             | `read file todo.txt`                |
| Search in file | `search file <filename> <keyword>` | `search file todo.txt groceries`    |
| General chat   | Any other input                    | `What's the weather like?`          |

## 🔧 Extending the Agent

### Adding a New Tool

1. Define the tool function in `agent/tools.py`:

```python
def new_tool(param: str) -> str:
    # Your implementation
    return result
```

2. Add detection logic in `agent/executor.py`:

```python
elif decision.startswith("ACTION:NEW_TOOL"):
    param = decision.split(":", 2)[2]
    return new_tool(param)
```

3. Update the planner prompt in `agent/prompts.py`:

```python
If user says "use new tool <param>":
ACTION:NEW_TOOL:<param>
```

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- [Ollama](https://ollama.ai/) for providing excellent local LLM infrastructure
- The open-source AI community for inspiration and best practices

## 📧 Contact

For questions or feedback, please open an issue in the repository.

## 🗺️ Roadmap

- [ ] Add more tool integrations (web search, API calls, etc.)
- [ ] Implement multi-agent collaboration
- [ ] Add vector database for semantic memory
- [ ] Create web UI interface
- [ ] Add support for function calling
- [ ] Implement streaming responses
- [ ] Add conversation export/import

---

**Built with ❤️ using Python and Ollama**
