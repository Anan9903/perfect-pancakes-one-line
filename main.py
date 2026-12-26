from pathlib import Path

ENTRY = (
    "Whisk 2 cups flour with 1.5 cups milk, 2 tsp baking powder, 1 egg and a pinch of salt; "
    "rest 10 minutes, cook on a medium-hot pan until bubbles pop, flip once, and serve immediately for fluffy edges."
)

def main() -> None:
    output = Path("output")
    output.mkdir(parents=True, exist_ok=True)
    (output / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
