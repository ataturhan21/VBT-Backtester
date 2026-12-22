# VectorBT Backtester: recorded run

This notebook tests trading rules on past prices: it finds buy and short signals, simulates the trades, and searches for better settings. This is the real output of 1 command, `./start.sh`, which runs the notebook's own cells.

**The prices are made up**, with a fixed random series of 1,000 days. The percentages show that the calculations work. They say nothing about real profits, and this is not financial advice.

```text
Made-up prices: 1000 days, from 100.02 to 51.39
1. Signals: 7 buy and 6 short signals
2. Backtest: 13 trades, +26.4% on the made-up prices
3. Window search: 4,851 pairs of moving averages compared
4. Moving stops: 13 trades with the 2 stop rules
5. Entry margin search: 50 margins compared
Best Total Return: 0.27042070682429065
Best hyper parameters: {'sl_stop': 0.02994873419227414, 'tp_stop': 0.04320704197335553}
6. Stop search: 30 trials instead of 1,000, best result +27.0%
OK: 6 notebook sections ran on made-up prices
```

A "short" trade earns when the price falls. `sl_stop` closes a trade after a loss of that share, and `tp_stop` closes it after a gain of that share. Each search picks the best setting on the same prices it was tested on, so its result is too good by design.

## Run it yourself

```bash
git clone https://github.com/ataturhan21/VBT-Backtester.git
cd VBT-Backtester
./start.sh
```

It needs [uv](https://docs.astral.sh/uv/getting-started/installation/), which fetches Python and the libraries. The 1st start takes about 1 minute longer, because it downloads and compiles them. For real AAPL prices, open the [notebook](https://github.com/ataturhan21/VBT-Backtester/blob/main/VectorBT%20Backtest.ipynb).

[What is proven, and what is not](what-is-proven.md) · [Source code](https://github.com/ataturhan21/VBT-Backtester)
