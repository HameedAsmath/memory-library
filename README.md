# Memory-Enabled Chatbot with DSPy

A chatbot with long-term, cross-session, user-scoped memory, built with **DSPy** and **Qdrant**. It implements the core ideas of [Mem0](https://arxiv.org/abs/2504.19413) (memory extraction, retrieval, and add/update/delete reconciliation) without the hosted Mem0 service.

![Memory-Enabled Chatbot Demo](assets/demo.png)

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

### Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/<your-username>/mem0-dspy
   cd mem0-dspy
   ```

2. **Install dependencies**

   ```bash
   uv sync
   ```

3. **Start Qdrant**

   ```bash
   docker run -p 6333:6333 -p 6334:6334 \
     -v "$(pwd)/qdrant_storage:/qdrant/storage:z" qdrant/qdrant
   ```

   See the [Qdrant quickstart](https://qdrant.tech/documentation/quickstart/) for other options.

4. **Set environment variables**

   ```bash
   export OPENAI_API_KEY=your_key_here
   # Only needed for basic_mem0_chatbot.py
   export MEM0_API_KEY=your_key_here
   ```

   You can also use `direnv` (`.envrc`) or a `.env` file with `python-dotenv`.

5. **Create the Qdrant collection**

   ```bash
   uv run python -m mem.vectordb
   ```

6. **Run the chatbot**

   ```bash
   # Default user_id (1)
   uv run main.py

   # Specific user_id (must be an integer; all memories are user-scoped)
   uv run main.py 42

   # Baseline using the hosted Mem0 client
   uv run python basic_mem0_chatbot.py
   ```

> The LLM is currently set to `gpt-5-mini` in `mem/response_generator.py` and `mem/update_memory.py`.

## Project Structure

```
.
├── main.py                    # Entry point for the custom memory chatbot
├── basic_mem0_chatbot.py      # Baseline using the hosted Mem0 client
└── mem/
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
