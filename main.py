from google import genai
from dotenv import load_dotenv
import os

load_dotenv()
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

while True:
    prompt = input("Enter a prompt or type exit to stop\n")
    if prompt.lower() == "exit":
        break
    response = client.models.generate_content_stream(
            model="gemini-3-flash-preview",
            contents=prompt
        )
    for chunk in response:
        print(f"Response \n {chunk.text}", end = "", flush = True)
    #print(f"Response \n{response.text}")