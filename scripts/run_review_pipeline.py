"""CLI entrypoint for the M4 Customer Review Insights Pipeline."""

import argparse
from pathlib import Path

import yaml

from m4_reviews.pipeline import analyze_review, build_llm


def main() -> None:
    parser = argparse.ArgumentParser(description="Run Customer Review Insights Pipeline.")
    parser.add_argument("--config", type=Path, default=Path("configs/review_pipeline.yaml"))
    parser.add_argument("--product", type=str, default="Wireless Noise-Canceling Headphones")
    parser.add_argument(
        "--review",
        type=str,
        default=(
            "Battery life is great and sound is crisp, "
            "but the ear cups feel tight after an hour."
        ),
    )
    args = parser.parse_args()

    cfg = yaml.safe_load(args.config.read_text(encoding="utf-8")) or {}
    llm = build_llm(
        model=str(cfg.get("model", "openai/gpt-oss-20b")),
        temperature=float(cfg.get("temperature", 0.0)),
    )
    result = analyze_review(
        product_name=args.product,
        review_text=args.review,
        llm=llm,
        excel_path=cfg.get("excel_path", "artifacts/review_insights.xlsx"),
        send_email_alerts=bool(cfg.get("send_email_alerts", False)),
    )
    print(f"Summary:   {result.summary}")
    print(f"Sentiment: {result.sentiment}")
    print(f"Tone:      {result.tone}")
    print(f"Response:\n{result.draft_response}")
    print(f"Saved Excel: {result.excel_path}")


if __name__ == "__main__":
    main()
