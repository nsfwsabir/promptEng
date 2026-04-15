from google import genai
from google.genai import types
from dotenv import load_dotenv
import os

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
conversation = []

while True:
    user_input = input("Enter a prompt or type exit to stop\n")
    if user_input.lower() == "exit":
        break
    if user_input.lower() == "clear":
        conversation = []
        print("Memory Cleared \n")
        continue
    conversation.append(types.Content(role="user", parts=[types.Part(text=user_input)]))
    response = client.models.generate_content(
        model="gemini-3-flash-preview", contents=conversation
    )
    ai_output = response.text
    print("Response: \n", ai_output)
    conversation.append(
        types.Content(role="model", parts=[types.Part(text=ai_output)])
    )
    conversation = conversation[-10:]
