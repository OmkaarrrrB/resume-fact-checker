from llm import llm_check, rewrite_bullet
from rules import rule_check

# Ask for a bullet and a job
bullet = input("Your bullet: ")
job = input("The job: ")

# Rewrite the bullet, then check it in two ways
rewrite = rewrite_bullet(bullet, job)
rule_flags = rule_check(bullet, rewrite)
llm_flags = llm_check(bullet, rewrite)

# Show the results
print("\nRewrite:", rewrite)
print("Rule flags:", rule_flags)
print("LLM flags:", llm_flags)