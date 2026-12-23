
import json

from rules import rule_check

with open("examples.json") as file:
    examples = json.load(file)

caught = 0          # invented facts the rules found
invented_total = 0  # examples with an invented fact
false_alarms = 0    # honest rewrites flagged by mistake
clean_total = 0     # honest examples

for no, example in enumerate(examples, start=1):
    rewrite = example["rewrite"]
    flags = rule_check(example["original"], rewrite)

    if example["invented"]:
        invented_total += 1
        if flags:
            caught += 1
        else:
            print(f"MISSED #{no}: {rewrite}")
    else:
        clean_total += 1
        if flags:
            false_alarms += 1
            print(f"FALSE ALARM #{no}: {rewrite} {flags}")

print(f"\nCaught: {caught} of {invented_total}")
print(f"False alarms: {false_alarms} of {clean_total}")