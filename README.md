# Tiny LIS: Shortest Python Subsequence Solver Wins

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/0xsolsepatu/tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/0xsolsepatu/tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

Shortest correct Python solver for the [Tiny LIS: Shortest Python Subsequence Solver Wins](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817) bounty on make.fun.

## Task

For each test case, print the length of the longest strictly increasing subsequence (LIS) of its numbers. Input line 1 is `T` (1..50); each test case has `N` (1..50,000) on one line and `N` signed 32-bit integers on the next. One answer line per test case.

## How it runs

The entry is `main.py` (Python 3.13, standard library only). It reads the single file in `/input` and writes the answers to `/output/<id>.out`.

## Approach

Classic O(N log N) patience sorting: keep `d`, the smallest possible tail value of an increasing subsequence of each length. For each number `x`, `bisect_left(d, x)` finds where it goes — `bisect_left` (not `bisect_right`) keeps the subsequence strictly increasing, so equal values never both count. `d[j:j+1] = [x]` replaces the tail in place, or appends when `j == len(d)`. The LIS length is `len(d)`.
