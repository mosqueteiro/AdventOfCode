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


@app.cell
def _(mo):
    day_url = "https://adventofcode.com/2026/day/<#>"
    token = mo.ui.text(
        label="Advent of Code:",
        placeholder="Session Token... ",
        kind="password",
    )
    mo.md(f"""
    # Day <#>: <puzzle name>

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
        mo.md("### Puzzle Input"),
        get_input,
    ])
    return (get_input,)


@app.cell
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
    examples = (
        (..., ...),
    )
    solve_part1 = mo.ui.run_button(label="Solve Part 1")
    return examples, solve_part1


@app.function
def a_function(an_arg: str) -> int:
    ...
    return 0


@app.cell
def _(check_answer, examples, mo):
    mo.vstack([
        check_answer(a_function(example), expected) for example, expected in examples
    ])
    return


@app.cell
def _(mo, response, solve_part1):
    mo.stop(not solve_part1.value, mo.md(f"{solve_part1}"))
    parsed_response = response.text.strip()

    result_p1 = a_function(parsed_response)

    mo.md(f"""
    **Part 1** Some result  
    ```
    {result_p1}
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Part 2
    """)
    return


if __name__ == "__main__":
    app.run()
