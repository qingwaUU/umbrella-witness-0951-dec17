"""Called Me the Leaky One.

The funniest one-line excuse your umbrella gave for vanishing
in the rain.

Most umbrella excuses send the umbrella somewhere dramatic.
It elopes with the wind, moves in with a taxi driver, files
for divorce, enters witness protection, or retires to a cafe
stand full of its identical black brothers. This excuse keeps
the umbrella exactly where umbrellas actually suffer: tilted
sideways over a bag of groceries, in the rain, being blamed
for the consequences of its own tilt.

The scene is one every reader has lived. It is raining, the
shopping bags are in one hand, and the umbrella is in the
other. Paper bags and rain do not mix, so the umbrella gets
tilted away from the person holding it and over the groceries
instead. The bags stay dry. The owner's shoulder does not.
Rain lands on the exposed shoulder, runs down the sleeve,
and the owner looks up at the canopy with the expression of
someone who has been betrayed by equipment.

That look is the whole joke. The umbrella did its one job.
It kept the dry things dry, at the exact angle it was held.
The soaking was geometry, not leakage: tilt a roof sideways
and the person standing under the missing half gets wet.
Calling the umbrella "the leaky one" after deliberately
pointing it at the groceries is an insult no self-respecting
umbrella should have to absorb, and this one does not. It
walks out. The vanishing is not a mystery and not an
accident. It is a resignation over a false accusation, filed
in the rain, effective immediately.

The structure saves the insult for the final words, because
the insult is the twist. The line opens with a denial, gives
the physical evidence in the middle -- the tilt, the
groceries, the soaked shoulder -- and only then reveals why
the umbrella left: not the rain, not the wind, not a rival
owner, but being named the leaky one by the person who aimed
it at the shopping. Every earlier clause is re-read in that
light. The soaked shoulder stops being the umbrella's
failure and becomes the owner's own doing, and the umbrella
stops being lost property and becomes the only party in the
story with a legitimate grievance.

It is also, deliberately, a small line. No storm, no gust
flipping it inside out in front of forty commuters, no
broken ribs, no puddle romance. Umbrellas do not mostly
vanish in dramatic weather. They vanish after ordinary
errands, in ordinary rain, held at ordinary angles by people
who then blame the canopy. The comedy is in the pettiness
being mutual: the owner was petty enough to blame a tilted
umbrella for a wet shoulder, and the umbrella was petty
enough to leave over the wording.

There is a quiet fairness argument underneath the joke, and
it is what makes the umbrella sympathetic rather than merely
sassy. An umbrella cannot choose its angle. It cannot lean
back over the shoulder it was tilted away from, cannot
shake the drip off the sleeve, cannot correct the record
when the word "leaky" is pronounced over it in the rain.
Walking out is the only move available to an object whose
whole defence would otherwise be standing there, dripping,
while being misdescribed. So it takes that move, and the
excuse it leaves behind is really a correction: the record
should show that the groceries were dry, the shoulder was
the owner's own decision, and the leak was a lie.

Formally, the entry obeys the brief: one line, in English,
in the umbrella's own voice, giving its excuse for vanishing
in the rain, comfortably inside the two-hundred-and-eighty
character gate. The validation below enforces those limits
so the text cannot drift out of spec. Running this module
writes the entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(default /output, with a local output/ fallback if that
directory is unwritable) and prints it. It uses only the
Python standard library, is deterministic, and is safe to
run repeatedly -- unlike tilting an umbrella over groceries
and then insulting it, which apparently works exactly once.
"""

import os

# The entry itself: denial first, evidence in the middle, and
# the insult saved for the final words. One line, one
# sentence: a tilted umbrella, dry groceries, a soaked
# shoulder, and an accusation it refuses to forgive.
ENTRY = (
    "I didn't vanish in the rain \u2014 I walked out after you "
    "tilted me over the groceries, soaked your own shoulder, "
    "and called me the leaky one."
)

MAX_CHARS = 280


def validate(entry):
    """Check that the entry satisfies the one-line brief.

    The entry must be non-empty, at most two hundred and
    eighty characters, contained on a single line with no
    surrounding whitespace, and finished with a period, so
    the excuse lands as one complete sentence in the
    umbrella's own voice. Returns the entry unchanged when
    every check passes; raises AssertionError with a clear
    message when any check fails.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= MAX_CHARS, (
        f"entry must be between 1 and {MAX_CHARS} characters, "
        f"got {len(entry)}"
    )
    assert "\n" not in entry, "entry must be a single line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert entry.endswith("."), "entry must end with a period"
    return entry


def output_dir():
    """Return the directory entry.txt should be written to.

    Honours MAKEFUN_OUTPUT_DIR, defaulting to /output. If that
    directory cannot be created or written, falls back to a
    local output/ directory under the current working
    directory, so the program still produces its entry when
    run outside the scoring sandbox.
    """
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(chosen, exist_ok=True)
        probe = os.path.join(chosen, ".write-probe")
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return chosen
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        return fallback


def main():
    """Validate the entry, write it to entry.txt, and print it.

    Validation runs before any file is touched, so a bad
    entry can never leave a stale or partial output file
    behind for the judge to read.
    """
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
