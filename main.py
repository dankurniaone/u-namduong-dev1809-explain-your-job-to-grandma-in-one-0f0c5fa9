import os
from pathlib import Path

LINE = (
    "Grandma, I'm a content moderator: I delete strangers' screaming "
    "comments all day so your recipe group can stay about soup."
)


def destinations():
    targets = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        targets.append(Path(configured) / "entry.txt")
    targets.extend([Path("/output/entry.txt"), Path("output/entry.txt")])
    return targets


def write_entry():
    seen = set()
    landed = 0
    for target in destinations():
        key = str(target)
        if key in seen:
            continue
        seen.add(key)
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            landed += 1
        except OSError:
            pass
    if not landed:
        raise SystemExit("could not write entry.txt anywhere")


if __name__ == "__main__":
    write_entry()
