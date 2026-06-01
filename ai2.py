import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

MODEL = "llama-3.1-8b-instant"


def run_agent(question: str) -> str:
    """Send a question to Groq and return the response text."""
    chat_completion = client.chat.completions.create(
        messages=[
            {
                "role": "user",
                "content": question,
            }
        ],
        model=MODEL,
        max_tokens=1024,
    )
    return chat_completion.choices[0].message.content


if __name__ == "__main__":
    answer = run_agent("What are the latest AI agent frameworks in 2025?")
    print(answer)