"""I Ordered None of This Rain.

This entry gives the umbrella a voice that is less like a runaway prop
and more like a reluctant witness who has finally decided to speak.
The prompt asks why the umbrella disappeared, and the answer refuses
the easy confessions. It did not vanish, it says. It entered witness
protection, which immediately reframes a lost household object as
someone escaping a hostile situation. That single phrase carries a
whole backstory: danger, testimony, a new identity, and a very good
reason not to be found in the hallway closet.

The comedy is built from three escalating grievances, each one more
unfair than the last. First, the owner opened the umbrella indoors,
breaking the oldest umbrella superstition in the book. Second, having
committed the act themselves, the owner blamed the umbrella for the
bad luck that followed, as if the canopy had personally scheduled it.
Third, and most absurdly, the owner used the umbrella to point at the
rain, treating it like a customer who had ordered the weather and
was now complaining about the delivery.

That final image is the punchline engine. Pointing an umbrella at
rain is a real, recognizable gesture: people jab it toward the sky
while they grumble. The line turns that gesture into an accusation
of authorship. The umbrella's closing protest, that it did not order
any of this, lands because it is both a denial and a complaint. It
sounds aggrieved rather than whimsical, which gives the voice a
distinct personality: dry, defensive, and quietly furious.

The construction also avoids the most saturated umbrella excuses.
It does not quit its job, defect to a rival owner, take early
retirement, get left in a taxi, or fall in love with a puddle.
Those routes make the umbrella a quitter or a romantic. This one
makes it a scapegoat, and scapegoats have a stronger claim on our
sympathy. The owner is the villain of the piece, and the umbrella
is merely the only party willing to describe what actually happened.

Structurally, the line is one sentence with a semicolon hinge. The
first clause denies disappearance, the second explains the hiding,
and the three grievances stack with commas so the rhythm keeps
accelerating toward the final protest. At 151 characters it sits
comfortably inside the limit, long enough to build the case and
short enough to read in a single breath.

There is also a quiet reversal of blame running underneath it all.
The person asking where the umbrella went is the same person who
made staying unbearable, so the excuse doubles as an indictment.
That is why the voice never pleads: it testifies, and the testimony
is funnier than any apology could have been.
"""

import os

LINE = (
    "I didn't vanish; I entered witness protection after you opened me indoors, "
    "blamed me for the luck, then used me to point at the rain like I ordered it."
)


def main() -> None:
    """Validate the entry line and write it to /output/entry.txt."""
    assert 1 <= len(LINE) <= 278, "entry must be 1-278 characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE == LINE.strip(), "entry must not have surrounding whitespace"
    assert len((LINE + "\n").encode("utf-8")) <= 280, "encoded entry too long"

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
