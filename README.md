# Daily Code Lab
[![Practice checks](https://github.com/Saurabh4663/daily-code-lab/actions/workflows/check.yml/badge.svg)](https://github.com/Saurabh4663/daily-code-lab/actions/workflows/check.yml)

Three ways to practice reasoning about edge cases, with runnable examples in **C++14, SQLite and Python**. Each exercise pairs an implementation with a test that catches a specific mistake.

[30-day practice plan](PLAN.md) · [Learning log](LOG.md) · [Test results](https://github.com/Saurabh4663/daily-code-lab/actions)

## Start with one question

| Track | Example | What could go wrong? |
| --- | --- | --- |
| C++ · Sliding window | [Longest run of distinct event IDs](cpp/sliding-window/unique_run.cpp) | Can a repeated ID move the left boundary backward? |
| SQL · Aggregation | [Shop completion rates](sql/aggregation/completion.sql) | Does a shop with no orders show up as 0%? |
| Python · Classification | [Precision and recall](python/metrics/precision_recall.py) | What does precision mean if the model never predicts positive? |

## Worked example · zero orders versus zero deliveries

Two shops can have zero deliveries for different reasons. The [SQL query](sql/aggregation/completion.sql) keeps both shops in the result and the [test fixture](test_lab.py) checks the difference.

| Shop | Orders | Delivered | Completion |
| --- | ---: | ---: | ---: |
| Lotus | 3 | 2 | 66.7% |
| Mint | 0 | 0 | NULL |
| Lotus | 1 | 0 | 0.0% |

Mint has no denominator. Reporting 0% would make it look like the second Lotus shop, which received an order and failed to deliver it. The two Lotus rows also catch a grouping error. Shops with the same name must remain separate.

## Try the sliding window

Trace `[4, 7, 4, 9, 7, 2]` by hand. Predict the longest run of distinct IDs, add it to `cases` in the [C++ exercise](cpp/sliding-window/unique_run.cpp) and run the checks below. If your result differs, inspect where the left boundary moves when 7 appears again.

## Run the checks

From the repository root, with Python 3 and a C++14 compiler installed, run

```sh
python -m unittest discover -v
g++ -std=c++14 -Wall -Wextra -pedantic cpp/sliding-window/unique_run.cpp -o window-test
./window-test
```

Python includes SQLite. The [test file](test_lab.py) builds the sample tables in memory. Every C++ file in the cpp directory should be a standalone program with a main function and a nonzero exit code on failure.

## Practice routine

Pick a task from the plan, write down a prediction, test it and explain one edge case. Small changes count as progress when they teach something. Each push or pull request runs the checks. The workflow never creates a commit.

The initial examples, tests and practice plan were prepared with Codex assistance. The learning log starts empty so personal practice can be tracked separately.
