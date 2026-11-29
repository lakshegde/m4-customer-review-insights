"""Unit tests for M4 Customer Review Insights Pipeline (using FakeListChatModel)."""

import pandas as pd
from langchain_core.language_models.fake_chat_models import FakeListChatModel

from m4_reviews.pipeline import analyze_review
from m4_reviews.prompts import draft_customer_response


def test_draft_customer_response_variants() -> None:
    pos = draft_customer_response("Headphones", "positive")
    neg = draft_customer_response("Headphones", "negative")
    assert "delighted" in pos.lower()
    assert "apologize" in neg.lower()


def test_analyze_review_end_to_end_with_mock_llm(tmp_path) -> None:
    fake_llm = FakeListChatModel(
        responses=[
            "Great battery life, slightly tight fit.",
            "positive",
            "Satisfied",
        ]
    )
    excel_file = tmp_path / "insights.xlsx"
    res = analyze_review(
        product_name="Studio Headphones",
        review_text="Love the battery, ear cups are a bit snug.",
        llm=fake_llm,
        excel_path=excel_file,
        send_email_alerts=False,
    )

    assert res.sentiment == "positive"
    assert res.tone == "Satisfied"
    assert "delighted" in res.draft_response.lower()
    assert excel_file.exists()

    df = pd.read_excel(excel_file)
    assert len(df) == 1
    assert df.loc[0, "Product Name"] == "Studio Headphones"
