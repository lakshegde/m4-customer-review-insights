"""Excel persistence for processed customer review insights."""

from pathlib import Path

import pandas as pd

COLUMNS = ["Product Name", "Review", "Summary", "Sentiment", "Tone", "Draft Response"]


def save_review_insight(
    excel_path: str | Path,
    product_name: str,
    review_text: str,
    summary: str,
    sentiment: str,
    tone: str,
    draft_response: str,
) -> Path:
    """Append a review insight row to an Excel workbook and return its path."""
    path = Path(excel_path)
    path.parent.mkdir(parents=True, exist_ok=True)

    new_row = pd.DataFrame(
        [[product_name, review_text, summary, sentiment, tone, draft_response]],
        columns=COLUMNS,
    )
    if path.exists():
        existing = pd.read_excel(path)
        df = pd.concat([existing, new_row], ignore_index=True)
    else:
        df = new_row

    df.to_excel(path, index=False)
    return path
