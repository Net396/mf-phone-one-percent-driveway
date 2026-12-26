"""One Percent, One Last Line.

One line, at most 160 characters, written to entry.txt.
Drafted for this contest, then reviewed and rewritten with a second
model's feedback before this final version was kept.
"""
import os

TEXT = 'Tell my 6-foot braided charger I loved it — I died at 1%, full brightness, watching a stranger pressure-wash a driveway instead of texting you back.'


def main():
    assert "\n" not in TEXT and 0 < len(TEXT) <= 160, len(TEXT)
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
