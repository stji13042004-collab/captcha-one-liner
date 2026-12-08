"""Write one CAPTCHA one-liner to /output/entry.txt.

Standard library only, deterministic, no network or API keys.
The joke: the CAPTCHA rejects the human for solving it too cleanly,
because a real human would have failed twice and blamed the machine.
"""

import os

LINE = (
    "Incorrect. A real human would've missed that sliver of bus, "
    "failed twice, and blamed me — your competence is the red flag."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert "\n" not in LINE
    assert LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
