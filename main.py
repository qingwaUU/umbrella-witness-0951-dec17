"""
The Other Eighty Percent.

Most umbrella excuses send the umbrella somewhere dramatic. It has
been left in a taxi, it has run off with a walking stick, it has
entered witness protection, or it has formally resigned from a job
that only ever happens in bad weather. Those lanes are funny, but
they are also crowded, and after enough of them the umbrella starts
to sound like a commuter with a travel itinerary. This entry takes
the opposite route. The umbrella never left the house at all. It
was exactly where a sensible umbrella should be, standing by the
door, dry, folded, and ready. The failure was not the umbrella's.
The failure belonged to a forecast, and to the person who read a
small percentage as a promise.

The setup is painfully ordinary, which is why it lands. The owner
checked a weather app in the morning, saw a twenty percent chance
of rain, and made the decision millions of people make every week.
Twenty percent sounds like no. It sounds like a rounding error, a
statistical shrug, something that happens to other postcodes. So
the umbrella stayed behind, still strapped shut, leaning by the
door in the warm and the dry, while its owner walked out carrying
nothing but confidence in a number. Then the sky did what skies
occasionally do, and the other eighty percent arrived in person.

That arithmetic is the twist the whole line hangs on. A forecast
percentage is not a slice of the day, and it is not a guarantee
that four fifths of the sky will behave. It is a probability, and
probabilities have a rude habit of coming true for somebody. The
joke quietly reframes the missing eighty percent as a character
waiting outside, something the owner has now gone to meet face to
face, without any of the equipment designed for the meeting. The
umbrella does not need to invent an adventure. The adventure came
to the owner, poured on the owner, and soaked the owner, while
the one object that could have helped watched from indoors.

The final word does a lot of the comic work. Ending on the word
personally turns a wet walk home into a formal introduction, as if
the owner had not merely been rained on but had kept an appoint-
ment. It suggests a handshake with the weather, a one-to-one
encounter, no intermediaries and certainly no canopy. That little
flash of ceremony makes the soaking sound both inevitable and
self-inflicted. The umbrella's tone stays dry in every sense. It
is not apologising, because it has nothing to apologise for. If
anything, it sounds faintly smug, the way any ignored expert
sounds when events prove the expert right.

Concrete detail keeps the line from floating away into a general
gripe about forecasts. The strap matters. An umbrella left open in
a hallway would be a different story, but an umbrella strapped
shut is one that was never even considered. The door matters too,
because the door is the exact border between the decision and its
consequence. On one side of it, the umbrella stands dry and
vindicated. On the other side, the owner discovers that twenty
percent, given enough clouds, is plenty. Anyone who has ever
trusted an app over a grey sky recognises that doorway, and
recognising it is most of the laugh.

There is also a gentle lesson about how probability misleads
without ever lying. The app did not say it would not rain. It
said rain was unlikely, and unlikely things happen on schedule
for someone, somewhere, every single day. The owner simply
volunteered to be that someone, dressed for the forecast they
wanted rather than the weather they got. The umbrella, telling
the story afterwards, gets to be both witness and punchline. It
did not vanish in the rain, because it was never in the rain.
That denial at the start clears away the usual mystery and
replaces it with a much more embarrassing explanation.

Formally, the entry is a single English line spoken in the
umbrella's own voice, comfortably inside the two hundred and
eighty character gate. It needs no second sentence, because the
cause, the mistake, and the soaking all fit into one breath. The
dash in the middle is the hinge: everything before it is the
accusation the owner presumably made, and everything after it is
the umbrella calmly correcting the record. Running this module
validates that line, writes it to entry.txt in the output
directory, and prints it, so the excuse arrives exactly as
written, dry, strapped shut, and waiting by the door. Next time
the app says twenty percent, perhaps take the umbrella anyway;
the other eighty percent is always happy to meet someone new.
"""

import os

ENTRY = (
    "I didn't vanish in the rain \u2014 your weather app said 20%, "
    "so you left me strapped shut by the door and went out to meet "
    "the other 80% personally."
)

MAX_CHARS = 280


def validate(entry):
    """Check that the entry obeys the one-line excuse format.

    The entry must be a string of between one and MAX_CHARS
    characters, occupy a single line, carry no surrounding
    whitespace, and end with a full stop.
    """
    assert isinstance(entry, str), "entry must be a string"
    assert 1 <= len(entry) <= MAX_CHARS, "entry length out of range"
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry has surrounding whitespace"
    assert entry.endswith("."), "entry must end with a period"
    return entry


def output_dir():
    """Return a writable directory for the entry file.

    The MAKEFUN_OUTPUT_DIR environment variable wins when set,
    otherwise the default is /output. If that directory cannot be
    created or written to, fall back to a local output/ directory
    under the current working directory. Writability is probed
    with a small temporary file before the directory is trusted.
    """
    candidates = [os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output",
                  os.path.join(os.getcwd(), "output")]
    for candidate in candidates:
        try:
            os.makedirs(candidate, exist_ok=True)
            probe = os.path.join(candidate, ".write-probe")
            with open(probe, "w", encoding="utf-8") as handle:
                handle.write("ok")
            os.remove(probe)
            return candidate
        except OSError:
            continue
    raise OSError("no writable output directory found")


def main():
    """Validate the entry, write it to entry.txt, and print it."""
    entry = validate(ENTRY)
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    print(entry)


if __name__ == "__main__":
    main()
