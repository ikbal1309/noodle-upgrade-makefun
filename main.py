from pathlib import Path

# Tempering a single cold egg yolk with the instant seasoning and off-boil broth
# uses pure emulsion technique (zero extra pans or specialty ingredients) to turn
# watery packet soup into velvety, slow-simmered restaurant richness in seconds.
ENTRY = (
    "Whisk one cold egg yolk into the seasoning and slowly stream in off-boil broth "
    "until it thickens into velvety gold—a twelve-hour bowl steaming under your midnight stove light."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
