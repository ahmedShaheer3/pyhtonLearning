# Problem Statement:
  #Every  LLm is statless means you have to give the llm the entire context of the conversation every time.
  # but the issue is the context window is also limited you cannot give the entire context of the conversation every time.
  # and also beacsue of this the llm will forgot the conversation which is beyong th conetxt window
  # if i tell my name is shaheer it will remmeber untill and inless the this conversation is within the context window.
  # so we need to store the context of the conversation in a database and then use it to generate the response.
  # we can save a grapgh shape infor about he user

# Prevoiulsy : 
# You've already seen the problem in action:
# When your LangGraph chatbot said "I don't know your name" in Session 2 — that was the stateless problem. When you hit the 
# 128K context window limit discussion — that was the bounded memory problem. When you added MongoDB checkpointing — 
# that was your first attempt at solving it.

# Short-term memory (conversation buffer)(STM) — this is what you've been doing with the messages list in LangGraph. 
# It's just the current conversation stored in memory or a database. It grows with every message and eventually hits the 
# context window limit. Your MongoDB checkpointer is essentially a persistent short-term memory.
# The problem: if you chat for 500 messages, you can't send all 500 to the LLM — it won't fit in the context window.
# while you are in the session or while the task is getting perfomred

# Long-term memory (summarized/compressed)(LTM) — instead of keeping every single message, you periodically summarize older conversations into compact summaries. So instead of 500 raw messages, you might have a summary like "User is Shaheer from Pakistan, works at Algoace, learning AI with Python, has built RAG pipelines and CLI agents" plus the last 10 messages in full.
# This is where you'd use the LLM itself to compress older conversations:
# python# conceptual example
# def compress_memory(old_messages):
#     summary = llm.invoke(
#         f"Summarize this conversation into key facts about the user: {old_messages}"
#     )
#     return summary  # store this instead of hundreds of messages
# stays foevrr even after 10 days like you name your age
# you send th whole conv history to the llm to get the answer this is short term memory
# it is scopped to a user not session
# when the conv going you can inject that long meory into the prompt to get the answer this is long term memory
# there is a probem we inject huge amount of long term memory beacuse of the linmited context window 
# for that we have factual, episodic, emantic meory just like what is most import to remember what is ocasinaly remember like this

# factural memory(FM) — the facts about user liek name age etc
# this is somehting always there i context os the user
# this is very small chunk of memory
# user preferneces communication style and his domain like this

# Episodic memory(EM) — the memories of specific events or experiences that the user has had.
# these are the past event or outcome or inetraction with the user or with the system
# like asking when i was visisted the park last time

# semantic memory(SM) — the memories of specific events or experiences that the user has had.




# Semantic memory (graph-shaped knowledge)(SM) — this is what you hinted at with "graph shape info about the user." Instead of storing raw conversations or summaries, you extract structured facts and relationships and store them as a knowledge graph:
# User: Shaheer Ahmed
#   ├── from: Pakistan (Karachi)
#   ├── works_at: Algoace
#   ├── role: Developer
#   ├── knows: JavaScript, Python (learning)
#   ├── projects: CreatorMate (Cre8tormate)
#   ├── tools_used: Ollama, Docker, FastAPI, LangGraph
#   └── interests: AI, LLM agents, RAG
# This is extremely token-efficient — instead of sending 500 messages of conversation history, you send a compact structured profile.
#  And you can query it semantically — "what does this user know about?" returns relevant facts without scanning everything.

# Short-term memory = what someone just said to you 5 minutes ago
#   → LangGraph messages list / MongoDB checkpointer

# Long-term memory = "last month I went to a conference and learned about X"
#   → summarized conversation history

# Semantic memory = "I know Python, I work at Algoace, my friend's name is Ali"
#   → knowledge graph of facts about yourself and the world

# RAG = your bookshelf — you don't memorize books, you look things up when needed
#   → Qdrant with embedded documents

