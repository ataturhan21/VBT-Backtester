"""Runs the notebook's own cells on a made-up price series, so no price download is needed.

The numbers show that the calculations work. They say nothing about real profits.
"""
import json
import pathlib
import warnings

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd

NOTEBOOK = pathlib.Path(__file__).resolve().parent / "VectorBT Backtest.ipynb"


def made_up_prices(days=1000):
    rng = np.random.default_rng(7)
    slow_wave = 0.004 * np.sin(np.arange(days) / 40)
    steps = rng.normal(0.0002, 0.012, days) + slow_wave
    return pd.Series(100 * np.exp(np.cumsum(steps)), index=pd.date_range("2020-01-01", periods=days), name="Close")


def main():
    sources = ["".join(cell["source"]) for cell in json.loads(NOTEBOOK.read_text("utf-8"))["cells"]
               if cell["cell_type"] == "code"]

    def cell(*texts):
        found = [source for source in sources if all(text in source for text in texts)]
        assert len(found) == 1, f"{len(found)} cells hold {texts!r}"
        return found[0]

    scope = {"__name__": "__main__"}

    def run(source):
        exec(compile(source, "notebook cell", "exec"), scope)

    run(cell("import numpy as np"))
    prices = scope["price_close"] = made_up_prices()
    print(f"Made-up prices: {len(prices)} days, from {prices.iloc[0]:.2f} to {prices.iloc[-1]:.2f}")

    run(cell("fast_ma = vbt.MA.run(price_close, 10"))
    longs, shorts = int(scope["long_entries"].sum()), int(scope["short_entries"].sum())
    print(f"1. Signals: {longs} buy and {shorts} short signals")
    assert longs and shorts

    run(cell("entries=long_entries", "    tp_stop=0.05,\n    #adjust"))
    pf = scope["pf"]
    records = pf.positions.records_readable
    print(f"2. Backtest: {len(records)} trades, {pf.total_return():+.1%} on the made-up prices")
    assert len(records) and np.isfinite(pf.total_return())

    run(cell("windows = np.arange(2, 101)"))
    run(cell("short_entries=exit_entries"))
    returns = scope["pf"].deep_getattr("total_return")
    print(f"3. Window search: {len(returns):,} pairs of moving averages compared")
    assert len(returns) == 99 * 98 // 2 and np.isfinite(returns).all()

    run(cell("def adjust_sl_func_nb"))
    run(cell("def adjust_tp_func_nb"))
    run(cell("size=1, \n", "    adjust_sl_func_nb=adjust_sl_func_nb"))
    print(f"4. Moving stops: {len(scope['pf'].positions.records_readable)} trades with the 2 stop rules")

    run(cell("def apply_margin"))
    run(cell("margin_range = list("))
    print(f"5. Entry margin search: {len(scope['results'])} margins compared")
    assert len(scope["results"]) == 50

    scope["optuna"].logging.set_verbosity(scope["optuna"].logging.WARNING)
    search = cell("def objective(trial)", "n_trials=1000,)")
    run(search.replace("n_trials=1000,)", "n_trials=30)"))
    trials = scope["study"].trials
    print(f"6. Stop search: {len(trials)} trials instead of 1,000, best result {scope['best_trial'].value:+.1%}")
    assert len(trials) == 30 and scope["best_trial"].value == max(trial.value for trial in trials)
    print("OK: 6 notebook sections ran on made-up prices")


if __name__ == "__main__":
    main()
