import os

# Twist: skip the obvious egg, cheese, and chili oil — charred scallion
# oil blooms the seasoning, and lemon zest lifts the smoke. No trailing newline.
LINE = "Blacken scallions in hot oil until their edges crackle sweet and smoky, bloom the seasoning in that oil, then toss glossy noodles with lemon zest and charred greens."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