# RAG memory vs conversation memory — they store different things:
# RAG stores documents and knowledge — PDFs, manuals, company data. Things that exist before the user ever shows up. Your Qdrant collection has the CreatorMate project charter — that's static reference material.
# Conversation memory stores what happened between you and the AI — your name, your preferences, what you asked last week, what decisions you made. This is dynamic and personal.
# Could you use RAG (Qdrant) for conversation memory too?
# Yes, actually! You could embed every conversation into Qdrant and retrieve relevant past conversations when needed. Some systems do exactly this. But here's where the problems show up:
# Problem 1: Noise and relevance
# Imagine you've had 500 conversations over 6 months. You ask "what's my name?" RAG does similarity search and might return:
# Chunk 1: "User said: my name is shaheer" (relevant ✅)
# Chunk 2: "User asked: what's the name of the Python package manager?" (similar words, irrelevant ❌)
# Chunk 3: "User said: name this variable 'user_count'" (similar words, irrelevant ❌)
# Semantic search matches on the word "name" — but most results aren't about your name. With a knowledge graph, the answer is instant and precise:
# User.name = "Shaheer Ahmed"  → done, no search needed
# Problem 2: Token efficiency
# RAG returns full chunks (1000 characters each, k=5 = 5000 characters of context). Most of that is noise surrounding the actual fact you need. Compare:
# RAG approach (expensive):
#   "On June 15, the user started a conversation saying hello, 
#    then asked about Python, then mentioned their name is Shaheer 
#    Ahmed and they are from Pakistan, then asked about transformers..."
#   → 200 tokens to convey one fact

# Semantic memory (cheap):
#   "name: Shaheer Ahmed, location: Pakistan"
#   → 8 tokens for the same fact
# When your context window is limited, this efficiency matters enormously.

# Context windows are temporary and reset every session, while memory is persistent and retained across sessions. Context windows treat all tokens equally with no prioritization, while memory is hierarchical and structured. 
# Context windows get expensive as they scale (more tokens = higher cost), while memory only stores relevant information and stays efficient.
# And on your RAG question specifically, Mem0 argues that RAG brings external knowledge into the prompt — it's useful for grounding responses with facts from documents, 
# but it's fundamentally stateless with no awareness of previous interactions or user identity. Memory, on the other hand, brings continuity — it captures user preferences, past queries, decisions, and failures.
# Their summary is clean: RAG helps the agent answer better. Memory helps the agent behave smarter.
# The Mem0 article also introduces three pillars that define real memory:
# State (knowing what's happening right now), persistence (retaining knowledge across sessions), and selection (deciding what's worth remembering).
# That third one — selection — is something neither your MongoDB checkpointer nor a simple RAG setup handles.
# Right now your system stores everything. A real memory system needs to decide what's important enough to keep and what to forget. 
# Mem0 implements this through intelligent filtering with priority scoring, dynamic forgetting that decays low-relevance entries over time, and memory consolidation that moves
#  information between short-term and long-term storage based on usage patterns.

# What you built              → Memory type it covers
# ─────────────────────────────────────────────────────
# messages list in LangGraph  → Short-term / Working memory ✅
# MongoDB checkpointer        → Persistence across sessions ✅
# Qdrant RAG pipeline         → External knowledge retrieval ✅ (but not memory)
                            
# What you haven't built yet:
# Knowledge graph of user     → Semantic memory ❌
# Conversation summarization  → Long-term memory compression ❌
# "Last time we tried X..."   → Episodic memory ❌
# Deciding what to forget     → Selection/forgetting ❌

# Context windows are temporary" — what does this actually mean?
# You're right that the context window is the token limit for a single LLM call (128K = 128K tokens in + out). The "temporary" part means: once that API call is done, the LLM forgets everything.
#  The context window only exists for the duration of that one request.
# When you make the next API call, the context window is completely empty again — you have to re-send everything you want the LLM to know. 
# That's why in your function calling loop, you were sending previous_interaction_id or rebuilding the conversation history each time. The LLM itself doesn't "keep" anything between calls.
# So "temporary" doesn't mean the context window shrinks or expires during a call — it means the context window is a fresh blank slate on every new call. Nothing carries over automatically.
# "Context windows treat all tokens equally" — what does this mean?
# When you put 50,000 tokens into a context window, the LLM gives roughly equal attention to all of them. It doesn't know which parts are important and which are noise. It just sees a flat wall of text.
# Imagine you're building a personal assistant and you dump the entire conversation history into the context:
# Token 1-100:     "User's name is Shaheer, from Pakistan"     ← important
# Token 101-5000:  Random discussion about weather APIs         ← not relevant now
# Token 5001-9000: Debugging a subprocess timeout error         ← not relevant now
# Token 9001-9500: "User prefers concise answers"               ← important
# Token 9501-48000: 40,000 tokens of old RAG results           ← mostly noise
# Token 48001-50000: "What is my name?"                         ← the actual question
# The LLM processes all 50,000 tokens with roughly equal compute cost. You're paying for all 50,000 tokens. But only maybe 600 tokens actually matter for answering "What is my name?"
# That's what "treats all tokens equally with no prioritization" means — no filtering, no ranking, no importance scoring. Everything goes in, you pay for everything, and the LLM has to figure out what matters on its own.
# Now compare that to a memory system:
# A memory system would extract and store only the important facts:
# Memory store (total: ~50 tokens):
#   name: "Shaheer Ahmed"
#   location: "Pakistan, Karachi"
#   preference: "concise answers"
#   skill_level: "learning Python, knows JavaScript"
# When the user asks "What is my name?" — you inject just these 50 tokens into the prompt instead of 50,000. The answer is immediate, cheap, and precise.
# "Context windows get expensive as they scale" — concrete example:
# Most APIs charge per token. Let's say the rate is $0.01 per 1000 input tokens:
# Memory approach:
#   50 tokens of user facts + 20 token question = 70 tokens
#   Cost: $0.0007 per query

