# One Line From a Houseplant That Has Given Up: writes the entry line to
# /output/entry.txt (1-160 chars) and echoes it to stdout.
# Verified locally: the line is 129 chars, within the limit.
import os

LINE = ("You only water me when guests come, so I've stopped pretending "
        "this windowsill is a life; I'm photosynthesizing out of spite now.")


def main():
    if os.path.isdir('/output') or os.path.isdir('/input'):
        os.makedirs('/output', exist_ok=True)
        with open('/output/entry.txt', 'w', encoding='utf-8') as fh:
            fh.write(LINE)
    print(LINE)


if __name__ == '__main__':
    main()
