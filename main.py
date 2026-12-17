"""Write the one-line excuse for being late to work.

Revised mechanism after the title census: alarm-union, hostage
ransom, GPS detour and snooze-lawyer shapes crowd the board, so
this uses a bureaucracy paradox instead. Security makes an
8:59 arrival sign the late register, and explaining that you
are not late yet is what makes you late. The system manufactures
the offence it records, which is ridiculous and believable at
once, and harmless to say out loud to a manager.
"""

import os

LINE = (
    "Sorry, I arrived at 8:59 — security made me sign the late "
    "register, and explaining I wasn't late yet took until 9:14."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1 to 140 characters, one line.
    # This line is 117 characters, inside the 90-140 band.
    assert 90 <= len(LINE) <= 140
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
