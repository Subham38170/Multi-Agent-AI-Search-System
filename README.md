# 🤖 Multi-Agent AI Research Assistant

<p align="center">
  <img src="multi_agent_ai_research.png" width="100%">
</p>

<p align="center">

![Python](https://img.shields.io/badge/Python-3.13-blue?style=for-the-badge&logo=python)
![LangGraph](https://img.shields.io/badge/LangGraph-Multi--Agent-green?style=for-the-badge)
![LangChain](https://img.shields.io/badge/LangChain-Framework-success?style=for-the-badge)
![Groq](https://img.shields.io/badge/Groq-LLM-orange?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-Frontend-red?style=for-the-badge&logo=streamlit)

</p>

A **Multi-Agent AI Research Assistant** that automates the complete research workflow using **LangGraph**, **LangChain**, and **Large Language Models**. Instead of relying on a single LLM call, the system orchestrates multiple specialized AI agents that collaboratively search, analyze, generate, review, and refine research reports.

The project is designed with a **modular multi-agent architecture**, making it easy to extend with additional agents, tools, and knowledge sources. It aims to reduce manual research effort while producing structured, context-aware, and high-quality reports.

---

# 📸 Application Preview

<p align="center">
  <img src="demo1.png" width="95%">
</p>
<p align="center">
  <img src="demo2.png" width="95%">
</p>
---

# ✨ Features

- 🔍 Intelligent web search using Tavily Search API
- 📖 Automatic extraction of relevant web content
- ✍️ AI-powered report generation using LLMs
- 🧐 Independent AI Critic Agent for report review
- 📊 Execution time tracking for every AI agent
- 📄 Export reports as **PDF**, **Word**, and **Text**
- 🌐 Interactive Streamlit interface
- 🧠 Modular LangGraph workflow
- ⚡ Fast inference using Groq LLMs
- 🔄 Easily extensible multi-agent architecture

---

# 🤖 Current Multi-Agent Workflow

The current version consists of four collaborating AI agents.

```
                      User Research Query
                               │
                               ▼
                    🔍 Search Agent
             Finds recent & relevant information
                               │
                               ▼
                    📖 Reader Agent
        Extracts and summarizes important content
                               │
                               ▼
                    ✍️ Writer Agent
      Generates a structured research report
                               │
                               ▼
                    🧐 Critic Agent
      Reviews report and provides improvements
                               │
                               ▼
                📄 Final Research Report
```

---

# 🚀 Planned 7-Agent Architecture

The project is currently being expanded into a more advanced **7-Agent Research System** capable of producing significantly higher-quality research reports through collaborative reasoning.

```
                    User Query
                        │
                        ▼
               🎯 Planner Agent
                        │
                        ▼
               🔍 Search Agent
                        │
                        ▼
               📖 Reader Agent
                        │
                        ▼
              🧠 Research Agent
                        │
                        ▼
               ✍️ Writer Agent
                        │
                        ▼
               📚 Citation Agent
                        │
                        ▼
               🧐 Critic Agent
                        │
                        ▼
              📄 Final Research Report
```

Future versions will also include:

- Wikipedia Integration
- arXiv Research Papers
- GitHub Repository Search
- DuckDuckGo Search
- Multi-source Information Fusion
- Automatic Citation Generation
- Hallucination Detection
- Fact Verification
- Research Planning
- Iterative Report Refinement

---

# ⚙️ Technology Stack

| Category | Technologies |
|-----------|--------------|
| Language | Python |
| Multi-Agent Framework | LangGraph |
| LLM Framework | LangChain |
| LLM Provider | Groq API |
| Search Engine | Tavily Search API |
| Web Scraping | BeautifulSoup |
| Frontend | Streamlit |
| Document Generation | ReportLab, Python-docx |
| Data Processing | Pandas |
| Environment | Python-dotenv |

---

# 📂 Project Structure

<<<<<<< HEAD
```
multi-agent-ai-research-system/
│
├── agents/
│   ├── search_agent.py
│   ├── reader_agent.py
│   ├── writer_agent.py
│   └── critic_agent.py
│
├── prompts/
│
├── utils/
│
├── images/
│
├── app.py
├── pyproject.toml
├── README.md
└── .env
=======
```text
multi-agent-ai-research-system/
│
├── sample_agent/
│   ├── __init__.py                 # Package initializer
│   ├── main.py                     # Streamlit application entry point
│   ├── agents.py                   # Builds Search, Reader, Writer & Critic agents
│   ├── pipeline.py                 # Multi-agent research workflow
│   ├── tools.py                    # Search, scraping & external tool integrations
│   └── utils.py                    # PDF, Word export & helper utilities
│
├── images/
│   ├── demo.png                    # Application demo
│   ├── home.png                    # Home page screenshot
│   ├── report.png                  # Generated report screenshot
│   └── critic.png                  # Critic feedback screenshot
│
├── .env                            # API keys (not committed)
├── .gitignore
├── LICENSE
├── pyproject.toml                  # Project dependencies & metadata
├── uv.lock                         # Dependency lock file
├── README.md
└── multi_agent_ai_research.png     # Repository banner image
>>>>>>> bbb8992 (Updated Readme.MD)
```

---

# 🛠️ Installation

Clone the repository

```bash
git clone https://github.com/your-username/multi-agent-ai-research-system.git
```

Move into the project

```bash
cd multi-agent-ai-research-system
```

Install dependencies

```bash
uv sync
```

Create a `.env` file

```env
GROQ_API_KEY=your_groq_api_key

TAVILY_API_KEY=your_tavily_api_key
```

Run the application

```bash
streamlit run app.py
```

---



# 🎯 Key Highlights

- Multi-Agent AI System using LangGraph
- Modular and scalable architecture
- AI-powered report generation
- Independent Critic Agent
- Real-time execution monitoring
- Export reports in multiple formats
- Easy integration of additional AI agents
- Designed for future autonomous research systems

---

# 🔮 Future Roadmap

### Multi-Agent Expansion

- ✅ Expand from **4 AI Agents** to **7 Specialized Agents**
- Planner Agent
- Citation Agent
- Research Agent
- Fact Checker Agent

### Tool Calling

Integrate multiple knowledge sources

- Wikipedia API
- arXiv API
- GitHub API
- DuckDuckGo Search
- Scientific Paper Search
- News Search
- Academic Search APIs

### Advanced AI Features

- Multi-LLM Support
- Automatic Citation Generation
- Hallucination Detection
- Source Reliability Scoring
- Multi-step Reasoning
- Reflection-based Report Refinement
- Memory-based Agent Collaboration
- Interactive Research Chat

---

# 🌟 Why This Project?

Traditional AI chatbots rely on a **single LLM call**, often producing incomplete or hallucinated responses.

This project adopts a **Multi-Agent AI architecture**, where specialized agents collaborate to:

- Plan the research process
- Gather information from multiple trusted sources
- Extract relevant knowledge
- Generate structured reports
- Critically review and refine the output

This collaborative workflow significantly improves the quality, reliability, and scalability of AI-generated research.

---

# 📜 License

This project is intended for educational, research, and demonstration purposes.

---

<p align="center">

⭐ If you found this project useful, consider giving it a star!

</p>