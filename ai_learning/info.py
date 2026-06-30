# Context window ==> Yes, the context window is the total token budget for a single exchange — 
# ona single llm ietration the total number of token it can take as a input and give output is called context window.
# this could include text, images, PDFs, etc.
# paramter ==> 32 billion paramter means Here's the more accurate picture: in a neural network, you have layers of nodes (often loosely called "neurons," though they're really just simple math units). 
# The actual learnable numbers — the parameters/weights — live on the connections between nodes, not the nodes themselves. 
# Each connection has a weight (a number) that determines how strongly one node's output influences the next node.
# So if you have, say, 1,000 nodes in one layer fully connected to 1,000 nodes in the next layer, that's 1,000 × 1,000 = 1,000,000 parameters just for that one connection layer — way more parameters than nodes. 
# This is why a "32 billion parameter" model doesn't have 32 billion neurons — it has a much smaller number of actual nodes, but a huge number of weighted connections between them 
#Training tokens ==> means the total tokens used to train the modal 
# transformer ==> Yes, at its core, a Transformer-based LLM is fundamentally doing one thing repeatedly: given everything so far, predict the most likely next token. 
# Generating a whole response is just this process repeated token by token, each new token added back into the input for predicting the next one 


# Agents vs the LLM
# LLm are dumb and llm uses the NLP(Natural Language Processing) to understand the context and generate the response.
# thw whole job os llm is to predict the next token or the reposnse right it can understand the context and generate the response.
# just like brain but LLM or brain itself cannot talk cannot write or cannot perform any action
# brain need hand legs and body part similalrly the LLM needs tools to perform the action.
# these action cab be query database, search the internet, or perform any action.
# this wrapper is called agent. So the agent is the wrapper around the LLM that can perform the action.