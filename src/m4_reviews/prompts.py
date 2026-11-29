"""Prompt templates and Jinja2 response renderer for customer review insights."""

from jinja2 import Template
from langchain_core.prompts import ChatPromptTemplate

SUMMARIZATION_PROMPT = ChatPromptTemplate.from_template(
    "Summarize the following customer product review in 1-2 concise sentences, "
    "highlighting the main pros and cons:\n\nProduct: {product_name}\nReview: {review_text}"
)

SENTIMENT_PROMPT = ChatPromptTemplate.from_template(
    "Classify the overall sentiment of this customer review as exactly one word: "
    "'positive', 'negative', or 'neutral'.\n\nReview: {review_text}\nSentiment:"
)

TONE_PROMPT = ChatPromptTemplate.from_template(
    "Classify the emotional tone of this review summary into a short label "
    "(e.g., Enthusiastic, Satisfied, Frustrated, Disappointed, Neutral):\n\n"
    "Summary: {summary}\nTone:"
)

RESPONSE_TEMPLATE = Template(
    """Thank you for taking the time to share your feedback regarding `{{ product_name }}`.

{% if sentiment == "negative" -%}
We sincerely apologize for your experience and understand your concerns. Your feedback is
extremely valuable to us, and we are actively working to address the issues you highlighted.
Our team would like to investigate this further and ensure a quick resolution.
{%- elif sentiment == "positive" -%}
We are delighted to hear that you had a great experience and that the product met your expectations.
Your support and appreciation motivate us to continue delivering high-quality products and service.
{%- else -%}
We appreciate your balanced feedback and will share your observations with our product team.
{%- endif %}"""
)


def draft_customer_response(product_name: str, sentiment: str) -> str:
    """Render a tailored customer response using Jinja2."""
    return RESPONSE_TEMPLATE.render(
        product_name=product_name,
        sentiment=sentiment.strip().lower(),
    )
