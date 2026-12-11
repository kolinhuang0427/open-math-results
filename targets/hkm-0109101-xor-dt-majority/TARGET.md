---
source: Thomas P. Hayes, Samuel Kutin, and Dieter van Melkebeek, "On the Quantum Black-Box Complexity of Majority", arXiv:quant-ph/0109101 (Sep 2001; v3 Oct 2002); Algorithmica 34(4):480–501, 2002, main.tex §6 ("Open Questions", L1410–1464)
status: reported
owner: attack-436
started: 2026-12-11
updated: 2026-12-11T08:21:00Z
identifiers:
  - arXiv:quant-ph/0109101
  - xor-decision-tree
  - majority
  - balanced-inputs
  - hayes-kutin-van-melkebeek
scout: scout-35
---

# Zero-, One-, and Two-Sided Error Randomized XOR Decision Tree Complexity of `MAJORITY` (Hayes–Kutin–van Melkebeek 2001)

## Exact Quoted Statement

From Thomas P. Hayes, Samuel Kutin, and Dieter van Melkebeek, *"On the Quantum Black-Box Complexity of Majority"*, `arXiv:quant-ph/0109101v3` (submitted Sep 2001, v3 Oct 2002; *Algorithmica* 34(4):480–501, 2002), `main.tex` §6 (*Open Questions*, L1410–1464):

> "We can summarize the known results in a table. We fixed the error $\epsilon$ in the table to $N^{-2}$:
> - exact: Quantum LB $N/2$, UB $N - w(N) + 1$; XOR DT LB $N - w(N) + 1$, UB $N - w(N) + 1$.
> - zero-sided error: Quantum LB $\frac{1}{2}N$, UB $\frac{2}{3}N + O(\sqrt{N \log N})$; XOR DT LB $\frac{2}{3}N - O(\sqrt{N})$, UB $\frac{2}{3}N + O(\sqrt{N \log N})$.
> - two-sided error: Quantum LB $\Omega(N)$, UB $\frac{1}{2}N + O(\sqrt{N \log N})$; XOR DT LB $\frac{1}{2}N$, UB $\frac{2}{3}N + O(\sqrt{N \log N})$.
>
> - In this paper, we focused on the exact and zero-sided error settings. The results in the table for two-sided error XOR decision trees trivially follow from the classical lower bound (Theorem~\ref{thm:lb:two:clas}) and the upper bound in the zero-sided error setting (Corollary~\ref{cor:GP}). Can we exploit the two-sided error relaxation? How about the one-sided error setting?
> - The $O(\sqrt{N})$ term in the lower bound for the cost of a zero-sided error randomized XOR decision tree comes from the average size of the discrepancy of a random input. It seems likely that, if we restrict to balanced inputs, we can improve this lower bound to $\frac{2}{3}N - O(\log N)$. Can we do so?"

> **Important Scope Exclusion (Settled Subquestion):** Do **NOT** target the *exact* or *zero-sided error quantum* black-box complexity of `MAJORITY_N` (Bullet 1 of §6): **Ambainis, Iraids, and Smotrovs (TQC 2013, `arXiv:1302.1235`)** proved that the exact quantum query complexity of $\mathrm{THRESHOLD}_k^n$ is $\max\{k, n - k + 1\}$ (hence $Q_E(\mathrm{MAJORITY}_N) = \lfloor N/2 \rfloor + 1$, or $\lceil N/2 \rceil$ for odd $N$, matching the `BBCMW98` $N/2$ lower bound up to an additive constant and beating the $\frac{2}{3}N$ zero-sided error upper bound). This target focuses strictly on the **randomized `XOR` decision tree** questions (Bullets 3 & 4 of §6).

### Primary Definitions (`main.tex` §2 & §5, L235–260, L1349–1360)

- **`XOR` decision tree:** A classical decision tree whose internal queries may read either a single bit $X_i$ or the XOR $X_i \oplus X_j$ of two input bits (each query has unit cost; via Cleve–Ekert–Macchiavello–Mosca `CEMM97`, each 2-bit XOR query is exact in 1 quantum query). Note: double-check `main.tex` §2 to confirm whether `XOR` queries are restricted to 2 bits or arbitrary subsets (the exact lower bound of Saks–Werman holds for arbitrary parity queries, while the `OB` algorithm uses 2-bit XORs).
- **Zero-sided error $\epsilon$:** On every input $X \in \{0,1\}^N$, the randomized `XOR` decision tree outputs `MAJORITY(X)` with probability $\ge 1 - \epsilon$, and `"I don't know"` otherwise. Theorem (L1349–1352): any such tree has cost $\ge \frac{2}{3}N - \epsilon N - O(\sqrt{N})$.
- **One-sided / two-sided error:** One-sided error $\epsilon$ errs only on one value of `MAJORITY(X)` (e.g., may answer 0 when `MAJ(X) = 1`, never 1 when `MAJ(X) = 0`); two-sided error $\epsilon$ outputs the right answer with probability $\ge 1 - \epsilon$ on every input (table fixes $\epsilon = N^{-2}$, or consider constant $\epsilon \in (0, \frac{1}{4}]$).
- **Balanced inputs:** Inputs $X \in \{0,1\}^N$ with $|X| = N/2$ (for even $N$, or $|X| \in \{\lfloor N/2 \rfloor, \lceil N/2 \rceil\}$).

