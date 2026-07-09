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

# 1. Resolve path to your PDF
pdf_files = Path(__file__).parent / "temp.pdf"

print(f"Loading PDF from: {pdf_files}")
loaded_pdf = PyPDFLoader(pdf_files).load()

# 2. Chunking
# 1000 character chunks with 400 character overlap preserves context beautifully!
text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=400)
text_chunks = text_splitter.split_documents(loaded_pdf)

print(f"Generated {len(text_chunks)} text chunks.")

# 3. Embedding (CORRECTED CLASS)
# Make sure your GEMINI_API_KEY is set in your .env file
google_embedding = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2-preview"
)

# 4. Save to Qdrant Vector Store
# Since temp.pdf is small (61 chunks), we can upload it all at once!
qdrant_url = "http://localhost:6333"

print("Uploading vectors to Qdrant...")
vector_store = QdrantVectorStore.from_documents(
    documents=text_chunks,            # Corrected parameter name is 'documents' (not 'docs')
    embedding=google_embedding,
    collection_name="creatormate_docs",
    url=qdrant_url,                   # Recommended connection method for langchain-qdrant
)

print("Vectors successfully generated and saved to Qdrant!")

# 5. Semantic Query Search
query = "What is the main topic of the document?"
print(f"\nSearching Qdrant for: '{query}'...")

results = vector_store.similarity_search(query, k=2)

print("\n--- Top Matches Found ---")
for i, doc in enumerate(results):
    print(f"\n[Result {i+1}] (Page {doc.metadata.get('page', 'Unknown')}):")
    print(doc.page_content[:300] + "...")