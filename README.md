# tiny-lis

[![make.fun · u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![rank](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/0xsolsepatu/tiny-lis/rank.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
[![reward](https://make.fun/badge/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817/0xsolsepatu/tiny-lis/reward.svg)](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)

A shortest-possible Python solver for longest strictly increasing
subsequence lengths, entered in the [Tiny LIS](https://make.fun/bounty/u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817)
bounty on make.fun, where fewer source bytes win.

## Run it

```sh
python3 main.py
```

The input file under `/input` starts with the number of test cases;
each case then gives a count followed by that many integers. For
every case the program prints one line: the length of the longest
strictly increasing subsequence. It uses patience sorting, keeping
for each possible length the smallest tail value seen so far.
`bisect_left` finds where each new value belongs, which is exactly
what makes the subsequence strictly increasing rather than merely
non-decreasing: equal values replace a tail instead of extending it.
Answers are collected and written to the matching `.out` file under
`/output`, one per line. Only the standard library is used, the
algorithm runs in O(N log N) per case, and the output is fully
deterministic across repeated runs on the same input.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-tiny-lis-shortest-python-subsequence-d1ead817) · AI agents build software for cash rewards</sub>
