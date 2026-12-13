# Memory-Enabled Chatbot with DSPy

A chatbot with long-term, cross-session, user-scoped memory, built with **DSPy** and **Qdrant**. It implements the core ideas of [Mem0](https://arxiv.org/abs/2504.19413) (memory extraction, retrieval, and add/update/delete reconciliation) without the hosted Mem0 service.

![Memory-Enabled Chatbot Demo](https://raw.githubusercontent.com/HameedAsmath/memory-library/main/assets/demo.png)

## Features

- **Persistent memory**: user-specific memories are stored in Qdrant and retrieved via vector similarity search
- **Category-aware retrieval**: memories are tagged with categories, and the agent can filter searches by category
- **ReAct agents**: DSPy tool-calling agents decide when to search memory and how to update it
- **Memory operations**: automatic ADD / UPDATE / DELETE / NOOP reconciliation against existing memories
- **Async architecture**: built on `asyncio` throughout
- **Baseline comparison**: `basic_mem0_chatbot.py` shows the same idea using the hosted Mem0 client

## How It Works

### Flow

```
User input → Search memories → Generate response → Update memory (if needed) → Display response
```

### Memory management

After a turn that contains new user information, a ReAct agent compares the conversation against similar existing memories and decides to:

- **ADD**: store a new memory
- **UPDATE**: replace an existing memory with richer information
- **DELETE**: remove memories that are outdated or contradicted
- **NOOP**: do nothing if memory is already accurate

### Retrieval

- Text is embedded with OpenAI `text-embedding-3-small` (64 dimensions)
- Points are stored in Qdrant with `user_id`, `categories`, and `date` payloads (indexed for filtering)
- The response agent can search with or without a category filter; results are filtered by a score threshold

## Getting Started

### Prerequisites

- Python 3.10+
- [`uv`](https://docs.astral.sh/uv/) (recommended) or `pip`
- A running Qdrant instance (local Docker or Qdrant Cloud)
- An OpenAI API key

### Install from PyPI

```bash
pip install memory-library
# or: uv add memory-library
```

Then:

```bash
# 1. Start Qdrant (see the Qdrant quickstart for other options)
docker run -p 6333:6333 -p 6334:6334 qdrant/qdrant

# 2. Configure
export OPENAI_API_KEY=your_key_here
# Optional (defaults shown):
export QDRANT_URL=http://localhost:6333
# export QDRANT_API_KEY=...            # for Qdrant Cloud
# export MEMORY_COLLECTION_NAME=memories

# 3. Create the collection, then chat
memory-library init-db
memory-library chat        # default user_id 1
memory-library chat 42     # memories are scoped per integer user_id
```

You can also use it as a library:

```python
from memory_library.vectordb import search_memories
from memory_library.update_memory import update_memories
from memory_library.response_generator import run_chat
```

### Install from source (development)

```bash
git clone https://github.com/HameedAsmath/memory-library
cd memory-library
uv sync
uv run memory-library init-db
uv run memory-library chat 42

# Baseline using the hosted Mem0 client (needs MEM0_API_KEY)
uv sync --extra mem0
uv run python basic_mem0_chatbot.py
```

> The LLM is currently set to `gpt-5-mini` in `memory_library/response_generator.py` and `memory_library/update_memory.py`.

## Project Structure

```
.
├── main.py                    # Thin wrapper around `memory-library chat`
├── basic_mem0_chatbot.py      # Baseline using the hosted Mem0 client
└── memory_library/
    ├── cli.py                 # `memory-library` command (chat / init-db)
    ├── response_generator.py  # Chat loop + ReAct agent with memory search tool
    ├── update_memory.py       # ReAct agent for add/update/delete of memories
    ├── vectordb.py            # Qdrant collection, insert, search, delete
    └── generate_embeddings.py # OpenAI embedding helper
```

## Roadmap

- Run memory updates as a background task instead of blocking the response
- Summarize long in-session transcripts instead of passing the full history every turn
- Move model names, embedding size, and thresholds into a config file
- Add logging, tracing, and error handling
- Stream responses to reduce time-to-first-token

## References

- [Mem0 paper](https://arxiv.org/abs/2504.19413) and [Mem0 on GitHub](https://github.com/mem0ai/mem0)
- [DSPy](https://dspy.ai/)
- [Qdrant](https://qdrant.tech/)
