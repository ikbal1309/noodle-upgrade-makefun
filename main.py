from pathlib import Path

# Boiling a single fridge-cold egg for exactly six and a half minutes delivers a
# set white and custardy, jammy yolk that sauces the broth and turns any instant
# noodle pack into a complete, ramen-shop bowl with zero specialty ingredients.
ENTRY = (
    "Boil one cold egg for six and a half minutes and halve it over steaming noodles "
    "so its jammy, amber yolk spills into the broth while your rain-soaked coat drips by the door."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
