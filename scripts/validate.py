#!/usr/bin/env python3
import pathlib, re, sys
root = pathlib.Path(__file__).resolve().parent.parent
skills = sorted((root / "skills").iterdir())
readme = (root / "README.md").read_text()
errors = []
for d in skills:
    f = d / "SKILL.md"
    if not f.exists():
        errors.append(f"{d.name}: missing SKILL.md"); continue
    t = f.read_text()
    if not re.search(rf"^name: {re.escape(d.name)}$", t, re.M): errors.append(f"{d.name}: name mismatch")
    m = re.search(r"^description: (.+)$", t, re.M)
    if not m or len(m.group(1).strip()) < 40: errors.append(f"{d.name}: description too short")
    for need in ("## Workflow", "## Output", "## Avoid"):
        if need not in t: errors.append(f"{d.name}: missing {need}")
    if "\u2014" in t: errors.append(f"{d.name}: em dash found")
    if f"skills/{d.name}/SKILL.md" not in readme: errors.append(f"{d.name}: missing README link")
print(f"{len(skills)} skills checked")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("all valid")
