import os

LINE = (
    "Whisk 1 cup flour, 2 tsp baking powder, 1 tbsp sugar, pinch salt, "
    "3/4 cup buttermilk, 1 egg till just lumpy; rest 10 min; medium-low "
    "buttered pan, flip when bubbles pop and edges set; never press it."
)

def main() -> None:
    assert len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
