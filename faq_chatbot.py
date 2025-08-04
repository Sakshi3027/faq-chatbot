import os
from openai import OpenAI
from dotenv import load_dotenv

# Load API key
load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Predefined FAQ
FAQ = {
    "refund": "We offer a 30-day refund policy. Contact support@example.com.",
    "shipping": "Orders ship within 3-5 business days with standard shipping.",
    "support": "Email us at support@example.com or call (123) 456-7890."
}

def chatbot(query: str) -> str:
    """Answers user queries using FAQ or fallback to GPT."""
    if not query.strip():
        return "Error: Empty query provided."

    try:
        for key, answer in FAQ.items():
            if key.lower() in query.lower():
                return answer

        # Fallback to GPT
        prompt = f"Answer this user query briefly and clearly:\n{query}"
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            max_tokens=100
        )
        return response.choices[0].message.content
    except Exception as e:
        return f"Error processing query: {str(e)}"

# Example usage
if __name__ == "__main__":
    queries = [
        "What's your refund policy?",
        "Do you have a store in London?"
    ]
    for q in queries:
        print(f"Query: {q}")
        print(f"Answer: {chatbot(q)}\n")