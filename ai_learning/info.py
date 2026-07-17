# Context window ==> Yes, the context window is the total token budget for a single exchange — 
# ona single llm ietration the total number of token it can take as a input and give output is called context window.
# this could include text, images, PDFs, etc.
# paramter ==> 32 billion paramter means Here's the more accurate picture: in a neural network, you have layers of nodes (often loosely called "neurons," though they're really just simple math units). 
# The actual learnable numbers — the parameters/weights — live on the connections between nodes, not the nodes themselves. 
# Each connection has a weight (a number) that determines how strongly one node's output influences the next node.
# So if you have, say, 1,000 nodes in one layer fully connected to 1,000 nodes in the next layer, that's 1,000 × 1,000 = 1,000,000 parameters just for that one connection layer — way more parameters than nodes. 
# This is why a "32 billion parameter" model doesn't have 32 billion neurons — it has a much smaller number of actual nodes, but a huge number of weighted connections between them 
# Training tokens ==> means the total tokens used to train the modal 
# transformer ==> Yes, at its core, a Transformer-based LLM is fundamentally doing one thing repeatedly: given everything so far, predict the most likely next token. 
# Generating a whole response is just this process repeated token by token, each new token added back into the input for predicting the next one 


# Agents vs the LLM
# LLm are dumb and llm uses the NLP(Natural Language Processing) to understand the context and generate the response.
# thw whole job os llm is to predict the next token or the reposnse right it can understand the context and generate the response.
# just like brain but LLM or brain itself cannot talk cannot write or cannot perform any action
# brain need hand legs and body part similalrly the LLM needs tools to perform the action.
# these action cab be query database, search the internet, or perform any action.
# this wrapper is called agent. So the agent is the wrapper around the LLM that can perform the action.

# How  does the RAG works?
# We save user data into vector DB this is called RAG store.
# we use the vector DB to store the user data in a vector format.
# based on user query we search the vector DB and get the relevant data.
# the search is based on the similarity score.
# Indexing ------------------------------------------------------------
# we do chunking of the user data mean splitting the user data into smaller chunks.
# we use embding model and give every chunk a vector representation.
# we store the chunk and the related vector representation in the vector DB.
# the vector looks like this [0.1, 0.2, 0.3, 0.4, 0.5]
# along withe chunk and vectors we also save the metadata of the chunk.
# Retrieval ------------------------------------------------------------
# when user query its query first converted into vectors by same embading model.
# then we search the vector DB and get the relevant data.
# the search is based on the similarity score.
# we return the relevant data LLM and now LLM will use this data to generate the response.
# Response ------------------------------------------------------------
# we use the LLM to generate the response based on the relevant data.
# we return the response to the user.
# RAG Pipeline ------------------------------------------------------------
# 1. Chunking
# 2. Embedding
# 3. Vector Storage
# 4. Retrieval
# 5. Response
# This is called the RAG pipeline.

# Vector Database ------------------------------------------------------------
# data saved in ector db is of high dimension vector. more than 1000 dimensions. or even 1500 diension
# in vector db saved does not saved in rows and coulum rather the saved is saved among a cluster of varous dimension adn saved
# on that part of clucter whihc got similar meaning like dogs and cannies saved on same cluster beacuse of the meaninng
# When you search for "How to fix a laptop," the database first looks at the "Technology/Hardware" neighborhood and ignores the 
# Cooking/Recipes" neighborhood entirely. This makes the search incredibly fast.
# in vector db you search the realtion and meaning of the data
# a vector can be realtable to mutiple clustors like a smart wathc can be meaningful to both fitness and technology.

#--------------How the searching is being done-------------------
# For example: "The espresso machine's pressure valve is clogged."
# Here is how the database divides the labor:
# System A: The Vector Index (The Graph/Map)
# This system only does math. It stores the mathematical vector and the Key.
# Vector: [0.12, 0.88, 0.45...]
# Points to -> Key: chunk_84729_A
# System B: The Key-Value Store (The Storage)
# This system only stores text. It doesn't know anything about vectors or math.
# Key: chunk_84729_A
# Value: "The espresso machine's pressure valve is clogged."
# How a Search Works (Step-by-Step)
# You search: "How to fix the coffee maker."
# The AI turns your search into a vector: [0.10, 0.85, 0.40...].
# The Vector Index does the high-speed graph math. It finds that [0.12, 0.88, 0.45...] is the closest mathematical match.
# The Index says, "I found the closest match! The ID is chunk_84729_A."
# The system takes that ID (the Key), runs over to the Key-Value Store, and says, "Give me the text for chunk_84729_A."
# The Key-Value Store hands over the text: "The espresso machine's pressure valve is clogged."
# That text is sent back to the LLM to generate your final answer.

#When you insert your first few chunks, the database doesn't create clusters yet because there isn't enough data. 
# It just stores them. But as you add hundreds, thousands, or millions of chunks, the Vector DB runs background algorithms 
# to organize the chaos.

#--------------------How the cluster is being created? ------------#
# Instead of drawing neighborhood borders, this method connects your chunks like friends in a social network.

# First Insertion: You insert Chunk A. It sits alone.

# Second Insertion: You insert Chunk B. The DB looks at its coordinates, calculates the distance to Chunk A, and draws a line (an edge) connecting them.

# Mass Insertion: As you keep adding chunks, the DB connects each new chunk to its closest existing neighbors.

# Result: Naturally, all the fitness chunks end up tightly connected to each other because they are close in space, 
# and all the tech chunks connect to each other. Your "Smartwatch" chunk gets connected to both fields because its vector 
# sits mathematically right in the middle of them, acting as a structural bridge between the two webs.


