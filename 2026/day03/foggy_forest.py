# /// script
# dependencies = ["marimo", "requests"]
# requires-python = ">=3.14,<3.15"
# ///

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import requests

    import marimo as mo

    return mo, requests


@app.cell(hide_code=True)
def _(mo):
    day_url = "https://adventofcode.com/2026/day/3"
    token = mo.ui.text(
        label="Advent of Code:",
        placeholder="Session Token... ",
        kind="password",
    )
    mo.md(f"""
    # Day 3: Foggy Forest

    <{day_url}>

    {token}
    """)
    return day_url, token


@app.cell(hide_code=True)
def _(day_url, mo):
    mo.iframe(day_url, height="900px")
    return


@app.cell(hide_code=True)
def _(mo, token):
    mo.stop(not token.value, mo.md("Enter session token"))
    get_input = mo.ui.run_button(label="Get Input")
    mo.vstack([
        mo.md("### Input"),
        get_input,
    ])
    return (get_input,)


@app.cell(hide_code=True)
def _(day_url, get_input, mo, requests, token):
    mo.stop(not get_input.value, mo.md("Click `Get Input`"))
    response = requests.get(
        url=f"{day_url}/input",
        headers={
        "User-Agent": "aoc-utils/0.1.0 (https://github.com/mosqueteiro/AdventOfCode)",
        "Cookie": f"session={token.value}"
        }
    )
    mo.vstack([
        response,
        mo.Html(response.text)
    ])
    return (response,)


@app.cell
def _(mo):
    def check_answer(answer: int, expected: int) -> mo.callout:
        correct = answer == expected
        return mo.callout(
            kind="success" if correct else "danger",
            title=f"Answer {'matches' if correct else 'does not match'} expected",
            value=mo.md(f"`{answer} {'==' if correct else '!='} {expected}`")
        )

    return (check_answer,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Part 1
    """)
    return


@app.cell
def _(mo):
    ex_1sq = """
    #...#
    .....
    .....
    .....
    #...#

    .#..#
    .....
    .....
    .#..#
    .....

    .....
    .....
    .##..
    .##..

    .....
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """.split("\n\n")

    ex_2sq = """
    #..#
    .##.
    .##.
    #..#

    #...#
    .....
    ..#.#
    .....
    #.#.#

    #...#..
    .......
    ..#...#
    .......
    #...#..
    .......
    ..#...#

    .##..
    .##.#
    .....
    #.##.
    ..##.
    """.split("\n\n")

    ex_5sq = """
    #.#.#
    .....
    #.#.#
    .....
    #.#.#
    """

    ex_30sq = """
    #####
    #####
    #####
    #####
    #####
    """

    examples = (
        [(ex, 1) for ex in ex_1sq]
        + [(ex, 2) for ex in ex_2sq]
        + [(ex_5sq, 5)]
        + [(ex_30sq, 30)]
    )

    solve_part1 = mo.ui.run_button(label="Solve Part 1")
    return examples, solve_part1


@app.class_definition
class Map:
    def __init__(self, raw: str):
        stripped = raw.strip()
        len_x = stripped.find("\n")
        self.flat = stripped.replace("\n", "")
        self.size = (len_x, len(self.flat) // len_x)

    def __getitem__(self, index: tuple[int]) -> str:
        x, y = index
        assert isinstance(x, int), "Index must be int"
        assert isinstance(y, int), "Index must be int"
        if not (0 <= x < self.size[0]):
            raise IndexError("Index out of bounds: x")
        if not (0 <= y < self.size[1]):
            raise IndexError("Index out of bounds: y")

        idx = y * self.size[0] + x

        return self.flat[idx]

    def _to_coord(self, index: int) -> tuple[int]:
        return index % self.size[0], index // self.size[0]

    def get_tree_coords(self) -> list[tuple[int]]:
        trees = []
        tree_pos = self.flat.find("#", 0)
        if tree_pos == -1:
            return trees
        while tree_pos >= 0:
            trees.append(self._to_coord(tree_pos))
            tree_pos += 1
            tree_pos = self.flat.find("#", tree_pos)
        return trees


@app.function
def count_squares(trees: list[tuple[int]], size: tuple[int]) -> int:
    tree_count = 0
    for x, y in trees:
        max_sq = min(
            size[0] - x,
            size[1] - y,
        )
        for i in range(1, max_sq):
            try:
                corner = (x+i, y)
                trees.index(corner)
                corner = (x, y+i)
                trees.index(corner)
                corner = (x+i, y+i)
                trees.index(corner)
                tree_count += 1
            except ValueError:
                continue
    return tree_count


@app.function
def process_map(raw: str, include_rotated: bool = False) -> int:
    mappa = Map(raw)
    if include_rotated:
        return count_squares_rotated(mappa.get_tree_coords(), mappa.size)
    return count_squares(mappa.get_tree_coords(), mappa.size)


@app.cell
def _(check_answer, examples, mo):
    mo.vstack([
        check_answer(process_map(example), expected) for example, expected in examples
    ])
    return


@app.cell
def _(mo, response, solve_part1):
    mo.stop(not solve_part1.value, mo.md(f"{solve_part1}"))
    parsed_response = response.text.strip()

    result_p1 = process_map(parsed_response)

    mo.md(f"""
    **Part 1** Map contains this many squares:  
    ```
    {result_p1}
    ```
    """)
    return (parsed_response,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Part 2
    """)
    return


