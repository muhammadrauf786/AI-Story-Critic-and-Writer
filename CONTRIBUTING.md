# Contributing

Thanks for your interest in AI Story Critic and Writer.

## Setup

- Python 3.9 or newer
- pip install -r requirements.txt
- python -m unittest discover -s tests -v

## Process

- Open an issue first for critic criteria, gate, or prompt changes.
- Errors must stay errors. Never feed an error string to the critic as a draft.
- Add tests with fake model replies: failures, empty content, empty prompts, gate scoring.
- Use synthetic prompts only. Never commit API keys.
