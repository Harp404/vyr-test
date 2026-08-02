"""A tiny assistant, written against the OpenAI SDK as it was in 0.28."""

import openai

openai.api_key = "set-me-from-the-environment"


def ask(question: str) -> str:
    """Ask the model a question and return its answer."""
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "user", "content": question}],
    )
    return response["choices"][0]["message"]["content"]
