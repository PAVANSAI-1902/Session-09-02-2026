# Ollama Setup Guide

> Quick guide to installing and using Ollama for local AI models

---

## 📋 Table of Contents

- [What is Ollama?](#what-is-ollama)
- [Installation](#installation)
- [Download Models](#download-models)
- [Run Models](#run-models)
- [Useful Commands](#useful-commands)

---

## 🤔 What is Ollama?

Ollama lets you run AI models locally on your computer.

**Benefits:**
- ✅ Run AI models offline
- ✅ Privacy - data stays on your machine
- ✅ Free to use
- ✅ Easy to set up

---

## 💾 Installation

### Download Ollama

Visit:
```
https://ollama.com
```

Download for your operating system:
- Windows
- macOS
- Linux

### Verify Installation

Open terminal and run:

```bash
ollama --version
```

**Expected output:**
```
ollama version 0.x.x
```

---

## 📦 Download Models

### Pull a Model

Download the Llama 3 model:

```bash
ollama pull llama3
```

### Other Popular Models

```bash
# Llama 3.2 (latest)
ollama pull llama3.2

# Mistral
ollama pull mistral

# CodeLlama (for coding)
ollama pull codellama

# Phi-3 (smaller, faster)
ollama pull phi3
```

### List Downloaded Models

```bash
ollama list
```

---

## 🚀 Run Models

### Start Interactive Chat

```bash
ollama run llama3
```

### Chat Example

```
>>> Hello, who are you?
I'm an AI assistant...

>>> /bye
```

### Exit Chat

Type:
```
/bye
```

Or press `Ctrl + D`

---

## 💻 Useful Commands

### Basic Commands

```bash
# Pull/download a model
ollama pull model-name

# Run a model
ollama run model-name

# List installed models
ollama list

# Remove a model
ollama rm model-name

# Show model info
ollama show model-name
```

### Server Commands

```bash
# Start Ollama server
ollama serve

# Check if server is running
curl http://localhost:11434
```

---

## 🎯 Quick Start

Complete setup in 3 steps:

```bash
# 1. Pull model
ollama pull llama3

# 2. Run model
ollama run llama3

# 3. Start chatting!
>>> Hello!
```

---

## 📊 Workflow

```mermaid
graph LR
    A[Install Ollama] -->|ollama pull| B[Download Model]
    B -->|ollama run| C[Run Model]
    C --> D[Chat with AI]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
```

---

## 🔧 Common Issues

### Issue: Command not found

**Solution:** Restart terminal after installation

### Issue: Model download is slow

**Solution:** Large models take time (2-4 GB). Wait for download to complete.

### Issue: Server not running

**Solution:**
```bash
ollama serve
```

---

<div align="center">

**Happy AI Coding! 🤖**

</div>