@app.cell
def _(mo):
    ex2_1sq = """
    #...#
    .....
    .....
    .....
    #...#

    .#...
    ....#
    .....
    #....
    ...#.

    ..#..
    .....
    #...#
    .....
    ..#..

    ....#..
    .......
    #......
    .......
    ......#
    .......
    ..#....
    """.split("\n\n")

    ex2_6sq = """
    #..#..#
    .......
    .......
    #..#..#
    .......
    .......
    #..#..#

    ..#....
    ....#..
    .#....#
    ...#...
    #....#.
    ..#....
    ....#..
    """.split("\n\n")

    ex2_5sq = """
    #.###
    .##.#
    ##.##
    .#.#.
    .##.#
    """

    ex2_196sq = """
    #######
    #######
    #######
    #######
    #######
    #######
    #######
    """

    examples2 = (
        [(ex, 1) for ex in ex2_1sq]
        + [(ex, 6) for ex in ex2_6sq]
        + [(ex2_5sq, 5)]
        + [(ex2_196sq, 196)]
    )
    solve_part2 = mo.ui.run_button(label="Solve Part 2")
    return examples2, solve_part2


@app.function
def count_squares_rotated(trees: list[tuple[int]], size: tuple[int]) -> int:
    tree_count = 0
    for x, y in trees:
        for i in range(1, size[0]):
            j = 0
            while i >= 1:
                try:
                    corner = (x+i, y+j)
                    trees.index(corner)
                    x_i, y_i = corner
                    corner = (x_i-j, y_i+i)
                    trees.index(corner)
                    x_i, y_i = corner
                    corner = (x_i-i, y_i-j)
                    trees.index(corner)
                    tree_count += 1
                except ValueError:
                    pass
                i -= 1
                j += 1
    return tree_count


@app.cell
def _(check_answer, examples2, mo):
    mo.vstack([
        check_answer(process_map(prog, include_rotated=True), expected) for prog, expected in examples2
    ])
    return


@app.cell
def _(mo, parsed_response, solve_part2):
    mo.stop(not solve_part2.value, solve_part2)

    result_p2 = process_map(parsed_response, include_rotated=True)
    mo.md(f"""
    **Part 2:** Mutated result  
    ```
    {result_p2}
    ```
    """)
    return


if __name__ == "__main__":
    app.run()
