# /// script
# dependencies = ["marimo", "requests==2.34.2"]
# requires-python = ">=3.14"
# ///

import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import math
    import getpass
    import requests

    import marimo as mo

    return math, mo, requests


@app.cell
def _(mo):
    day1_url = "https://adventofcode.com/2026/day/1"
    mo.md(f"<{day1_url}>")
    return (day1_url,)


@app.cell
def _(mo):
    token = mo.ui.text(
        label="Advent of Code:",
        placeholder="Session Token... ",
        kind="password",
    )
    token
    return (token,)


@app.cell(expand_output=True)
def _(day1_url, mo):
    mo.iframe(day1_url, height="900px")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Part 1
    """)
    return


@app.cell
def _():
    example = [57, 57, 55, 57, 76, 78, 57, 45, 43, 78, 43, 76, 43, 78, 57, 45, 57, 76, 43, 43, 76]
    expected = 186276
    return example, expected


@app.function
def top_ids(id_list: list[int]) -> list[int]:
    counts = {}
    for i in id_list:
        counts[i] = counts.get(i, 0) + 1
    sort = sorted(counts.items(), key=lambda x: x[1], reverse=True)
    ids, _ = zip(*sort)
    return ids


@app.cell
def _(example, expected, math, mo):
    # Check example
    ans = math.prod(top_ids(example)[:3])
    assert ans == expected, f"Answer didn't match expected: {ans} != {expected}"
    mo.md(f"Answer matched expected: `{expected}`")
    return


@app.cell
def _(mo, token):
    mo.stop(not token.value, mo.md("Enter session token"))
    get_input = mo.ui.run_button(label="Get Input")
    get_input
    return (get_input,)


@app.cell
def _(day1_url, get_input, mo, requests, token):
    mo.stop(not get_input.value, mo.md("Click `Get Input`"))
    response = requests.get(
        url=f"{day1_url}/input",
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
def _(math, mo, response):
    ans_p1 = math.prod(top_ids(map(int, response.text.split()))[:3])
    mo.md(f"""
    **Part 1 answer**  
    ```
    {ans_p1}
    ```
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Part 2
    """)
    return


@app.cell
def _():
    expected2 = 193050
    return (expected2,)


@app.cell
def _(example, expected2, math, mo):
    ans2 = math.prod(top_ids(example)[-3:])
    correct = ans2 == expected2
    mo.callout(
        kind="success" if correct else "danger",
        title="Answer matched expected" if correct else "Answer doesn't match expected",
        value=mo.md(f"`{ans2} {'==' if correct else '!='} {expected2}`")
    )
    return


@app.cell
def _(math, mo, response):
    ans_p2 = math.prod(top_ids(map(int, response.text.split()))[-3:])
    mo.md(f"""
    **Part 2 answer**  
    ```
    {ans_p2}
    ```
    """)
    return


if __name__ == "__main__":
    app.run()
