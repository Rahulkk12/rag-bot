import sys
import io

# Force UTF-8 output on Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8")

from backend.services.sentiment import analyse

tests = [
    "I love this chatbot, it's so helpful!",
    "This error is so frustrating, nothing works.",
    "Can you explain what a neural network is?",
    "I hate when things don't work as expected.",
]

print("=" * 62)
print("  DistilBERT Sentiment Analysis — Test Results")
print("=" * 62)
for text in tests:
    result = analyse(text)
    print(f'\nInput : "{text}"')
    print(f'Output: {{ "label": "{result["label"]}", "score": {result["score"]}, "emoji": "{result["emoji"]}" }}')
print("\n" + "=" * 62)
