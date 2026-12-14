"""One Line, Real Laughs: Life With AI Assistants.

Writes a single original one-liner about daily life with an AI
assistant to /output/entry.txt. Deterministic, offline, stdlib only.
"""

import os

LINE = (
    "My assistant writes my emails in seconds; I spend an hour "
    "deleting every 'delve' so my boss thinks I still work here."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE)
    except OSError:
        pass


if __name__ == "__main__":
    main()
