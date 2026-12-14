#Generative AI and Prompt Engineering for Domain-Specific Solutions
from google import genai

client = genai.Client(api_key=" add api key here ")

chat = client.chats.create(
    model="gemini-3.6-flash"
)

topic = input("Enter topic: ")

prompt = f"""
Generate 5 multiple-choice questions on {topic}.

For each question provide:
1. Question
2. Four options (A, B, C, D)
3. Correct answer
"""

response = chat.send_message(prompt)

print("\n===== GENERATED QUIZ =====\n")
print(response.text)