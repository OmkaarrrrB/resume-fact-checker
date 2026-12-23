# Resume Fact Checker

A Python tool that flags invented facts in rewritten resume bullets.

## Problem

When an LLM rewrites a resume bullet, it can invent facts, such as a number, a tool or a leadership role.

## Goal

Rewrite a resume bullet to suit a job, then flag any fact that was not in the original.

## How it works

So far, the checker uses three rules. It flags:

1. **New numbers**, such as 40%
2. **New capitalised words**, which are often tools, such as Docker
3. **Bigger roles**, such as Led or Managed

## Results

Tested on 24 examples: 12 with an invented fact and 12 honest rewrites.

| Version | Invented facts caught | False alarms |
|---|---|---|
| Rules only | 9 of 12 | 2 of 12 |

- **Missed:** claims in ordinary words, such as "deployed"
- **Flagged by mistake:** harmless changes, such as "two" to "2"

## Run it

    python evaluate.py

## Next steps

- [ ] Rewrite bullets with the Gemini API
- [ ] Add an LLM check for claims the rules miss
- [ ] Compare the results with rules only