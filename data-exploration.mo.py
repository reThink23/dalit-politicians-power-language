import marimo

__generated_with = "0.23.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import polars as pl

    return (pl,)


@app.cell
def _(pl):
    contr_s = pl.read_ipc("feather/contributions_simplified.feather")
    return


@app.cell
def _(pl):
    factions = pl.read_ipc("feather/factions.feather")
    return


@app.cell
def _(pl):
    terms = pl.read_ipc("feather/electoral_terms.feather")
    return


@app.cell
def _(pl):
    politicians = pl.read_ipc("feather/politicians.feather")
    return (politicians,)


@app.cell
def _(pl):
    speeches = pl.read_ipc("feather/speeches.feather")
    return (speeches,)


@app.cell
def _(politicians):
    politicians
    return


@app.cell
def _(speeches):
    speeches
    return


if __name__ == "__main__":
    app.run()
