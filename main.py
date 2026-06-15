from ollama import chat

MODEL = "llama3.2"

def load_prompt():
    with open("prompts/system_prompt.md", "r", encoding="utf-8") as file:
        return file.read()

def generate_article(topic: str):
    system_prompt = load_prompt()

    response = chat(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": system_prompt
            },
            {
                "role": "user",
                "content": f"Write an article on: {topic}"
            }
        ]
    )

    return response["message"]["content"]

if __name__ == "__main__":
    topic = input("Enter article topic: ")
    article = generate_article(topic)
    print("\n--- Generated Article ---\n")
    print(article)
