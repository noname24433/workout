"""Rebuild workout_plan.md from the plan stored inside index.html."""
import json
import re
from pathlib import Path

here = Path(__file__).parent
html = (here / "index.html").read_text(encoding="utf-8")
plan = json.loads(re.search(r'<script type="application/json" id="plan">(.*?)</script>', html, re.S).group(1))
names = plan["muscles"]

out = ["# Workout Plan", "", "Dumbbells, bands and bodyweight. 6 days a week.", ""]
for i, day in enumerate(plan["days"], 1):
    out += [f"## Day {i}: {day['title']}", ""]
    if not day["ex"]:
        out += ["Full rest. A walk is fine.", ""]
        continue
    out += ["| Exercise | Sets x reps | Rest | Main muscles |", "|---|---|---|---|"]
    for e in day["ex"]:
        label = e["n"] + (" (abs)" if e.get("abs") and day["tab"] != "Abs" else "")
        muscles = ", ".join(names[m] for m in e["main"])
        out.append(f"| {label} | {e['s']} x {e['r']} | {e['rest']}s | {muscles} |")
        if "alt" in e:
            a = e["alt"]
            muscles = ", ".join(names[m] for m in a["main"])
            out.append(f"| or {a['n']} (needs a {a['kit'].lower()}) | {a['s']} x {a['r']} | {a['rest']}s | {muscles} |")
    out.append("")
out += ["## How to run this plan", ""]
out += [f"- **{title}:** {text}" for title, text in plan["rules"]]
(here / "workout_plan.md").write_text("\n".join(out) + "\n", encoding="utf-8")
print("workout_plan.md updated")
