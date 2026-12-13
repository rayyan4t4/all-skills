---
name: prompt-engineering
description: Use when writing or improving a prompt for an LLM: system prompts, instructions, or getting better outputs.
---

# Prompt Engineering

## When to use
- An AI's output is vague, wrong, or inconsistent and the prompt needs fixing.
- Writing a system prompt or a reusable prompt template.

## Workflow
1. Give the model a role, a task, and a format: who it is, what to do, and what the answer should look like.
2. Be specific: inputs, constraints, edge cases, and examples of good output beat long vague instructions.
3. Show, don't just tell: 1–3 examples (input → output) fix formatting and tone faster than rules.
4. Ask for reasoning or a plan before the final answer when the task is complex; ask for sources when facts matter.
5. Iterate one change at a time on the same test inputs, and keep the version that wins.
6. Test the prompt on hard cases (ambiguous input, missing data, adversarial requests), not just easy ones.

## Deliverable
- The improved prompt (system + user template) plus before/after examples.
- A note on what was tested and what still fails.

## Pitfalls
- A 500-word prompt that contradicts itself; shorter and clearer usually wins.
- No examples — the model guesses the format.
- Testing only on easy inputs, then being surprised in production.
