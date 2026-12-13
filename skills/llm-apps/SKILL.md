---
name: llm-apps
description: Use when building an app on a large language model: a chatbot over documents (RAG), an AI agent, or a summariser.
---

# LLM Apps & RAG Chatbots

## When to use
- Building a chatbot that answers from the user's own documents or data.
- Adding LLM features (summarise, draft, classify) to an app.

## Workflow
1. Define the job: what the user asks, what knowledge it may use, and what it must never invent.
2. For RAG: chunk documents (300–800 tokens, with overlap), embed them, store in a vector index, and retrieve the top 3–5 chunks per question.
3. Ground every answer in the retrieved chunks: cite the source, and say 'I don't know' when nothing relevant was retrieved.
4. Keep the system prompt short and explicit: role, sources, format, and what to refuse.
5. Evaluate on real questions, including ones with no answer in the docs — the 'I don't know' case is the test that matters.
6. Protect keys in a vault, set cost limits, and log prompts/outputs for debugging.

## Deliverable
- A working chatbot/app with a README (how to run, how to add documents).
- An evaluation note: test questions, what it got right, where it hallucinated.

## Pitfalls
- Letting the model answer from memory when the docs do not cover it — the classic RAG hallucination.
- Chunks too big or too small, so retrieval returns junk.
- No evaluation — shipping a chatbot nobody tested.

## Tools
- OpenAI/Anthropic/Gemini APIs, embeddings, FAISS/Chroma, Streamlit for demos.
