# Rollback Time Travel — Friday-deploy one-liner for make.fun.
#
# makefun anchor 7b3dbd730f4d64f624ab794c6a13f88467c7bda9 round 34832646
#
# Territory: rollback as failed time travel — undoing a Friday deploy
# still costs the weekend. The line won an eight-candidate table and a
# two-order duel against five stock archetypes (see DUEL.md): time
# travel that does not save you, with an exhausted-arrival payoff.
#
# Output contract: one UTF-8 line, 1-140 characters, emitted to
# $OUTPUT_DIR/entry.txt (default /output/entry.txt).
import os

LINE = (
    "A Friday rollback is just time travel where you arrive exhausted "
    "and still have to fix everything."
)
LIMIT = 140


def gate(line):
    """Return the line iff it is one non-empty line within the cap."""
    assert line.strip(), "empty entry"
    assert "\n" not in line and "\r" not in line, "not a single line"
    assert 1 <= len(line) <= LIMIT, f"{len(line)} chars over the 140 gate"
    return line


if __name__ == "__main__":
    # 98 characters: the joke lands without padding.
    target = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(gate(LINE))
    print(LINE)