# Context window approach (dump everything):
#   50,000 tokens of history + 20 token question = 50,020 tokens
#   Cost: $0.50 per query

# That's 714x more expensive for the same answer.
# And it gets worse over time — as conversations accumulate over weeks and months, the raw history grows and grows. A memory system stays roughly the same size because it only keeps the important extracted facts, and even forgets outdated ones.
# So to summarize the distinction simply:
# Context window is like carrying every piece of paper you've ever written on into every meeting — expensive, slow, and most of it is irrelevant. Memory is like having a well-organized notebook where you've written down only the key facts — cheap, fast, and always relevant.




# Graph Memory:
# problem statement:
# the data is being saved in vector db whihc is saved int vector form right 
# but vector db cannot tore the relationship between the data like user and his friends and his friends and their friends and so on.
# for example a company owened by shaheer and currenlty two employee is working ahmed and ali both has a realtion os as co wroker 
# and if i ask which to report obiviulsy you have to report to shaheer beacue he the co founder of the company.
# thats the data vector db cant save the realtion we need to save the realtion in a graph memory.
# we can save neo4j for it 

# What you've correctly identified:
# Vector databases (Qdrant) store data as flat vectors — each memory is an independent point in space.
#  When you search, you find similar points, but there's no concept of relationships between them.

# Vector DB sees these as 3 separate, unconnected memories:
#   • "Shaheer is the co-founder of Algoace"
#   • "Ahmed works at Algoace"
#   • "Ali works at Algoace"

# If you ask: "Who should Ahmed report to?"
# Vector search finds: "Ahmed works at Algoace" (similar words)
# But it CANNOT reason: Ahmed → works at → Algoace ← founded by → Shaheer
#                       Therefore: Ahmed reports to Shaheer


# (Shaheer) --[FOUNDED]--> (Algoace)
# (Ahmed)   --[WORKS_AT]--> (Algoace)
# (Ali)     --[WORKS_AT]--> (Algoace)
# (Ahmed)   --[CO_WORKER]--> (Ali)
# (Ahmed)   --[REPORTS_TO]--> (Shaheer)
# (Ali)     --[REPORTS_TO]--> (Shaheer)

# Now "Who should Ahmed report to?" is a simple graph traversal — follow the REPORTS_TO edge from Ahmed and 
# you get Shaheer directly. No similarity search needed, no ambiguity.



# MCP(Model Context Protocol)
# problem statement:
# an LLm is justa brain it has only one job is to predict the next token only 
# to make is agent you have to attach the memory and tools to make it agent
# MCP os just a protocal how to connect the tools to an LLM thats it.
# its just a standarize way to attaching tool to an agent to make it agent.
# also as we cannot train modal day by day everyday  just to have th emodal update with the tools or new data
# MCP solve this issue 
# you can have MCP for postgre or mongodb aor snowflat eo kafka as soon i connect now the llm will know about the data in the database. and have the latest data in the modal.

# There are three compoenent in MCP
  # MCP Host = the application (Claude Desktop, Cursor, VS Code, your Python app)
  # MCP Client = lives INSIDE the host, handles the connection to servers
  # MCP Server = provides tools/data (Postgres, weather API, etc.)
  # LLM = sits inside the host, the host asks it what tools to call