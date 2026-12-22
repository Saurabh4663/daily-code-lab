# Learning log

Add one entry after testing a change. Use the date you actually worked on it.

```md
## YYYY-MM-DD · Topic

- Change or solution link
- My prediction
- What the test showed
- One edge case I can now explain
```

## Entries

### 2026-12-22 · Day 1 · Sliding window

Codex-assisted walkthrough of the [C++ test](cpp/sliding-window/unique_run.cpp). The predicted longest run is four distinct IDs.

| Index | New ID | Left index | Current window | Best length |
| ---: | ---: | ---: | --- | ---: |
| 0 | 4 | 0 | `[4]` | 1 |
| 1 | 7 | 0 | `[4, 7]` | 2 |
| 2 | 4 | 1 | `[7, 4]` | 2 |
| 3 | 9 | 1 | `[7, 4, 9]` | 3 |
| 4 | 7 | 2 | `[4, 9, 7]` | 3 |
| 5 | 2 | 2 | `[4, 9, 7, 2]` | 4 |

At index 4, the earlier 7 is at index 1. Moving the left boundary to index 2 drops that 7 and keeps the 4 and 9. Clearing the whole window would lose both IDs and miss the longest run.

All seven C++ cases passed, including the new expected length of 4.
