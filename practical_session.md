# 🤖 Agentic AI Practical Guide

> Complete hands-on guide with GitHub setup and agent tasks

---

## 📋 Table of Contents

- [Part 1: GitHub & Git Setup](#part-1-github--git-setup)
- [Part 2: Ollama Setup](#part-2-ollama-setup)
- [Agent Tasks](#agent-tasks)
- [Demonstration Checklist](#demonstration-checklist)

---

## 🌐 Part 1: GitHub & Git Setup

### Setup Flow

```mermaid
graph LR
    A[Create GitHub Account] --> B[Create Repository]
    B --> C[Install Git]
    C --> D[Clone Repository]
    D --> E[Add Files]
    E --> F[Commit Changes]
    F --> G[Push to GitHub]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style E fill:#50E3C2,stroke:#3AB89F,stroke-width:3px,color:#000
    style F fill:#BD10E0,stroke:#8B0AA8,stroke-width:3px,color:#fff
    style G fill:#B8E986,stroke:#93BA6A,stroke-width:3px,color:#000
```

### Commands

```bash
# Check Git installation
git --version

# Clone repository
git clone <repo-url>

# Navigate to folder
cd basic-agent

# Stage files
git add .

# Commit changes
git commit -m "initial commit"

# Push to GitHub
git push
```

---

## 🦙 Part 2: Ollama Setup

### Setup Flow

```mermaid
graph TD
    A[Install Ollama] --> B[Pull Model]
    B --> C[Test Model]
    C --> D[Install Python Package]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
```

### Commands

```bash
# Pull model
ollama pull llama3.2:3b

# Test model
ollama run llama3.2:3b

# Install Python package
pip install ollama
```

---

## 🎯 Agent Tasks

### Task 1: Personal Info Memory Agent

```mermaid
graph LR
    A[User Input] --> B{Command Type?}
    B -->|my name is| C[Store Name]
    B -->|what is my name| D[Read Name]
    B -->|remember| E[Store Info]
    C --> F[Save to memory.json]
    D --> G[Load from memory.json]
    E --> F
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style E fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style F fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style G fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
```

**Key Points:**
- `memory.json`
- Detect "my name is"
- Detect "what is my name"
- Detect "remember"
- File read/write operations

---

### Task 2: Text Logger Agent

```mermaid
graph LR
    A[User Input] --> B{Command Type?}
    B -->|log| C[Append Text]
    B -->|show logs| D[Read File]
    C --> E[Write to logs.txt]
    D --> F[Display logs.txt]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style E fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style F fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
```

**Key Points:**
- `logs.txt`
- Detect "log "
- Detect "show logs"
- Append mode `"a"`
- Text file operations

---

### Task 3: Chat + Memory Agent

```mermaid
graph TD
    A[User Message] --> B[Add to Memory]
    B --> C[Agent Response]
    C --> D[Add to Memory]
    D --> E{Memory Full?}
    E -->|Yes| F[Limit Size]
    E -->|No| G[Continue]
    F --> G
    G --> H[Pass to Ollama]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style E fill:#50E3C2,stroke:#3AB89F,stroke-width:3px,color:#000
    style F fill:#BD10E0,stroke:#8B0AA8,stroke-width:3px,color:#fff
    style G fill:#B8E986,stroke:#93BA6A,stroke-width:3px,color:#000
    style H fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
```

**Key Points:**
- Store last messages
- List or JSON format
- Pass memory to Ollama prompt
- User + agent messages
- Limit memory size

---

### Task 4: Reminder Agent

```mermaid
graph LR
    A[User Input] --> B{Command Type?}
    B -->|add reminder| C[Append Reminder]
    B -->|show reminders| D[Read File]
    C --> E[Write to reminders.txt]
    D --> F[Display reminders.txt]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style E fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style F fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
```

**Key Points:**
- `reminders.txt`
- Detect "add reminder"
- Append reminder text
- Detect "show reminders"
- Read file contents

---

### Task 5: File Search Agent

```mermaid
graph TD
    A[User Input] --> B{Command Type?}
    B -->|read file| C[Read Entire File]
    B -->|search file| D[Search Keyword]
    C --> E[Display Content]
    D --> F[Read Line by Line]
    F --> G[Match Keyword]
    G --> H[Display Matches]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style E fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style F fill:#50E3C2,stroke:#3AB89F,stroke-width:3px,color:#000
    style G fill:#BD10E0,stroke:#8B0AA8,stroke-width:3px,color:#fff
    style H fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
```

**Key Points:**
- `notes.txt`
- Detect "read file"
- Detect "search file"
- Read line-by-line
- Match using `in`

---

## ✅ Demonstration Checklist

```mermaid
graph TD
    A[GitHub Repo Created] --> B[Repo Cloned Locally]
    B --> C[Code Pushed to GitHub]
    C --> D[Ollama Working]
    D --> E[Agent Running]
    E --> F[Commands Working]
    F --> G[Memory/File Working]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style E fill:#50E3C2,stroke:#3AB89F,stroke-width:3px,color:#000
    style F fill:#BD10E0,stroke:#8B0AA8,stroke-width:3px,color:#fff
    style G fill:#B8E986,stroke:#93BA6A,stroke-width:3px,color:#000
```

### Requirements

- ✅ GitHub repo created
- ✅ Repo cloned locally
- ✅ Code pushed to GitHub
- ✅ Ollama working
- ✅ Agent running
- ✅ Commands working
- ✅ Memory/File working

---

## 📊 Tasks Overview

| Task | File | Operations | Key Features |
|------|------|------------|--------------|
| **Task 1** | `memory.json` | Read/Write | Personal info storage |
| **Task 2** | `logs.txt` | Append/Read | Text logging |
| **Task 3** | Memory list | Store/Retrieve | Conversation context |
| **Task 4** | `reminders.txt` | Append/Read | Reminder management |
| **Task 5** | `notes.txt` | Read/Search | File search operations |

---

## 🔄 Complete Workflow

```mermaid
graph TD
    A[Setup GitHub] --> B[Setup Ollama]
    B --> C[Task 1: Memory Agent]
    C --> D[Task 2: Logger Agent]
    D --> E[Task 3: Chat Agent]
    E --> F[Task 4: Reminder Agent]
    F --> G[Task 5: Search Agent]
    G --> H[Push to GitHub]
    H --> I[Demonstrate]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style E fill:#50E3C2,stroke:#3AB89F,stroke-width:3px,color:#000
    style F fill:#BD10E0,stroke:#8B0AA8,stroke-width:3px,color:#fff
    style G fill:#B8E986,stroke:#93BA6A,stroke-width:3px,color:#000
    style H fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style I fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
```

---

<div align="center">

**Build Your Agentic AI System! 🚀**

</div>