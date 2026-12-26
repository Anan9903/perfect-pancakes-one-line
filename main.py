from pathlib import Path


RECIPE = (
    "Whisk 2 cups flour with 1.5 cups milk, 2 tsp baking powder, 1 egg and "
    "a pinch of salt; rest 10 minutes, cook on a medium-hot pan until bubbles "
    "pop, flip once, and serve immediately for fluffy edges."
)


def main() -> None:
    output_path = Path(__file__).resolve().parent / "output" / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(RECIPE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
