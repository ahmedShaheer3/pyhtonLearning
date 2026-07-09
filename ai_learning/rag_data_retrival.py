import os
from dotenv import load_dotenv
from google import genai
from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_qdrant import QdrantVectorStore


load_dotenv()



# embedding model — same one used during indexing
google_embedding = GoogleGenerativeAIEmbeddings(
    model="gemini-embedding-2-preview"
)

# gemini client for generating the final answer
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# connect to existing qdrant collection
vector_store = QdrantVectorStore.from_existing_collection(
    embedding=google_embedding,
    collection_name="creatormate_docs",
    url="http://localhost:6333",
)

# get user query
user_query = input("Enter your query: ")

# search qdrant for relevant chunks
search_results = vector_store.similarity_search(query=user_query, k=5)
print(f"Search results: {search_results}")

# build context from results — note: loop over search_results (it's a list)
context = "\n\n".join([
    f"Page Content: {result.page_content}\n"
    f"Page Number: {result.metadata.get('page', 'Unknown')}\n"
    f"File: {result.metadata.get('source', 'Unknown')}"
    for result in search_results
])

print(f"Context: {context}")
# system prompt with context injected
SYSTEM_PROMPT = f"""
You are a helpful AI assistant who answers user queries based on context retrieved from a PDF file.
Answer ONLY based on the context below.
If the answer is not in the context, say "I don't have enough information."
Always tell the user which page number to refer to for more details.

Context:
{context}
"""

print(f"System prompt: {SYSTEM_PROMPT}")

interaction = client.interactions.create(
    model="gemini-2.5-flash",
    system_instruction=SYSTEM_PROMPT,
    input=user_query
)

print(f"\nAnswer: {interaction.output_text}")

# User question
#      ↓
# Convert question to vector (embedding)
#      ↓
# Search Qdrant → returns k=3 most similar chunks (list of Documents)
#      ↓
# Join chunks into one string (context)
#      ↓
# Inject context into system prompt
#      ↓
# LLM reads context + question → generates one final answer
#      ↓
# User gets answer with page references