"""End-to-end LangChain LCEL Customer Review Insights pipeline."""

import os
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from langchain_core.output_parsers import StrOutputParser
from langchain_groq import ChatGroq

from .alerts import send_negative_review_alert
from .prompts import (
    SENTIMENT_PROMPT,
    SUMMARIZATION_PROMPT,
    TONE_PROMPT,
    draft_customer_response,
)
from .storage import save_review_insight


@dataclass
class ReviewInsight:
    """Structured output of the customer review pipeline."""

    product_name: str
    summary: str
    sentiment: str
    tone: str
    draft_response: str
    alert_sent: bool
    excel_path: Path | None = None


def build_llm(model: str = "openai/gpt-oss-20b", temperature: float = 0.0) -> ChatGroq:
    """Instantiate ChatGroq (requires GROQ_API_KEY in environment)."""
    if not os.environ.get("GROQ_API_KEY"):
        raise EnvironmentError("GROQ_API_KEY environment variable is not set.")
    return ChatGroq(model=model, temperature=temperature)


def analyze_review(
    product_name: str,
    review_text: str,
    llm: Any,
    excel_path: str | Path | None = "artifacts/review_insights.xlsx",
    send_email_alerts: bool = False,
) -> ReviewInsight:
    """Run Summarization -> Sentiment -> Tone -> Draft Response -> Storage/Alerts."""
    parser = StrOutputParser()
    summary = (SUMMARIZATION_PROMPT | llm | parser).invoke(
        {"product_name": product_name, "review_text": review_text}
    ).strip()
    sentiment = (
        (SENTIMENT_PROMPT | llm | parser).invoke({"review_text": review_text}).strip().lower()
    )
    tone = (TONE_PROMPT | llm | parser).invoke({"summary": summary}).strip()
    draft = draft_customer_response(product_name, sentiment)

    saved_path = None
    if excel_path is not None:
        saved_path = save_review_insight(
            excel_path=excel_path,
            product_name=product_name,
            review_text=review_text,
            summary=summary,
            sentiment=sentiment,
            tone=tone,
            draft_response=draft,
        )

    alert_sent = False
    if send_email_alerts:
        alert_sent = send_negative_review_alert(
            product_name=product_name,
            review_text=review_text,
            summary=summary,
            sentiment=sentiment,
            tone=tone,
        )

    return ReviewInsight(
        product_name=product_name,
        summary=summary,
        sentiment=sentiment,
        tone=tone,
        draft_response=draft,
        alert_sent=alert_sent,
        excel_path=saved_path,
    )
