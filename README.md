# LangGraph Research Agent

A simple AI-powered research report generator built with Streamlit and LangGraph.

## What this project does

- Takes a research topic from the user.
- Uses a LangGraph workflow to:
  1. Plan research
  2. Perform a web search
  3. Generate a research report
  4. Write an article
  5. Evaluate the article quality
  6. Optionally rewrite if the score is low
- Produces a downloadable PDF report.

## Key features

- Streamlit web UI for user input and output display.
- Search integration via Tavily.
- LLM generation using Groq Chat (`langchain_groq`).
- Graph-based workflow built with `langgraph`.
- PDF export via ReportLab.

## Project structure

- `app.py` - Streamlit app entrypoint.
- `main.py` - Example runtime script to invoke the graph.
- `graph/builder.py` - Workflow definition and graph compilation.
- `graph/router.py` - Conditional routing logic for rewrite decision.
- `nodes/` - Node implementations for each graph step:
  - `planner.py`
  - `research.py`
  - `writer.py`
  - `evaluator.py`
  - `rewrite.py`
- `tools/` - Utility helpers:
  - `llm.py` - LLM client setup
  - `search.py` - Web search helper
  - `pdf_generator.py` - PDF generation helper
- `.gitignore` - Files excluded from git.

## Requirements

The project uses these libraries:

- `streamlit`
- `langchain_groq`
- `langgraph`
- `tavily-python`
- `reportlab`
- `python-dotenv`

## Setup

1. Create a virtual environment and activate it:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install streamlit langchain-groq langgraph tavily-python reportlab python-dotenv
```

3. Create a `.env` file in the project root with:

```text
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

4. Run the Streamlit app:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

## How to use

1. Open the Streamlit app in your browser.
2. Enter a topic in the sidebar.
3. Click `Generate Report`.
4. View the generated research report, article, and quality score.
5. Download the PDF report.

## Notes

- The app stores recent topics in `st.session_state` for the current browser session.
- The PDF output file is generated as `report.pdf` in the project folder.
- `.env` is excluded from git to keep API keys private.

## Troubleshooting

- If the app fails during generation, check your API keys in `.env`.
- Make sure the required packages are installed in the active virtual environment.
- If the graph output is incomplete, the app will show an error message.

## License

This repository does not include a license file by default. Add one if you want to publish or share it publicly.
