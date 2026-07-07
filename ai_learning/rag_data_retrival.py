import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from google import genai

# 1. Resolve path to your PDF
pdf_files = Path(__file__).parent / "temp.pdf"

print(f"Loading PDF from: {pdf_files}")
loaded_pdf = PyPDFLoader(pdf_files).load()



client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
print(f"the output of the environment variables is {dict(os.environ)}")

interaction = client.interactions.create(
    model="gemini-2.5-flash",
    input="Explain how AI works in a few words"
)

print(interaction.output_text)



