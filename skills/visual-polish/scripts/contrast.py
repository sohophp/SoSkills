"""Compare opaque sRGB pairs without rounding before threshold checks."""
import argparse
import re


def luminance(color):
    if not re.fullmatch(r"#[a-fA-F0-9]{6}", color):
        raise argparse.ArgumentTypeError("expected opaque #RRGGBB")

    def linear(i):
        c = int(color[i:i+2], 16) / 255
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    return sum(w * linear(i) for w, i in zip((0.2126, 0.7152, 0.0722), (1, 3, 5)))


def ratio(pair):
    low, high = sorted(pair)
    return (high + 0.05) / (low + 0.05)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("before", nargs=2, type=luminance, metavar="HEX")
    parser.add_argument("--after", nargs=2, type=luminance, metavar="HEX")
    parser.add_argument("--minimum", choices=("3", "4.5", "7"), default="4.5")
    args = parser.parse_args()
    for label, pair in (("before", args.before), ("after", args.after)):
        if pair:
            value = ratio(pair)
            comparison = ">=" if value >= float(args.minimum) else "<"
            print(f"{label} ~{value:.5f}:1 ({comparison} {args.minimum}:1)")


if __name__ == "__main__":
    main()
