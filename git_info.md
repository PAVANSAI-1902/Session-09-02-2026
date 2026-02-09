# Git for Programmers: Complete Guide

> A comprehensive guide to version control with Git for software development projects

---

## 📋 Table of Contents

- [What is Git?](#what-is-git)
- [Installation](#installation)
- [Initial Setup](#initial-setup)
- [Creating Your First Repository](#creating-your-first-repository)
- [Essential Project Files](#essential-project-files)
- [Your First Commit](#your-first-commit)
- [Common Git Commands](#common-git-commands)

---

## 🔍 What is Git?

Git is a **distributed version control system** that helps developers manage and track changes in their codebase.

### Key Features

| Feature | Description |
|---------|-------------|
| 📝 **Code Changes** | Track every modification to your code |
| 📜 **History** | Complete timeline of project evolution |
| 🐛 **Bug Tracking** | Identify when and where bugs were introduced |
| ⏮️ **Rollback** | Revert to previous versions easily |
| 🤝 **Collaboration** | Work seamlessly with team members |

---

## 💾 Installation

### Download Git

Visit the official Git website:

```
https://git-scm.com
```

### Verify Installation

After installation, open your terminal and run:

```bash
git --version
```

**Expected output:**
```
git version 2.x.x
```

---

## ⚙️ Initial Setup

### Configure Your Identity

**Required for first-time setup** — Configure Git with your name and email:

```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
```

### Verify Configuration

```bash
git config --list
```

> **Note:** These credentials will be associated with all your commits.

---

## 🚀 Creating Your First Repository

### Step 1: Navigate to Your Project

```bash
cd path/to/your/project
```

### Step 2: Initialize Git

```bash
git init
```

**What happens:**
- Creates a hidden `.git/` directory
- This directory stores all version control information
- Your project is now a Git repository

### Verify Initialization

```bash
ls -la
```

Look for the `.git/` folder in the output.

---

## 📄 Essential Project Files

Before your first commit, create these three fundamental files:

### 1️⃣ README.md

**Purpose:** Project documentation and overview

```markdown
# Agentic AI

> Local AI agent using Python + Ollama

## 🎯 Overview
Brief description of what your project does.

## 🚀 Quick Start
\```bash
pip install -r requirements.txt
python scripts/run_agent.py
\```

## 📦 Features
- Feature 1
- Feature 2
- Feature 3

## 📝 License
MIT License
```

---

### 2️⃣ .gitignore

**Purpose:** Exclude files and folders from version control

```gitignore
# Python
__pycache__/
*.py[cod]
*$py.class
*.so

# Virtual Environment
venv/
env/
ENV/

# Environment Variables
.env
.env.local

# Data & Logs
data/
logs/
*.log

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Build
dist/
build/
*.egg-info/
```

---

### 3️⃣ requirements.txt

**Purpose:** List all Python dependencies

```txt
# Core Dependencies
ollama>=0.1.0
langchain>=0.1.0
python-dotenv>=1.0.0

# Development Dependencies
pytest>=7.4.0
black>=23.0.0
flake8>=6.0.0
```

**Install dependencies:**
```bash
pip install -r requirements.txt
```

---

## ✅ Your First Commit

### Step 1: Stage All Files

```bash
git add .
```

> **What it does:** Prepares all files for commit

### Step 2: Commit Changes

```bash
git commit -m "Initial project setup"
```

### Step 3: Verify Commit

```bash
git log
```

**Expected output:**
```
commit abc123... (HEAD -> main)
Author: Your Name <your@email.com>
Date:   Sun Feb 8 2026

    Initial project setup
```

---

## 🎯 Common Git Commands

### Basic Workflow

```bash
# Check status
git status

# Stage specific file
git add filename.py

# Stage all changes
git add .

# Commit with message
git commit -m "Your message here"

# View commit history
git log

# View compact history
git log --oneline

# View changes
git diff
```

### Branch Management

```bash
# Create new branch
git branch feature-name

# Switch to branch
git checkout feature-name

# List all branches
git branch -a

# Merge branch
git merge feature-name
```

### Remote Repository

```bash
# Add remote origin
git remote add origin https://github.com/username/repo.git

# Push to remote
git push -u origin main

# Pull from remote
git pull origin main

# Clone repository
git clone https://github.com/username/repo.git
```

---

## 📊 Git Workflow Diagram

```mermaid
graph LR
    A[Working Directory] -->|git add| B[Staging Area]
    B -->|git commit| C[Local Repository]
    C -->|git push| D[Remote Repository]
    D -->|git pull| A
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
```

---

## 📝 Quick Reference Card

| Command | Description |
|---------|-------------|
| `git init` | Initialize repository |
| `git status` | Check working tree status |
| `git add .` | Stage all changes |
| `git commit -m "msg"` | Commit with message |
| `git log` | View commit history |
| `git branch` | List branches |
| `git checkout -b name` | Create & switch branch |
| `git merge name` | Merge branch |
| `git push` | Push to remote |
| `git pull` | Pull from remote |

---

<div align="center">

**Happy Coding! 🚀**

*Made with ❤️ for developers*

</div>