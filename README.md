# 🔬 AI Research Assistant
### Multi-Agent Research and Report Generation System

An AI-powered research assistant designed to automate the process of web research, information analysis, fact-checking, and professional report generation.

This project combines Artificial Intelligence, web search, and Python-based application development to help users explore research topics efficiently. It uses a structured AI workflow to transform online information into organized research findings and downloadable reports.

---

## 🚀 Overview

The AI Research Assistant simplifies the research process by combining web search with multiple AI-powered processing stages.

Instead of manually searching different websites, collecting information, and organizing findings, users can enter a research topic and let the system perform the workflow automatically.

The application gathers information from online sources, processes it through AI-based analysis, checks claims against the collected research, and generates a structured research report.

---

## ✨ Key Features

- 🔎 **Automated Web Research** – Retrieves relevant information from online sources using Tavily.
- 🧠 **AI-Powered Research** – Processes collected information to extract important findings.
- 📊 **Intelligent Analysis** – Identifies patterns, key insights, and relevant information.
- ✅ **Fact-Checking Stage** – Examines research analysis for unsupported claims and inconsistencies.
- 📝 **Automated Report Generation** – Creates structured research reports from processed information.
- 📄 **PDF Export** – Generates downloadable research reports in PDF format.
- 🌐 **Interactive Web Interface** – Provides a user-friendly interface built with Streamlit.
- ⚙️ **Sequential AI Workflow** – Organizes research, analysis, verification, and report writing into separate processing stages.

---

## 🏗️ System Workflow

```mermaid
flowchart TD
    A[User Enters Research Topic] --> B[Tavily Web Search]
    B --> C[Research Agent]
    C --> D[Analysis Agent]
    D --> E[Fact Checker]
    E --> F[Report Writer]
    F --> G[Final Research Report]
    G --> H[Streamlit Interface]
    G --> I[PDF Report Generation]
    I --> J[Download PDF]
```

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core application development |
| Streamlit | Interactive web application interface |
| Google Gemini | AI-powered research and analysis |
| LangChain | LLM integration and prompt-based workflows |
| Tavily API | Web research and information retrieval |
| ReportLab | PDF report generation |
| Python-dotenv | Secure environment variable management |
| Git & GitHub | Version control and project hosting |

---

## 📂 Project Structure

```text
AI-Research-Assistant/
│
├── app.py                  # Streamlit application interface
├── ai_main.py              # AI application entry or orchestration module
├── agents.py               # AI research, analysis, checking and writing functions
├── research.py              # Web search and research collection
├── report_generator.py      # PDF report generation
├── requirements.txt         # Project dependencies
├── .gitignore              # Excluded files and sensitive data
├── .env                    # API credentials (not committed)
└── README.md               # Project documentation
```

---

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.12
- Google Gemini API key
- Tavily API key
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/MUHAMMAD-AYAAN-HUSSAIN-SIDDIQUI/Ai-research-assistant.git
```

### 2. Navigate to the Project Directory

```bash
cd Ai-research-assistant
```

### 3. Install Dependencies

```bash
py -3.12 -m pip install -r requirements.txt
```

### 4. Configure API Keys

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_google_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Replace the placeholders with your own API credentials.

**Security Note:** Never commit your `.env` file or expose API credentials publicly.

### 5. Run the Application

```bash
py -3.12 -m streamlit run app.py
```

Streamlit will provide a local URL in the terminal. Open it in your browser to use the application.

---

## 📖 How to Use

1. Launch the application.
2. Enter a research topic in the input field.
3. Click the **Start Research** button.
4. Wait for the research and AI processing stages to complete.
5. Review the research findings, analysis, and fact-checking output.
6. Read the final generated research report.
7. Download the report as a PDF for offline use.

---

## 🎯 Project Objectives

- Automate the initial stages of research and information gathering.
- Demonstrate practical integration of Large Language Models with Python.
- Organize AI processing into specialized workflow stages.
- Reduce the manual effort required to compile research information.
- Generate structured and readable research reports.
- Explore the capabilities and limitations of AI-generated research.

---

## ⚠️ Limitations

- AI-generated content may contain inaccuracies or hallucinations.
- Fact-checking is based on the research material supplied to the system and is not equivalent to independent verification.
- Web search results may vary depending on the topic and available online sources.
- The current workflow executes processing stages sequentially rather than using fully autonomous AI agents.
- The quality of the
