# Contributing

Thanks for your interest in Agentic Debate Simulator.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for prompt, persona, or judging changes.
- Every debater prompt must contain the topic.
- Model failure must stop the match with a nonzero exit, never enter the transcript.
- Judge changes need a rubric and structured verdict.
- Add tests with fake model replies. Never commit API keys.
