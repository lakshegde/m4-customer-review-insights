# M4: AI-Powered Customer Review Insights Pipeline

Modular LangChain + Groq + Jinja2 + Gradio pipeline that summarizes customer reviews, classifies sentiment and emotional tone, persists results to Excel, triggers optional SMTP alerts for negative reviews, and drafts tailored customer responses.

## Why This Project Exists & What You Learn

- **Multi-Stage Prompt Chaining (LCEL)**: Chain independent LLM tasks (`ChatPromptTemplate | ChatGroq | StrOutputParser`) where downstream steps (tone classification, Jinja2 response drafting, SMTP alerting) consume upstream outputs.
- **Structured Persistence & Automation**: Log every analyzed review to an Excel workbook (`openpyxl`) and conditionally trigger email notifications only on `negative` sentiment.
- **Interactive Serving**: Wrap the entire pipeline behind a Gradio `Interface` for live testing.

## Architecture Diagram

```mermaid
flowchart LR
    In["Product Name + Review"] --> Sum["1. Summarization Chain"]
    In --> Sent["2. Sentiment Chain<br/>(positive | negative | neutral)"]
    Sum --> Tone["3. Tone Classification Chain"]
    Sent --> Jinja["4. Jinja2 Response Drafter"]
    Sent -->|"if negative"| Alert["5. SMTP Email Alert (optional)"]
    Sum & Sent & Tone & Jinja --> Excel["6. Excel Workbook<br/>(artifacts/review_insights.xlsx)"]
    Excel --> UI["Gradio UI / CLI Output"]
```

## Setup & Usage

```bash
uv sync
export GROQ_API_KEY="your_groq_key"

# Run via CLI
uv run python scripts/run_review_pipeline.py --config configs/review_pipeline.yaml

# Launch Gradio UI
uv run python scripts/launch_gradio.py --config configs/review_pipeline.yaml

# Lint & tests (uses FakeListChatModel — no API key needed for CI)
make lint
make test
```

## Datasets, Sources & Licences

- **No external dataset required**: The pipeline processes user-provided or sample product review text at runtime (and uses `FakeListChatModel` in unit tests).
