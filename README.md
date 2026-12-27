# Agentic Debate Simulator: Multi Agent Debate

A small Python debate arena. A PRO agent and a CON agent trade one paragraph arguments for a set number of rounds, then a Judge agent reads the transcript and declares a winner.

Full write-up: https://muhammadrauf.com/multi-agent-debate-python-llm-judge/

## Honest scope, read first

The debaters never receive the topic. Their prompt contains only a fixed persona and the transcript, so round one argues about nothing in particular and the subject drifts from there. Only the Judge receives the topic. Personas are hardcoded, despite older text promising dynamic configuration; there is no flag or config for them. If the model package is missing, every turn and the verdict print the same error sentence and the program exits zero. API errors, empty choices, and empty content become AI Error sentences appended to the transcript as arguments, so the opponent rebuts an error and the Judge weighs it. Empty topic, zero rounds, and negative rounds are accepted, and the Judge still verdicts an empty transcript. The Judge function never checks the API key; it relies on a debater call setting the library global first. There is no scoring rubric, no tie option, no structured verdict, and CON always speaks last, so position bias is built in. Transcript text enters the Judge prompt as trusted text. Rounds have no upper bound, the transcript is printed but never saved, the model name is hardcoded and dated, and the dependency is unpinned. The single test only checks that two functions exist. Live model behaviour was not verified in the 2026-12-27 check; fake model replies captured prompts and forced failures.

## Features

- Turn based PRO and CON argument exchange
- Shared transcript passed to each debater
- Judge verdict with two sentence justification
- Configurable topic and round count on the command line

## Installation

```bash
git clone https://github.com/muhammadrauf786/Agentic-Debate-Simulator.git
cd Agentic-Debate-Simulator
pip install -r requirements.txt
python src/debate_arena.py --topic "Should AI development be paused for 6 months?" --rounds 3
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One import test exists. Probes on 2026-12-27 verified: debater prompt contains persona and transcript but no topic, missing package prints error arguments and error verdict with exit zero, empty topic and zero or negative rounds accepted with a verdict, empty choices and empty content become AI Error arguments, Judge never checks the key.

## Limitations

- Debaters never receive the topic, subject drifts
- Personas hardcoded, no configuration despite older claims
- Model failures become arguments, exit zero
- No input validation for topic or rounds, no round cap
- Judge has no rubric, tie, or structured verdict, CON speaks last
- Transcript not saved, injection surface in Judge prompt
- Hardcoded dated model, unpinned dependency, one import test

## Contributing

See CONTRIBUTING.md. Topic delivery, failure exits, and judge rubric come before features.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
