# Multi-Agent Debate Arena (Agentic Debate Simulator)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
The Agentic Debate Simulator demonstrates a multi-agent system where two AI personas with opposing viewpoints debate a specific topic. They exchange arguments turn-by-turn for a configured number of rounds. Afterwards, a third "Judge" agent evaluates the transcript and declares a winner based on logic and persuasiveness.

## Features
- **Multi-Agent Orchestration:** Manages the conversational context between multiple distinct LLM instances.
- **Dynamic Personas:** Configurable system prompts to create unique debate scenarios.
- **Automated Judging:** Uses an impartial evaluator agent to determine the victor.

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the simulator with a specific topic:
```bash
python src/debate_arena.py --topic "Should AI development be paused for 6 months?" --rounds 3
```
