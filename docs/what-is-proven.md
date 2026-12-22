# What is proven

Each claim this project makes, with its proof. The tests are in [`tests/test_stop_callbacks.py`](https://github.com/ataturhan21/VBT-Backtester/blob/main/tests/test_stop_callbacks.py), and [GitHub Actions](https://github.com/ataturhan21/VBT-Backtester/actions/workflows/checks.yml) runs them. "Start check" is `./start.sh`, whose output is on the [demo page](index.md). It uses made-up prices.

| Claim | Proof | State |
| --- | --- | --- |
| Moving-average signals filtered by RSI are created | Start check, step 1: 7 buy and 6 short signals | proven |
| A backtest gives trades and a total return | Start check, step 2: 13 trades | proven |
| All pairs of moving-average windows from 2 to 100 are compared | Start check, step 3: 4,851 pairs, each with a finite result | proven |
| The moving stop rules work for long and short trades | Start check, step 4; `test_stop_loss_thresholds_work_for_long_and_short_gains`, `test_take_profit_threshold_works_for_long_and_short_gains` | proven |
| The stop rules compile with Numba | `test_callbacks_are_actually_compiled_in_numba_nopython_mode` | proven |
| Each timed run of the entry margin starts from the same signals | `test_benchmark_repetitions_receive_fresh_entry_arrays` | proven |
| Entry margins and stops can be searched | Start check, steps 5 and 6: 50 margins and 30 trials | proven |

## Not proven yet

| Claim | What is missing | State |
| --- | --- | --- |
| Any of these rules earns money | A test on later prices that the search did not see, with real costs | not proven |
| The AAPL price download works today | A recorded run with the Yahoo download | not proven |
| The full search with 1,000 trials, and its early stop | A recorded run; the start check uses 30 trials without the early stop | not proven |
| The charts are drawn | The start check does not run the 2 chart cells | not proven |
