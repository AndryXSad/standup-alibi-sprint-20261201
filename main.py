"""Standup Alibi Sprint - make.fun entry (program/v1).

Design: this program writes exactly one original one-sentence excuse
for missing the morning standup meeting to
$MAKEFUN_OUTPUT_DIR/entry.txt (or /output/entry.txt when unset), and
nothing else. The sandbox runs it with no network; the line is baked
in as a constant, so the output is deterministic.

The line was chosen against the judge's brief, most important first:
1. Really an excuse for missing standup - the speaker missed the
   meeting because he believed standup was cancelled; the alibi is
   the whole sentence, not a joke about something else.
2. Unexpected twist - the authority the speaker trusted turns out to
   be a neighbour's parrot that learned one phrase; the reader
   expects a boss, a calendar invite or a traffic jam, not a bird.
3. Lands in one breath - setup and payoff live in the same sentence:
   the parrot says the words, and "I believed him until noon" is the
   payoff, arriving before the sentence ends.
4. Specific and concrete - a named source (the neighbour's parrot),
   the exact quoted phrase ("standup is cancelled"), and a concrete
   time ("until noon") make the scene vivid instead of vague.
5. Fresh wording - no alarm clock, no traffic, no "my dog ate",
   no Wi-Fi, no calendar auto-decline; a parrot as the unreliable
   narrator of your workday has not been made a hundred times.

The line (91 characters, 1 sentence):
    My neighbour's parrot learned to say 'standup is cancelled', and I believed him until noon.
"""

import os
import sys

LINE = "My neighbour's parrot learned to say 'standup is cancelled', and I believed him until noon."


def main() -> int:
    # Guard the gate before writing: 1-180 chars, exactly one sentence.
    # The entry must stay byte-identical to LINE; fail loudly instead of
    # silently writing a line the judge would reject if LINE is ever edited.
    if not 1 <= len(LINE) <= 180:
        print(f"entry must be 1-180 chars, got {len(LINE)}", file=sys.stderr)
        return 1
    if LINE.count(".") != 1 or not LINE.endswith("."):
        print("entry must be exactly one sentence", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
