"""Rebuild the Baltimore Ravens edition of NeverSink Regular."""
from pathlib import Path
import re
from urllib.request import urlopen

SOURCE = "https://raw.githubusercontent.com/NeverSinkDev/NeverSink-Filter-for-PoE2/main/NeverSink%27s%20filter%202%20-%201-REGULAR.filter"
OUTPUT = Path(__file__).with_name("Baltimore-Ravens.filter")

# Colors run from darkest to lightest. Keeping the brightness order preserves
# the contrast between upstream text and background colors.
PALETTE = [
    (12, 10, 16), (40, 20, 68), (68, 38, 111), (107, 75, 154),
    (150, 117, 182), (193, 161, 94), (228, 202, 144), (250, 246, 255),
]
COLOR = re.compile(r"(?m)^(\s*Set(?:Text|Border|Background)Color[ \t]+)(\d+)[ \t]+(\d+)[ \t]+(\d+)")

def brightness(rgb):
    return sum(channel * weight for channel, weight in zip(rgb, (0.2126, 0.7152, 0.0722)))

def recolor(match):
    level = brightness(tuple(map(int, match.groups()[1:])))
    color = min(PALETTE, key=lambda candidate: abs(brightness(candidate) - level))
    return match[1] + " ".join(map(str, color))

if __name__ == "__main__":
    with urlopen(SOURCE, timeout=60) as response:
        base = response.read().decode("utf-8-sig")
    if "1-REGULAR" not in base or not re.search(r"^Show\b", base, re.M):
        raise ValueError("Unexpected upstream filter")
    themed, count = COLOR.subn(recolor, base)
    if not count:
        raise ValueError("No label colors found")
    OUTPUT.write_bytes(("# Baltimore Ravens edition | NeverSink Regular\n" + themed).encode())
    print(f"Updated {count} label colors")
