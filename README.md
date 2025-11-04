# Self-Reflective Writing Agent (AI Story Critic and Writer)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
This tool demonstrates an iterative generation-critique loop. The AI acts first as an Author, writing a draft based on your prompt. Then, it shifts personas to become a harsh, analytical Critic, finding flaws in pacing, tone, and logic. Finally, it uses that critique to rewrite a polished final version of the text.

## Features
- **Multi-Persona Workflow:** Leverages different system prompts (Author vs Critic) to simulate an editorial review process.
- **Autonomous Refinement:** Iteratively improves text quality without needing human-in-the-loop for the second pass.
- **Transparent Output:** Prints the Draft, the Critique, and the Final Version so users can see the AI's "thought process".

## Setup
1. `pip install -r requirements.txt`
2. Set your `OPENAI_API_KEY` in your environment.

## Usage
Run the script with a creative prompt:
```bash
python src/reflective_writer.py --prompt "Write a short story about a detective who only solves crimes involving missing socks."
```
