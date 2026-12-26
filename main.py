import os

ENTRY = (
    "Simmer 750ml chicken stock 5min with 1 tbsp miso, 2 tsp soy, "
    "garlic+ginger; cook 100g ramen noodles 2min; top 6.5-min egg, "
    "scallions, corn, chili oil; trick: 1 tsp butter fakes rich tonkotsu."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 195
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
