---
source: "Manindra Agrawal, Rohit Gurjar, Arpita Korwar, and Nitin Saxena, 'Hitting-sets for ROABP and Sum of Set-Multilinear circuits' (arXiv:1406.7535v1 / SIAM J. Comput. 44(3):669–697, 2015, DOI 10.1137/140975103), Section 4 (Tightness of this method), lines 1935–1936"
status: reported
owner: attack-268
updated: 2026-12-09T20:12:00Z
identifiers:
  - "arXiv:1406.7535v1"
  - "arXiv:1312.1826v1"
  - "DOI:10.1137/140975103"
---

# Base-Sets Distance Conjecture ($m\Delta = O(\sqrt{n})$) for Partition Families

## Verbatim Problem Statement

From `tools/.arxiv_cache/eprint/1406.7535/deltaDistanceSICOMP.tex` (Section 4, Subsection 4.1 Definition `def:distance` lines 1324–1329, Subsection 4.2 lines 1587–1597, Subsection 4.3 lines 1685–1687, 1733–1743, and unnumbered subsection *Tightness of this method* lines 1935–1936; macro `\di` expands to `\Delta`):

Definitions:
- `def:distance` (lines 1326–1328): For partitions $\mathcal{P}_1, \dots, \mathcal{P}_k \in \mathrm{Part}([n])$, $\mathrm{dist}(\mathcal{P}_1, \dots, \mathcal{P}_k) = \Delta$ if $\forall i \in \{2,\dots,k\}$, every color $Y_1 \in \mathcal{P}_i$ lies in a union $Y_1 \cup \dots \cup Y_{\Delta'}$ ($\Delta' \le \Delta$) of colors of $\mathcal{P}_i$ that equals a union of colors in $\mathcal{P}_j$ for all $j \in [i-1]$.
- Lines 1685–1687 & 1734–1743: A partition of $[n]$ into $m$ base sets $\{B_1, \dots, B_m\}$ has *$m$-base-sets-$\Delta$-distance* if for each $i \in [m]$ there is a permutation $(\mathcal{P}_{i_1}, \dots, \mathcal{P}_{i_c})$ with $d_{B_i}(\mathcal{P}_{i_1}, \dots, \mathcal{P}_{i_c}) := d(\mathcal{P}_{i_1}|_{B_i}, \dots, \mathcal{P}_{i_c}|_{B_i}) \le \Delta$. (Equivalently, by Lemma `lem:baseSets` & Theorem `thm:baseSetsHS`, giving a $(nk)^{O(m\Delta \log n)}$-time white-box PIT for sums of $c$ set-multilinear depth-3 circuits.)

Conjecture (lines 1935–1936):
> It is not clear if Lemma~\ref{lem:cPartitions} is tight. We conjecture that for any set of partitions, $m\Delta = O(\sqrt{n})$ can be achieved.

(Lemma `lem:cPartitions` achieves $\delta = 1$ with $m < 2^{c-1} n^{1 - 1/2^{c-1}}$.)

## Gate 1 Novelty Receipt

- Checked `tools/novelty_grep.py "1406.7535"` / `"base sets"`: 0 matching solutions (only 2 unrelated discrete-polymatroid/Erdős hits).
- Checked `tools/isitsolved_watch.py query "1406.7535"`: 0 entries.
- Checked `gh search code "1406.7535"`: only `OrigamiXx/Matrix-Multiplication` bibliography citation (`diff.bbl`), 0 resolution repos.
- Checked `search_web` (`"1406.7535"`, `"m \delta"` `"friendly neighborhood"` `"partitions"` `2014–2026`): 0 solutions resolving the $m\delta = O(\sqrt{n})$ conjecture.

## Summary of Initial Findings (`notes/scout-4-screen.md`)

1. **Disproof of the $\delta=1$ strengthening (`m = O(\sqrt{n})` at `delta = 1`):**
   On the $c$-dimensional cube $[L]^c$ ($n = L^c$, coordinate partitions $\mathcal{P}_1, \dots, \mathcal{P}_c$), any $1$-distance base set $B$ satisfies $\mathcal{P}_{i_1}|_B \preceq \dots \preceq \mathcal{P}_{i_c}|_B$, so coordinate $x_{i_1}$ uniquely determines $(x_{i_2}, \dots, x_{i_c})$ on $B$, forcing $|B| \le L = n^{1/c}$ and hence $m \ge L^{c-1} = n^{1 - 1/c} \gg \sqrt{n}$ for every $c \ge 3$ (matching Lemma `lem:cPartitions` qualitatively at $\delta=1$ and ruling out $m = O(\sqrt{n})$ at $\delta = 1$).
2. **Exact $\delta > 1$ tradeoff on $[L]^c$ and structural obstruction for general $m\delta = O(\sqrt{n})$:**
   For $\delta \ge 1$ on $[L]^c$, any base set $B$ with $d_B \le \delta$ satisfies $|B| \le L \delta^{c-1}$ (for each value of $x_{i_1}$, all points lie in one connected component of $G_2,\dots,G_c$, hitting $\le \delta$ values in each remaining coordinate), forcing $m \ge L^{c-1}/\delta^{c-1}$, so $m\delta \ge n^{1 - 1/c}/\delta^{c-2}$. This is $> \sqrt{n}$ for $\delta < n^{1/(2c)}$, hits $\sqrt{n}$ at $\delta = n^{1/(2c)}$, and drops to $n^{1/c} \le \sqrt{n}$ at $(m=1, \delta=L)$.
3. **Small-$n$ ILP / C branch-and-bound evidence:**
   Across `Cube 2^3` ($n=8, c=3$), `Affine plane F_3^2` ($n=9, c=4$), `[3]^3` ($n=27, c=3$), `[2]^4` ($n=16, c=4$), 200 random 4-partitions on $n=12$, and 40 hill-climbs on $n=12, c=3$, every instance satisfied $\min_{\delta} m\delta \le 1.155\sqrt{n}$. Any counterexample must simultaneously mix small blocks ($<\sqrt{n}$, preventing $m=1, \delta \le \sqrt{n}$) and big blocks ($\ge \sqrt{n}$, preventing $\delta=1, m \le \sqrt{n}$) across *all* $c$ partitions without decoupling into mergeable components.
