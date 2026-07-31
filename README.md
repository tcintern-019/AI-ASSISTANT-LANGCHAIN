# Simple AI Assistant (LangChain)

A beginner-friendly Python assistant that demonstrates core LangChain concepts on Windows.

## Topics Covered

| Topic | Implementation |
|-------|----------------|
| **Chat Models** | `ChatOpenAI` from `langchain-openai` |
| **Prompt Templates** | `ChatPromptTemplate.from_messages()` |
| **Invoking a Model** | `chain.invoke({"user_input": ...})` |
| **Basic LangChain Workflow** | LCEL pipe: `prompt \| chat_model \| output_parser` |

## Prerequisites

- Python 3.10 or newer
- An [OpenAI API key](https://platform.openai.com/api-keys)

## Setup (Windows)

Open **PowerShell** or **Command Prompt** in this folder:

```powershell
# 1. Create a virtual environment
python -m venv venv

# 2. Activate it
.\venv\Scripts\Activate.ps1

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure your API key
copy .env.example .env
# Edit .env and replace the placeholder with your real API key
```

## Run the Assistant

```powershell
python assistant.py
```

Example session:

```
You: What is LangChain?
Assistant: LangChain is a framework for building applications powered by language models...

You: quit
Goodbye!
```

## How It Works

```
User Input  -->  Prompt Template  -->  Chat Model  -->  Output Parser  -->  Response
                   (fills {user_input})   (GPT-4o-mini)    (extracts text)
```

The chain is built once at startup. Each question is passed through the same workflow via `chain.invoke()`.
