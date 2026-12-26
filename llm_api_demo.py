
from openai import OpenAI
import os

# Initialize OpenAI client
client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY")
)

def generate_response(prompt):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": "You are a helpful AI assistant."
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.7
    )

    return response.choices[0].message.content


if __name__ == "__main__":
    user_prompt = "Explain artificial intelligence in simple terms."

    try:
        result = generate_response(user_prompt)
        print("LLM Response:")
        print(result)

    except Exception as error:
        print("API Error:", error)
