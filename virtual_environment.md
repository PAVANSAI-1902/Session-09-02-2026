# Python Virtual Environment Guide

> Quick guide to creating and managing Python virtual environments

---

## 📋 Table of Contents

- [What is a Virtual Environment?](#what-is-a-virtual-environment)
- [Create Virtual Environment](#create-virtual-environment)
- [Activate Virtual Environment](#activate-virtual-environment)
- [Install Packages](#install-packages)
- [Deactivate](#deactivate)

---

## 🤔 What is a Virtual Environment?

An isolated Python environment for your project that keeps dependencies separate from other projects.

**Benefits:**
- ✅ Isolated dependencies per project
- ✅ No conflicts between projects
- ✅ Easy to share and reproduce

---

## 🛠️ Create Virtual Environment

Navigate to your project folder:

```bash
cd your-project
```

Create virtual environment:

```bash
python -m venv venv
```

---

## ⚡ Activate Virtual Environment

### Windows

**PowerShell:**
```powershell
venv\Scripts\Activate.ps1
```

**Command Prompt:**
```cmd
venv\Scripts\activate.bat
```

**After activation, you'll see:**
```bash
(venv) C:\Users\YourName\project>
```

---

## 📦 Install Packages

Once activated:

```bash
pip install package-name
```

**Example:**
```bash
pip install ollama langchain python-dotenv
```

**Install from requirements.txt:**
```bash
pip install -r requirements.txt
```

**Save dependencies:**
```bash
pip freeze > requirements.txt
```

---

## 🛑 Deactivate

To exit the virtual environment:

```bash
deactivate
```

---

## 📝 Quick Reference

### Windows

```bash
# Create
python -m venv venv

# Activate (PowerShell)
venv\Scripts\Activate.ps1

# Activate (CMD)
venv\Scripts\activate.bat

# Deactivate
deactivate
```

### Package Management

```bash
# Install package
pip install package-name

# Install from file
pip install -r requirements.txt

# Save dependencies
pip freeze > requirements.txt

# List packages
pip list
```

---

## 🔧 Common Issue: PowerShell Execution Policy

**Error:**
```
cannot be loaded because running scripts is disabled
```

**Fix:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

---

## 📊 Workflow

```mermaid
graph LR
    A[Create venv] -->|activate| B[Activate]
    B -->|pip install| C[Install Packages]
    C -->|pip freeze| D[Save requirements.txt]
    D -->|deactivate| E[Deactivate]
    
    style A fill:#FF6B6B,stroke:#CC5555,stroke-width:3px,color:#000
    style B fill:#F5A623,stroke:#C17D11,stroke-width:3px,color:#000
    style C fill:#4A90E2,stroke:#2E5C8A,stroke-width:3px,color:#000
    style D fill:#7ED321,stroke:#5FA319,stroke-width:3px,color:#000
    style E fill:#50E3C2,stroke:#3AB89F,stroke-width:3px,color:#000
```

---

<div align="center">

**Happy Coding! 🐍**

</div>