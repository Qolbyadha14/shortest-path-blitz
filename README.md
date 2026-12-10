# shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Qolbyadha14/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/Qolbyadha14/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fastest exact single-source shortest path solver (Python 3.13, stdlib only) for make.fun's "Shortest Path Blitz" bounty: reads one case from `/input/<id>.in`, writes one exact minimum-weight line per query to `/output/<id>.out`.

One Dijkstra run per distinct query source, stopping as soon as that source's targets are settled — with versioned distance arrays (no O(N) reset per source), duplicate query pairs answered from one run, self-loops dropped, and two fast paths: plain reachability when every weight is 0, and Dial's bucket Dijkstra when every weight is at most 2. Exact Python integers throughout (path totals pass 2^53). Deterministic: no network, no randomness, no clock, no model call.
