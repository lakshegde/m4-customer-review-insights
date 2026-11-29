"""Gradio UI for the M4 Customer Review Insights Pipeline."""

import argparse
from pathlib import Path

import gradio as gr
import yaml

from m4_reviews.pipeline import analyze_review, build_llm


def build_gradio_app(cfg: dict) -> gr.Interface:
    """Create the Gradio Interface for customer review insights."""

    def get_review_insights(product_name: str, product_review: str) -> tuple[str, str, str, str]:
        if not product_name.strip() or not product_review.strip():
            return ("", "", "", "Please provide both a product name and a review.")
        try:
            llm = build_llm(
                model=str(cfg.get("model", "openai/gpt-oss-20b")),
                temperature=float(cfg.get("temperature", 0.0)),
            )
        except EnvironmentError as exc:
            return ("", "", "", f"Configuration error: {exc}")

        res = analyze_review(
            product_name=product_name,
            review_text=product_review,
            llm=llm,
            excel_path=cfg.get("excel_path", "artifacts/review_insights.xlsx"),
            send_email_alerts=bool(cfg.get("send_email_alerts", False)),
        )
        return res.summary, res.sentiment, res.tone, res.draft_response

    return gr.Interface(
        fn=get_review_insights,
        inputs=[
            gr.Textbox(label="Product Name", lines=2),
            gr.Textbox(label="Product Review", lines=5),
        ],
        outputs=[
            gr.Textbox(label="Summary"),
            gr.Textbox(label="Sentiment"),
            gr.Textbox(label="Tone"),
            gr.Textbox(label="Draft Response", lines=4),
        ],
        title="AI-Powered Customer Review Insights Pipeline",
        description=(
            "Summarizes reviews, classifies sentiment & tone, logs to Excel, "
            "and drafts tailored replies."
        ),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Launch Customer Review Insights Gradio UI.")
    parser.add_argument("--config", type=Path, default=Path("configs/review_pipeline.yaml"))
    args = parser.parse_args()
    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8")) or {}
    build_gradio_app(cfg).launch()


if __name__ == "__main__":
    main()
