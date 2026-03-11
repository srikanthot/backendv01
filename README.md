# Voice RAG Assistant (Python)

> A **voice / realtime** assistant over RAG: speak a question, get a spoken, grounded answer. Streaming speech-to-text → retrieval → LLM → text-to-speech, with citations surfaced alongside.

![status](https://img.shields.io/badge/status-active%20build-orange) ![focus](https://img.shields.io/badge/focus-voice%20%2F%20realtime-6E56CF) ![python](https://img.shields.io/badge/python-3.11-blue) ![license](https://img.shields.io/badge/license-MIT-lightgrey)


---

## Why this exists

Hands-busy users — a technician on the floor, a driver, a clinician — can't type. A realtime voice loop over a grounded knowledge base is a natural, high-impact interface, and a distinct 2026 AI-engineering skill.

## Architecture

```mermaid
flowchart LR
    MIC[Mic] --> STT[Streaming STT]
    STT --> RAG[Retrieval + grounded LLM]
    RAG --> TTS[Streaming TTS]
    TTS --> SPK[Speaker]
    RAG --> CITE[Citations shown on screen]
```

## Status
- **Implemented:** a reference RAG API (Microsoft Agent Framework, hybrid retrieval, managed identity) that provides the grounded answers.
- **Focus (this repo):** the realtime voice loop — streaming STT → RAG → TTS with low latency (Azure/OpenAI realtime), barge-in, and on-screen citations.

## Quickstart
```bash
cp .env.example .env
pip install -r requirements.txt
python -m app.realtime   # opens the voice loop
```

## Roadmap
- Barge-in / interruption handling; latency budget < 1s round trip.
- Telephony demo (inbound call → voice RAG).

---
