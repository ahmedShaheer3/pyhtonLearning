# loading the new variables first
from dotenv import load_dotenv
load_dotenv()

import os
from google import genai

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
print(f"the output of the environment variables is {dict(os.environ)}")

interaction = client.interactions.create(
    model="gemini-2.5-flash",
    input="Explain how AI works in a few words"
)

print(interaction.output_text)