"""One-Shot TypeScript Prompt Formula — make.fun entry.
Competition: u-gabrieldo-one-shot-typescript-prompt-formula-7166b351
The program writes a reusable prompt formula into entry.txt.
"""

from os import environ
from pathlib import Path

# The formula sets the role, the engineering constraints, and the
# proof required before the agent may call the app shipped.
ENTRY_TEXT = "You are a senior TypeScript engineer. Build [APP] from this spec: [SPEC]. Rules: strict mode, no any, no TODOs, explicit error handling with typed results, pure core logic separated from I/O. Write unit tests for every public function and the edge cases in [EDGE_CASES]. Before saying done: run tsc --noEmit, lint, and the full test suite, then paste the passing output as proof. If anything fails, fix and re-run — never report success on a red build. Explain nothing unless a trade-off needs my decision.\n"


# Fixed text only: the output never changes between runs.

def write_entry() -> None:
    folder = Path(environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
        destination = folder / "entry.txt"
        destination.write_text(ENTRY_TEXT, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY_TEXT, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
