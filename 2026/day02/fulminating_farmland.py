# /// script
# dependencies = ["marimo"]
# requires-python = ">=3.14"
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
    day2_url = "https://adventofcode.com/2026/day/2"
    token = mo.ui.text(
        label="Advent of Code:",
        placeholder="Session Token... ",
        kind="password",
    )
    mo.md(f"""
    # Day 2: Fulminating Farmland

    <{day2_url}>

    {token}
    """)
    return day2_url, token


@app.cell
def _(day2_url, mo):
    mo.iframe(day2_url, height="900px")
    return


@app.cell
def _(mo, token):
    mo.stop(not token.value, mo.md("Enter session token"))
    get_input = mo.ui.run_button(label="Get Input")
    solve_puzzle = mo.ui.run_button(label="Run Solver")
    get_input
    return get_input, solve_puzzle


@app.cell
def _(day2_url, get_input, mo, requests, token):
    mo.stop(not get_input.value, mo.md("Click `Get Input`"))
    response = requests.get(
        url=f"{day2_url}/input",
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
def _():
    examples = (
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    )
    return (examples,)


@app.function
def program_distance(program: str) -> int:
    pat_len = 6
    encode = {cor: num for num, cor in enumerate("roygbv")}
    compiled = [encode[pt] for pt in program]

    total_dist = 0
    curr = 0
    for next in compiled:
        dist = next - curr
        curr = next
        if dist > 0:
            total_dist += dist
        else:
            total_dist += pat_len + dist
    return total_dist


@app.cell
def _(check_answer, examples, mo):
    mo.vstack([
        check_answer(program_distance(example), expected) for example, expected in examples
    ])
    return


@app.cell
def _(mo, response, solve_puzzle):
    mo.stop(not solve_puzzle.value, mo.md(f"{solve_puzzle}"))
    program = response.text.strip()

    dist_p1 = program_distance(program)

    mo.md(f"""
    **Part 1**  
    Distance the robot would travel  
    ```
    {dist_p1}
    ```
    """)
    return (program,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Part 2
    """)
    return


@app.cell
def _(mo):
    examples2 = (
        ("vrvbvg", 33),
        ("groovyyoyo", 55),
        ("roygbvroygbvroygbv", 103),
    )
    solve_part2 = mo.ui.run_button(label="Solve Part 2")
    return examples2, solve_part2


@app.function
def reprogram_distance(program: str) -> int:
    pat_len = 6
    encode = {cor: num for num, cor in enumerate("roygbv")}
    compiled = [encode[pt] for pt in program]
    sort_rev = sorted(compiled, reverse=True)
    
    total_dist = 0
    curr = 0
    while sort_rev[-1] == 0:
        nex = sort_rev.pop()
        dist = nex - curr
        curr = nex
        if dist > 0:
            total_dist += dist
        else:
            total_dist += pat_len + dist

    for nex in sort_rev:
        dist = nex - curr
        curr = nex
        if dist > 0:
            total_dist += dist
        else:
            total_dist += pat_len + dist
    return total_dist


@app.cell
def _(check_answer, examples2, mo):
    mo.vstack([
        check_answer(reprogram_distance(prog), expected) for prog, expected in examples2
    ])
    return


@app.cell
def _(mo, program, solve_part2):
    mo.stop(not solve_part2.value, solve_part2)

    dist_p2 = reprogram_distance(program)
    mo.md(f"""
    **Part 2:** distance after rearranging  
    ```
    {dist_p2}
    ```
    """)
    return


if __name__ == "__main__":
    app.run()
