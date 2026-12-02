# AI-study-buddy
# 📚 AI Study Buddy

An AI-powered personal tutor built using **LangChain, LangGraph, Groq, and Tavily**. The application helps users learn technical concepts through conversational interactions, internet-powered research, and context-aware responses.

## ✨ Features

- **Conversational AI Tutor:** Ask questions about technical concepts and receive explanations with examples.
- **Internet Search:** Uses Tavily to retrieve relevant information from the web before answering questions.
- **Tool Calling:** Uses LangChain tools to give the AI agent access to external capabilities.
- **Custom System Prompts:** Defines the tutor's behaviour, teaching approach, and interaction style.
- **Short-Term Memory:** Uses LangGraph checkpointing to maintain conversation context across multiple messages.
- **Agentic Workflow:** Allows the AI agent to decide when to invoke external tools to answer user queries.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| LangChain | Agent creation and tool integration |
| LangGraph | Agent execution and checkpoint-based memory |
| Groq | LLM inference |
| Tavily | Web search |
| LangSmith | Agent tracing and observability |
| python-dotenv | Environment variable management |

## 📁 Project Structure

```text
AI-study-buddy/
│
├── studyBuddy.py
├── .env
├── .gitignore
└── venv/
```

## ⚙️ Setup and Installation

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd AI-study-buddy
```

### 2. Create and activate a virtual environment

```bash
py -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install uv
uv pip install langchain langchain-groq langgraph tavily-python python-dotenv langsmith
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key

LANGSMITH_TRACING=true
LANGSMITH_API_KEY=your_langsmith_api_key
LANGSMITH_PROJECT=AI-Study-Buddy
```

Obtain API keys from:

- [Groq Console](https://console.groq.com/)
- [Tavily](https://tavily.com/)
- [LangSmith](https://smith.langchain.com/)

### 5. Run the application

```bash
py studyBuddy.py
```

Type `exit` to end the conversation.

## 🧠 How It Works

1. The user submits a question through the terminal.
2. The LangChain agent receives the message along with its system instructions.
3. The agent determines whether external information is needed.
4. If required, it invokes the Tavily search tool.
5. Search results are returned to the agent for processing.
6. The model generates a response for the user.
7. LangGraph checkpoints preserve conversation state using a thread ID.

## 🔍 Observability

LangSmith is used to trace agent execution and inspect:

- LLM calls and responses.
- Tool invocation and outputs.
- Execution flow between the agent and tools.
- Latency and token usage where available.

## 🚀 Future Enhancements

- Add a dedicated quiz-generation tool.
- Implement interactive mock tests and automated grading.
- Track user performance and identify knowledge gaps.
- Provide adaptive quizzes based on previous mistakes.
- Add persistent conversation history.
- Build a web interface using Streamlit or FastAPI.

---

**Built as a hands-on project to explore LLM applications, tool calling, agentic workflows, and conversational memory.**