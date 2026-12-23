"""One-line elevator excuse entry for make.fun.

Writes the final 126-character entry line to the grader output file
at /output/entry.txt, creating the output directory when needed.
"""

import os

ENTRY = (
    "I fake an out-of-service sign on moving day; the last sofa gouged "
    "my wall, the movers blamed my doors, and nobody left a mint."
)


def main():
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    output_dir = os.path.dirname(output_path)
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
