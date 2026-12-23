# Resume Fact Checker

A Python tool that rewrites a resume bullet for a job, then flags any fact that was not in the original.

## Problem

When I first asked an LLM to improve "Built sales reports in Excel", it added "reducing manual reporting time by 4 hours per week". That was never in the original.

## How it works

1. **Rewrite:** Gemini rewrites the bullet to suit the job.
2. **Rule check:** Python flags new numbers, new capitalised words and bigger roles, such as "Led".
3. **LLM check:** Gemini compares both bullets and lists unsupported claims.

## Example

    Your bullet: Created Sales Dashboard Using Power BI
    The job: SQL POWER BI developer

    Rewrite: Developed a sales dashboard using Power BI.
    Rule flags: []
    LLM flags: []

The job asked for SQL, but the tool did not add it.

## Results

Tested on 24 examples: 12 with an invented fact and 12 honest rewrites.

| Version | Invented facts caught | False alarms |
|---|---|---|
| Rules only | 9 of 12 | 2 of 12 |
| LLM only | 12 of 12 | 0 of 12 |

The rules missed claims in ordinary words, such as "deployed". The LLM compares meaning, not just text.

## Limits

- The test set is small and the bullets are short, so the scores are only a rough guide.
- The same model rewrites and checks, so it may miss its own mistakes.

## Run it

    pip install google-genai
    set GEMINI_API_KEY=your-key
    python main.py

To score the LLM check, run `python evaluate.py`. To score the rules, use `rule_check` in place of `llm_check` in that file.

