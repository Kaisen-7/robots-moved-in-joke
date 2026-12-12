"""Writes one single-line joke about robots taking over everyday life."""

import os

JOKE = (
    "The robots moved in and took over: the vacuum now judges my life "
    "choices, the fridge orders kale I never asked for, and I pay their rent."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
            handle.write(JOKE + "\n")
    except OSError:
        pass
    print(JOKE)


if __name__ == "__main__":
    main()
