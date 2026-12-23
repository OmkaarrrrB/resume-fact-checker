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
| LLM only | 12 of 12 | 0 of 12 |

The rules missed claims in ordinary words, such as "deployed". The LLM caught them because it compares meaning, not just text.

This is a small test set with short bullets, so the scores are only a rough guide.

## Run it

    pip install google-genai
    set GEMINI_API_KEY=your-key
    python evaluate.py

This scores the LLM check. To score the rules, use `rule_check` in place of `llm_check` in `evaluate.py`.

## Next steps

- [ ] Join the rewriter and the checks in one program
- [ ] Test the checks on real LLM rewrites