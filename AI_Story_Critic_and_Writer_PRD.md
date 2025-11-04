# Product Requirements Document (PRD)

**Project Title:** Self-Reflective Writing Agent (AI Story Critic and Writer)
**Category:** Python - AI Agents & Orchestration
**Target Audience:** Writers, Content Creators.

## 1. Executive Summary & Objective
The Self-Reflective Writing Agent implements an iterative generation-critique loop. It writes a first draft of a short story (or article) based on a prompt, immediately passes it to a "Critic" persona to evaluate for flaws, and then uses that feedback to autonomously rewrite and improve the draft.

## 2. Core Features & Capabilities
- **Draft Generation:** Writes an initial creative draft based on a user prompt.
- **Autonomous Critique:** Analyzes the draft against specific criteria (e.g., pacing, tone, clarity).
- **Refinement Loop:** Incorporates the critique to generate a polished final version.
- **Comparison Output:** Displays the v1 draft, the critique, and the v2 final version.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `openai`, `argparse`

### 3.1 Required Directory Structure
```text
AI_Story_Critic_and_Writer/
├── AI_Story_Critic_and_Writer_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── reflective_writer.py
└── tests/
    └── test_reflective_writer.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** AI Content Generation Workflow.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for AI Story Critic`.
  - **Commit 2:** Message: `Implement v1 drafting and critique generation`.
  - **Commit 3:** Message: `Add v2 refinement loop based on feedback`.

## 5. Security & Edge Cases
- **Content Moderation:** Standard OpenAI moderation guidelines apply; the prompt should enforce SFW boundaries.
