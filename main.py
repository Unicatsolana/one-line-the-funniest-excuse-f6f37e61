import os

ENTRY = (
    "LateLine turns a disastrous morning into one funny, boss-ready excuse "
    "for being late to work: pick traffic, a cancelled train, or a toddler's "
    "missing shoe; choose believable, shameless, or 'please don't fire me,' "
    "and get a polished line to copy into chat before standup, plus a backup "
    "when your manager replies 'again?', a believability meter, and a "
    "no-repeat history so last Tuesday's flat tire never returns, all in "
    "seconds; download LateLine free today and be late with a better story."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
