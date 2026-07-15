from dotenv import load_dotenv
from mem0 import Memory
import os
from google import genai

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
config = {
    "version": "v1.1",
    "embedder": {
        "provider": "gemini",
        "config": {
            "model": "gemini-embedding-001"# ← "model" not "model_name"
        }
    },
    "llm": {
        "provider": "gemini",
        "config": {
            "model": "gemini-2.5-flash",             # ← "model" not "model_name"
            "temperature": 0.0,
            "max_tokens": 2000,
        }
    },
    "vector_store": {
        "provider": "qdrant",
        "config": {
            "host": "localhost",
            "port": 6333,
            "embedding_model_dims": 3072              # ← must match Gemini's output dimensions
        }
    }
}

mem_client = Memory.from_config(config)

client = genai.Client(api_key=GEMINI_API_KEY)
user_id = "shaheer"

def main(user_query):
    print("Hello from ai-memory-agents!")
    # before callingt the llm, we need to check the memory
    memories = mem_client.search(user_query, filters={"user_id": user_id})
    memory_context = "\n".join([mem["memory"] for mem in memories.get("results", [])])
    # Step 2: Call Gemini WITH memory context
    interaction = client.interactions.create(
        model="gemini-2.5-flash",
        input=user_query,
        system_instruction=f"""You are a helpful assistant with memory of past conversations.
        Use these memories to personalize your response:

        {memory_context if memory_context else "No memories yet."}"""
            )
    print(f"Interaction Data is: {interaction.output_text}")

    mem_client.add(f"User: {user_query} \nAssistant: {interaction.output_text}",user_id=user_id)

    all_mems = mem_client.get_all(filters={"user_id": user_id})
    print(f"Memory Data is: {all_mems.get('results', [])}")


if __name__ == "__main__":
    print("Welcome to the ai-memory-agents! \nType 'exit' to exit the program \nType 'help' to show available commands")
    while True:
        user_query = input("Enter user query: ")
        if user_query.lower() == "exit":
            print("Exiting...")
            all_memories = mem_client.get_all(filters={"user_id": user_id})
            print("\n--- All Stored Memories ---")
            for mem in all_memories.get("results", []):
                print(f"  - {mem['memory']}")
            print("Exiting...")
            break
        elif user_query.lower() == "help":
            print("Available commands: exit, help, clear")
            print("clear: clear the memory")
            print("exit: exit the program")
            print("help: show available commands")
            continue
        main(user_query=user_query)
