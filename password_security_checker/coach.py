import os
from groq import Groq
import streamlit as st


def _get_api_key() -> str | None:
    if "GROQ_API_KEY" in st.secrets:
        return st.secrets["GROQ_API_KEY"]
    return os.environ.get("GROQ_API_KEY")


def explain_findings(analysis: dict, length: int, char_classes: list[str]) -> str:
    """Explain password findings and suggest stronger patterns using Groq."""
    api_key = _get_api_key()
    if not api_key:
        raise ValueError(
            "GROQ_API_KEY not found. Add it to .streamlit/secrets.toml or environment variables."
        )

    client = Groq(api_key=api_key)

    prompt = (
        "You are a concise cybersecurity tutor explaining password analysis results.\n"
        f"Rating: {analysis['rating']} ({analysis['score']}/6)\n"
        f"Length: {length} characters\n"
        f"Character types present: {', '.join(char_classes) if char_classes else 'none'}\n"
        f"Findings: {'; '.join(analysis['issues'])}\n\n"
        "Respond in 3-4 short bullet points:\n"
        "- Why these findings matter against guessing or cracking\n"
        "- One concrete improvement tip\n"
        "- One safe example passphrase structure (not a real password)"
    )

    response = client.chat.completions.create(
        model="openai/gpt-oss-20b",
        messages=[
            {"role": "system", "content": "You are a clear, practical cybersecurity coach."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.4,
    )
    return response.choices[0].message.content.strip()