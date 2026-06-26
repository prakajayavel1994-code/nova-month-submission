# 🚀 AWS Builders Skill Sprint – April 2026 Challenges

## 👨‍💻 Submitted By
**Prakash J**

This repository contains my solutions for the **AWS Builders Skill Sprint – April 2026** challenges.

Although the workshop introduced the concepts, I further explored the documentation, experimented with different approaches, and completed the challenges independently.

---

# 📌 Challenges Completed

## ✅ Challenge 1 – Meet Your First Agent

### Objective
Create a basic AI agent using the Strands SDK.

### What I Implemented
- Created a simple conversational AI agent
- Connected the agent with a local LLM (TinyLlama using Ollama)
- Successfully executed prompts and received responses

**Concepts Learned**
- Strands Agent
- Local LLM
- Prompt execution

---

## ✅ Challenge 2 – Agent with Custom Tools

### Objective
Extend the AI agent with tools.

### Tools Implemented
- Calculator
- Weather Tool
- Age Calculator

The agent automatically chooses the appropriate tool depending on the user's request.

**Concepts Learned**
- Tool Calling
- Function Routing
- Custom Tool Development

---

## ✅ Challenge 3 – Persistent Memory

### Objective
Give the AI agent memory.

### My Implementation

Instead of using AWS Bedrock Memory, I implemented local persistent memory using:

- JSON File Storage
- Python File Handling

The agent stores user information and can recall it in future conversations.

Example:

User:
> My name is Prakash

Later:

User:
> What's my name?

Agent:
> Your name is Prakash.

**Concepts Learned**

- Persistent Storage
- JSON Memory
- Reading & Writing Files

---

## ✅ Challenge 4 – Full Agent

### Objective
Combine all previous concepts.

### Features

- AI Chat
- Calculator
- Weather Tool
- Age Calculator
- Persistent Memory
- Streaming Responses

The agent can answer questions while remembering previous user information.

---

## ✅ Challenge 5 – Innovative AI Agent

### Objective
Build a unique AI assistant.

### My Idea

I built a **Personal AI Memory Assistant**.

### Features

- Answers questions using TinyLlama
- Automatically stores conversation history
- Saves important user information
- Recalls previous conversations
- Maintains memory across sessions using JSON

Example

User:
> My name is Prakash

Later

User:
> Who am I?

Agent:
> You are Prakash.

---

# 🛠 Technologies Used

- Python
- Strands Agents SDK
- Ollama
- TinyLlama
- JSON
- VS Code
- Git
- GitHub

---

# 📂 Project Structure

```
April-2026
│
├── challenge-1-first-agent
├── challenge-2-tools
├── challenge-3-memory
├── challenge-4-full-agent
└── challenge-5-innovate-mcp-chatbot
```

---

# ▶️ How to Run

Clone the repository

```bash
git clone <repository-url>
```

Create virtual environment

```bash
python -m venv venv
```

Activate

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run Ollama

```bash
ollama run tinyllama
```

Run any challenge

```bash
python starter.py
```

---

# 📚 Skills Gained

- AI Agents
- Prompt Engineering
- Tool Calling
- Local LLM Integration
- Persistent Memory
- JSON Storage
- Python Development
- Git & GitHub

---

# 🚀 Future Improvements

- FAISS Vector Memory
- Multi-Agent Architecture
- Voice Interaction
- Web Interface
- MCP Server Integration
- Bedrock Integration

---

Thank you for reviewing my submission.
