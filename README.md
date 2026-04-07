# 🤖 QA AI Agent: Automated Test Generation with RAG

This project implements an autonomous QA Agent capable of generating and executing **Playwright** test scripts based on JIRA tickets or plain text requirements.

It leverages **RAG (Retrieval-Augmented Generation)** to ensure the generated code strictly follows the project's **Page Object Model (POM)** architecture.

## 🚀 Tech Stack

* **Language:** Python 3.10+
* **Automation:** Playwright (Sync API)
* **AI Engine:** Ollama (Local LLM) / LangChain
* **Vector DB:** ChromaDB (for Context Retrieval)
* **Pattern:** Page Object Model (POM)

## 📂 Project Structure

```text
├── pages/                  # Page Object Classes
│   ├── _init_.py           # ChatBOT
│   ├── cart_page.py        # Cart logic
│   └── checkout_page.py    # Checkout logic
│   ├── inventory_page.py   # Inventory
│   ├── login_page.py       # Login logic
├── tests/                  # Generated Test Scripts
│   ├── test_KGQA_134.py
│   └── test_KGQA_135.py
├── bot_testing.py          # ChatBOT
├── framework_docs.txt      # Context for the RAG Model
└── README.md
```
## 🛠️ Step-by-Step Project Setup

Follow these technical steps to set up the project environment from scratch.

### Step 1: System Prerequisites
Ensure your machine has the necessary base engines installed before opening your IDE.

* **Python:** Install **Python 3.11** (*Critical: Do not use 3.13 or 3.14 to avoid compatibility issues*).
* **Ollama (AI Runner):** Download and install from [ollama.com](https://ollama.com).
* **AI Models:** Open your system terminal and download the required models:
```text
ollama pull llama3
ollama pull nomic-embed-text
```
### Step 2: Project & Environment Setup
We use the terminal to guarantee a clean environment.
1. Create a folder with the name you want for the project.
2. Open this folder in PyCharm.
3. Open the PyCharm Terminal and run these commands one by one:
```text
python3.11 -m venv venv
source venv/bin/activate
pip install --upgrade pip
pip install langchain langchain-community langchain-ollama langchain-chroma atlassian-python-api chromadb playwright
playwright install
```
### Step 3: The Data Layer
This maps your website's objects so the AI doesn't guess. The most recommended structure is POM (Page Object Model). Under this structure you put all your selectors.
Create pages like:
```text
login_page.py
inventory_page.py
```
### Step 4: The Core Logic (bot.py)
This contains the Jira Connection, One-Shot Prompting, and Self-Healing Logic.
Create the page:
```text
bot.py
```
### Step 5: How to Run It
1. Make sure your Jira Ticket (KGQA-134 or similar) exists and has a description.
2. Run the following command in the PyCharm Terminal:
```text
python bot.py --ticket KGQA-134
```
