"""Toddler one-line negotiation entry.

Three fresh variants were drafted and self-graded pairwise against the
judging criteria in order:
  1. A toddler negotiating (bedtime / vegetables / one more story).
  2. Real toddler voice, rhythm, logic and phrasing, not adult baby-talk.
  3. Lands in one read.
  4. Fresh, not stock.
  5. One line, at most 120 characters, no padding.

Variants:
  V1: Five peas, no, three peas, and you eat the round one that rolled
      under my cup.
  V2: I'm not sleepy, my eyes are, so they can close while you read one
      more story.
  V3: Two more minutes, then I sleep fast, but count slow, okay? Slow
      counting is longer.

Self-grade: V1 wins criterion 1 outright -- it is an explicit counteroffer
(five peas revised down to three mid-sentence) that also reassigns the
escaped pea to the parent, while V2 and V3 only plead for an exception or
an extension. On criterion 2, V1's self-correction and the concrete cup
sound like a real toddler; V2's split-self logic risks reading as adult
wit and V3's slow-counting line is close to an aphorism. V1 also lands in
one read as a single visible scene, whereas V2 needs parsing and V3 saves
its point for a second sentence. The pea that rolled under the cup is a
specific, fresh detail rather than a stock sleepy-eyes or slow-count joke.
All three fit the length gate, and V1 carries no padding, so V1 is chosen.
"""

import os

LINE = (
    "Five peas, no, three peas, and you eat the round one "
    "that rolled under my cup."
)


def main() -> None:
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip() and LINE, "entry must not be padded"
    assert 1 <= len(LINE) <= 120, f"entry length {len(LINE)} outside 1-120"

    targets = [os.path.join("output", "entry.txt"), "entry.txt"]
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        targets.append(os.path.join("/output", "entry.txt"))

    written = []
    for target in targets:
        try:
            parent = os.path.dirname(target)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(target, "w", encoding="utf-8") as handle:
                handle.write(LINE + "\n")
            written.append(target)
        except OSError:
            continue

    assert written, "could not write entry.txt anywhere"
    print(LINE)
    print(f"{len(LINE)} characters, written to: {', '.join(written)}")


if __name__ == "__main__":
    main()
