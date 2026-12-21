# Daily Code Lab
[![Practice checks](https://github.com/Saurabh4663/daily-code-lab/actions/workflows/check.yml/badge.svg)](https://github.com/Saurabh4663/daily-code-lab/actions/workflows/check.yml)

A notebook for working through algorithms, SQL queries and machine learning concepts. Each exercise pairs a small implementation with a test that would catch a plausible mistake.

[30-day practice plan](PLAN.md) · [Learning log](LOG.md) · [Test results](https://github.com/Saurabh4663/daily-code-lab/actions)

## Start with one question

| Track | Example | What could go wrong? |
| --- | --- | --- |
| C++ · Sliding window | [Longest run of distinct event IDs](cpp/sliding-window/unique_run.cpp) | Can a repeated ID move the left boundary backward? |
| SQL · Aggregation | [Shop completion rates](sql/aggregation/completion.sql) | Does a shop with no orders show up as 0%? |
| Python · Classification | [Precision and recall](python/metrics/precision_recall.py) | What does precision mean if the model never predicts positive? |

## First exercise · 10 minutes

Trace the C++ window for `[4, 7, 4, 9, 7, 2]`. Predict the longest run before executing it. Work out which IDs appear in that run.

1. Open the [C++ file](cpp/sliding-window/unique_run.cpp) and find the list named `cases`.
2. Add a row with your predicted result, following the existing examples.
3. Commit your change and check the Actions result. If it fails, trace the two occurrences of 7.
4. Record what changed in [the log](LOG.md). Explain your reasoning in your own words.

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
