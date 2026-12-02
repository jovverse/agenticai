# BDA403-6N – Agentic AI Laboratory Experiments

**Student Name:** Jovana Lijo  
**Register Number:** 24215212  
**Class:** 6BDA (B.Sc. Data Science)  
**Institution:** School of Sciences, CHRIST (Deemed to be University), Delhi NCR Campus  

---

## Overview
This repository contains the independent laboratory implementations, prompt engineering configurations, Python source code, and evaluation documentation for **BDA403-6N – Agentic AI (Introduction to AI Agents and Large Language Models)**.

---

## Repository Structure
* `Lab-1/` — Persona definition, system instructions, constraints, 5-prompt test logs, iterative refinements, and screenshots for the **DataPrep Mentor** Custom GPT.
* `Lab-2/` — Python script, requirements file, Google Colab notebook, and execution screenshots implementing single-turn and multi-turn OpenAI Chat Completions with conversational memory and exception handling.

---

## Lab 1: Building a Custom GPT Assistant
* **Objective:** Design and refine a domain-specific AI assistant using structured system instructions, behavioral constraints, and output formatting rules.
* **Implementation:** Built **DataPrep Mentor**, an interview preparation coach for Data Science students that uses Socratic questioning rather than giving immediate copy-paste answers.
* **Key Learning Outcomes:**
  * Structured system prompts (`Role`, `Objectives`, `Constraints`, `Expected Output`) prevent response drift.
  * Iterative testing across edge cases (e.g., direct code-dump requests and off-topic queries) is essential to enforce guardrails.

---

## Lab 2: OpenAI API Integration with Python
* **Objective:** Build a programmatic conversational AI assistant using Python and the `openai` SDK with secure credential management, memory retention, and robust error handling.
* **Key Features Implemented:**
  1. **Secure Credential Handling:** Reads `OPENAI_API_KEY` from Google Colab `userdata` secrets or local `.env` environment variables without hardcoding secrets.
  2. **Single-Turn vs. Multi-Turn Modes:** Demonstrates stateless API calls alongside stateful conversations where message history (`system`, `user`, `assistant` roles) is maintained via a sliding memory window.
  3. **Exception Handling:** Gracefully catches `AuthenticationError`, `RateLimitError`, `APIConnectionError`, and general `APIError` exceptions.

### Execution Procedure
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/jovverse/agenticai.git](https://github.com/jovverse/agenticai.git)
   cd agenticai/Lab-2
