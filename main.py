#!/usr/bin/env python3
"""Write the handover entry text to /output/entry.txt (deterministic)."""
import os

ENTRY = """Job: Card for a customer's grandmother on her 90th birthday.
Half: "Happy 90th, Gran. Ninety years of your kitchen table, your stories, and jokes we pretend not to love. You taught me to bake standing on a chair..."
Note: "Customer said: make her laugh, not cry. Grandad died in March: never write 'both of you' or 'old'. She calls the sender 'my small shadow' - sign exactly that. Party Sunday 2pm, card read aloud, keep under 80 words. Lilies make her sneeze; say roses, ordered for 40."
Marks: with note 10/10, without note 3/10.
Person took: the with-note work.
Score: 7
"It knew the one line that would have hurt."
7 - GRAN-90
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
