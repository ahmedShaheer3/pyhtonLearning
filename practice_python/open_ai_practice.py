# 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
from dotenv import load_dotenv
from openai import OpenAI
from google import genai


load_dotenv()
#opneai_client = OpenAI()
gemini_client = genai.Client(api_key="AQ.Ab8RN6LNSJt740QNf_wMn2i1Q_QskTHm-77nNLevitpxeA2SvQ")
# response = openai_client.responses.create(
#     model="gpt-4o-mini",
#     input="What is the capital of France?",
# )
gemini_response = gemini_client.models.generate_content_stream(
    model="gemini-2.5-flash",
    contents="Explain how AI works in a few words"
)
#print(f"response is {response}")
for chunk in gemini_response:
    print(chunk.text, end="", flush=True)