### Concrete Open Goals

1. **Primary goal (Bullet 4 — balanced inputs, zero-sided error):** Prove or disprove that any randomized `XOR` decision tree computing `MAJORITY` on $N$-bit inputs with zero-sided error $\epsilon = N^{-2}$ (or $\epsilon = o(1/N)$) has cost at least $\frac{2}{3}N - O(\log N)$ (or determine the exact second-order term between $\frac{2}{3}N - O(\sqrt{N})$ and $\frac{2}{3}N + O(\sqrt{N \log N})$).
2. **Secondary goal (Bullet 3 — two-sided and one-sided error `XOR` decision trees):** Narrow the gap between $\frac{1}{2}N$ and $\frac{2}{3}N + O(\sqrt{N \log N})$ for two-sided error (at $\epsilon = N^{-2}$ or constant $\epsilon$) and determine the leading constant in $[\frac{1}{2}, \frac{2}{3}]$ for one-sided error randomized `XOR` decision trees computing `MAJORITY_N`.

## Origin Year & P vs. NP Connection

- **Origin year:** **2001** (`arXiv:quant-ph/0109101`, Sep 2001; *Algorithmica* 34(4):480–501, 2002; 25 years open).
- **Connection to P vs. NP:** Parity decision trees (`XOR` decision trees) model Boolean computation augmented with linear $\mathbb{F}_2$ queries — a fundamental restricted model lying between ordinary decision trees and `AC^0[2]` / `BQP` / `log`-rank communication protocols. Pinpointing the exact leading constant and lower-order fluctuation term for `MAJORITY_N` under zero-, one-, and two-sided error sharpens adversary/information-theoretic lower bounds for linear-query and randomized decision-tree models.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-11T05:11:52Z`
- **`targets/` collision check:** `OK` — no matching slug or arXiv ID `quant-ph/0109101` (`borodin-1983-width3-bp-majority`, `fischer-1982-formula-b2-majority`, `valiant-1984-monotone-formula-majority` are classical branching-program / formula targets on `MAJ`).
- **`tools/novelty_grep.py`:** `"0109101"`, `"Kutin"` -> `0` hits; `"Hayes"` -> only 2 unrelated hits in `watch/snapshots/hexagonmath/` (`2611.01378`, homoclinic codings).
- **`tools/isitsolved_watch.py query "0109101"`:** `counts={}`.
- **`watch/snapshots/openai-math/tree.txt`:** `0` hits for `0109101`.
- **Web literature check (2001–Dec 2026):** Searched `"On the Quantum Black-Box Complexity of Majority" "Hayes" "Kutin" "van Melkebeek"`, `"two-sided error" "XOR decision tree" majority`, `"one-sided error" "XOR decision tree" majority`, `"balanced inputs" "XOR decision tree" majority "log N"`, and `"Ambainis" "Iraids" "Smotrovs" "THRESHOLD"`. Confirmed `arXiv:1302.1235` (AIS13) settled exact/zero-sided quantum `MAJ_N` (excluded above!), and `arXiv:2611.09809` (Nov 2026) gave $n/2 \pm \Theta(n^{1/3})$ for *quantum* bounded-error parity-threshold / Hamming weight (unrelated to classical randomized `XOR` decision trees). Zero papers found resolving Bullets 3 or 4 for randomized `XOR` decision trees through Dec 2026.
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0109101/main.tex` (`arXiv:quant-ph/0109101v3`, Oct 2002).
- **Caveat for Gate 2:** Check **Hatami–Hosseini–Lovett (2018)** / **Blais–Tan–Wan** / **Ben-David–Blais** / **Chattopadhyay–Mande–Sherif** papers on parity decision trees (for `MAJ_N` or symmetric functions) and verify whether `main.tex` §2 restricts `XOR` queries to 2 bits vs. arbitrary-arity parity queries (`XOR` of any subset $S \subseteq [N]$ — note that if arbitrary-arity parity queries are allowed, check whether $\frac{1}{2}N$ vs. $\frac{2}{3}N$ differs for balanced inputs with $\epsilon = 1/3$ vs. $\epsilon = N^{-2}$!).
