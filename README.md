# AI Story Critic and Writer: Reflection Pattern in Python

A small Python experiment in the reflection pattern. One model writes a short story draft, critiques it as a harsh literary critic, then rewrites it using that feedback, printing all three stages.

Full write-up: https://muhammadrauf.com/ai-story-critic-writer-reflection-python/

## Scope, read first

This is one reflection round, not a loop: the final version is never sent back to the critic and nothing verifies the rewrite improved the draft. Author, critic and rewriter are the same hardcoded model, so blind spots are shared. When the package or API key is missing, or a call fails, a mock note or error string is printed under the draft, critique and final version banners with exit zero, and an error draft is fed to the critic as the manuscript. Empty prompts are accepted. The safety boundary promised in the PRD is not in any prompt. Live model behaviour was not verified in the 2026-12-27 check because the package was unavailable.

## Features

- Three system prompts: creative author, harsh critic with named criteria, feedback embracing rewriter
- Critic criteria: pacing, tone, clarity, and adherence to the prompt, three to four bullet points
- Transparent output: draft, critique and final version printed under banners
- Command line interface with a required prompt flag

## Installation

```bash
git clone https://github.com/muhammadrauf786/AI-Story-Critic-and-Writer.git
cd AI-Story-Critic-and-Writer
pip install -r requirements.txt
python src/reflective_writer.py --prompt "Write a short story about a detective who only solves crimes involving missing socks."
```

Set OPENAI_API_KEY in your environment for a live run. Python 3.9 or newer.

## Testing

```bash
python -m unittest discover -s tests -v
```

One test exists and passed in the 2026-12-27 check. Probes that day found the same mock note under all three banners with exit zero when the package was absent, an empty prompt accepted, a missing prompt flag rejected with exit two, and with a fake model an error draft sent to the critic verbatim and empty content turned into an error string.

## Limitations

- One round only, no quality gate, no score, best version never kept
- Same model as author and critic, shared blind spots
- Failures printed as finished stories with exit zero, errors fed onward as drafts
- No prompt validation, no moderation despite the PRD promise
- Hardcoded dated model, unpinned dependency, no timeout, retry, or temperature setting
- One import test only, no fake reply tests

## Contributing

See CONTRIBUTING.md. Gate, scoring, and error handling changes need fake model reply tests first.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related AI automation work: https://muhammadrauf.com/ai-solutions/
