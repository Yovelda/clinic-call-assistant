# Clinic Call Assistant – AI-Powered CLI

This project simulates a clinic phone assistant that analyzes a call transcript and returns a structured JSON summary.

The tool classifies the caller’s intent, extracts key personal details, summarizes the request, and flags urgency when needed.

---

## How I Approached the Problem

I approached this task as a **real-world product feature**, not just a technical exercise.

My first step was to deeply understand the problem and the expected behavior of the system.  
For that, I used **OpenAI (ChatGPT)** as my primary thinking tool — to clarify requirements, edge cases, and expected outputs.

Once the logic and expectations were clear, I moved into implementation while keeping the system:
- Simple
- Modular
- Easy to reason about
- Easy to extend

I structured the project so that each responsibility is clearly separated:
- Prompt definition
- AI interaction
- Data extraction & validation
- CLI interface

This allows the AI logic to be reused later in a different interface (API / UI) without rewriting core logic.

---

## AI Tools Used (and How)

I intentionally combined **two AI tools** during development:

### OpenAI (ChatGPT)
- Used for:
  - Understanding ambiguous requirements
  - Debugging environment and dependency issues
  - Designing and refining prompts
  - Reasoning about edge cases (missing DOB, urgency detection, invalid input)

### Claude Code
- Used after defining clear prompts and goals
- Helped me:
  - Generate clean, readable Python code
  - Organize the project structure
  - Improve clarity and maintainability of the CLI flow

My workflow is usually:
**Think & reason with ChatGPT → implement cleanly with Claude Code**

---

## Project Architecture

The project is intentionally modular:

- `prompt.py` – Defines the system prompt and builds the user prompt
- `llm.py` – Handles the OpenAI API call
- `schema.py` – Defines the structured output (JSON schema)
- `extract.py` – Orchestrates extraction and validation
- `main.py` / `__main__.py` – CLI entrypoint (`python -m clinic_assistant`)
- `examples/` – Sample call transcripts for testing

This structure reflects clean architecture and separation of concerns.

---

## Output Format

The program outputs **valid JSON**, for example:

```json
{
  "intent": "urgent_medical_issue",
  "name": "Sarah Cohen",
  "dob": "1988-03-12",
  "phone": "310-555-2211",
  "summary": "Caller is experiencing worsening chest pain and needs to see a doctor urgently.",
  "urgency": "high"
}

## What I Would Improve With More Time 

With more time, I would focus on improving robustness and usability:

1. **Reliability & Safety**
   - Stronger schema enforcement and validation of LLM output
   - Better retry and error-handling logic for API failures or quota limits

2. **Testing & Coverage**
   - Unit tests for extraction and normalization logic
   - Additional edge cases (missing fields, ambiguous urgency, noisy transcripts)

3. **Optional Visual Demo**
   - I’m very visually oriented, and with more time I would add a small UI to demonstrate how the structured output could be presented in a real clinic workflow.
   - The CLI would remain the core interface, with the UI acting only as an optional demo layer.
   
---
## Setup & Execution

Requirements: Python 3.10+ and an OpenAI API key with active billing.

Environment Setup: Create and activate a virtual environment, install dependencies, and configure the OpenAI API key via an environment variable or a .env file created from .env.example.

Running the CLI: Execute the tool using either a transcript file (e.g., from the examples/ directory) or by passing raw transcript text directly as a command-line argument.

Output: The CLI prints valid JSON to stdout, suitable for downstream systems.