import marimo

__generated_with = "0.23.6"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import matplotlib.pyplot as plt

    return mo, pd, plt


@app.cell
def _(pd):
    df = pd.read_csv("data/features/events.csv")
    df
    return (df,)


@app.cell
def _(mo):
    mo.md("""
    # Event Duration Report
    """)
    return


@app.cell
def _(df):
    df[["duration_minutes"]].describe()
    return


@app.cell
def _(df, plt):
    fig, ax = plt.subplots()
    ax.hist(df["duration_minutes"], bins=20)
    ax.set_title("Distribution of Event Durations")
    ax.set_xlabel("Duration Minutes")
    ax.set_ylabel("Count")
    fig
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
