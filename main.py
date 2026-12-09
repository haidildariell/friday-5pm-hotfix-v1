"""Friday 5 PM Hotfix entry generator.

Writes the chosen one-line commit message to /output/entry.txt.
Python 3 standard library only. No network, no eval/exec/spawn.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Named parts of the commit line, each carrying one fact.
SCOPE = "api"                    # subsystem the fix touches
VERB = "restore"                 # the fix action
SERVICE = "orders-service"       # what broke
DEPLOY_TIME = "4:47"             # the Friday late-hour deploy
IMPACT = "froze every checkout page"  # the concrete damage


def compose_line() -> str:
    """Build the single commit line from the named parts."""
    subject = f"fix({SCOPE}): {VERB} {SERVICE}"
    cause = f"after the {DEPLOY_TIME} deploy {IMPACT}"
    return subject + " " + cause


def validate(line: str) -> None:
    """Gate: 1-100 chars, single line, not whitespace-only."""
    assert line == line.strip(), "line has leading/trailing whitespace"
    assert line, "line is empty"
    assert "\n" not in line and "\r" not in line, "line must be single-line"
    assert 1 <= len(line) <= 100, f"line is {len(line)} chars, must be 1-100"


def main() -> None:
    line = compose_line()
    validate(line)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line + "\n", encoding="utf-8")
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
