"""Not Seating You Two Together Again.

A one-sentence excuse spoken by the bus itself, not by Marta.
The bus remembers Daniel boarding at Elm at 8:03, the ring he
never gave back still on his hand, and it remembers the
March 14 incident report filed after Marta and Daniel were
seated together once before. This time the bus drives past
rather than repeat that morning. One sentence only, because
a bus with a long memory does not need a second one to
explain why it kept its doors closed and rolled on.
"""

import os

SENTENCE = (
    "Sorry, Marta — at 8:03 your ex Daniel got on at Elm still wearing "
    "the ring he never gave back, and after the March 14 incident report "
    "I am not seating you two together again."
)


def emit(sentence):
    """Deliver the bus's single sentence to the grader and to stdout."""
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(sentence + "\n")
    print(sentence)


def main():
    emit(SENTENCE)


if __name__ == "__main__":
    main()
