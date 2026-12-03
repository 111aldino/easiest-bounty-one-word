#!/usr/bin/env python3
"""The Easiest Bounty in the World — entry: exactly one word.

Candidates weighed against the judge brief (one real word; lands in one
breath; carries charge; fresh/unexpected; stands alone):
  petrichor, susurrus, saudade, sonder, apricity, psithurism,
  defenestration, limerence, ineffable, weltschmerz, murmuration, liminal
Final pick: "susurrus" — a soft whispering/rustling sound. It wins because
its sound is its meaning (it lands in one breath, literally whispered),
it is beautiful and strange without being the obvious first choice
(petrichor/sonder are too expected; apricity/psithurism need a definition
to hit; defenestration is funny but not beautiful), and it stands alone:
even a reader who has never seen it hears the hush in it.
"""

import os

WORD = "susurrus"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
