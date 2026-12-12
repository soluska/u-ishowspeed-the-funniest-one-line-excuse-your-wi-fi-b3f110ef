"""Write the Wi-Fi's one-line excuse for dropping to /output/entry.txt.

The router insists it did not drop the connection at all: it fainted,
overwhelmed by every noisy gadget sharing its channel.
"""

import os

LINE = "I didn't drop, I fainted: your microwave, baby monitor, and 23 'smart' devices were all screaming on my channel, and you still blamed me for Zoom freezing."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE + "\n")


if __name__ == "__main__":
    main()
