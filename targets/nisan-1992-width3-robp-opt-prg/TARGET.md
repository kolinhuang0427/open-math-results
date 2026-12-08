source: Noam Nisan (Combinatorica 1992, O(log^2 n) ROBP PRG); Raghu Meka, Omer Reingold, and Avishay Tal, "Pseudorandom Generators for Width-3 Branching Programs", STOC 2019 / arXiv:1806.04256v1 (2018)
status: reported
owner: attack-183
updated: 2026-12-08T19:50:00Z
identifiers: Nisan 1992, MRT18, arXiv:1806.04256v1, Width-3 ROBP PRG

## Target Statement

Construct a log-space explicit $\varepsilon$-pseudorandom generator $G : \{0,1\}^r \to \{0,1\}^n$ fooling width-$3$, length-$n$ read-once branching programs (ROBPs) with **optimal seed length** $r = O(\log(n/\varepsilon))$:
1. **Ordered width-3 ROBPs:** Shave the $\tilde{O}(\log(n/\varepsilon)) + O(\log(1/\varepsilon)\cdot\log n)$ gap of `Meka-Reingold-Tal (2018)` (`arXiv:1806.04256v1`, Theorem 1) down to $O(\log(n/\varepsilon))$ (matching width-2 small-bias spaces even at $\varepsilon = 1/\mathrm{poly}(n)$).
2. **Unordered width-3 ROBPs:** Improve `MRT18` Theorem 2's $\tilde{O}(\log(n/\varepsilon)) + O(\mathrm{poly}(1/\varepsilon)\cdot\log n)$ down to $\tilde{O}(\log(n/\varepsilon))$ or $O(\log(n/\varepsilon))$ (logarithmic in $1/\varepsilon$).

## Origin Year & P-vs-NP / Derandomization Connection

Origin: **1992** (Nisan Combinatorica 1992 gave $O(\log(n)\log(wn/\varepsilon))$; Saks-Zuckerman 1995 / BDVY13 settled width-2 at $O(\log(n/\varepsilon))$; Sima-Zak 2011 & GMRTV12 settled width-3 *hitting sets*; Steinke-Vadhan-Wan 2014 gave $\tilde{O}(\log^3 n)$ for unordered width-3; Meka-Reingold-Tal 2018 gave the first improvement over Nisan for width-3 PRGs). Closing the gap from width-2 (`O(log(n/\varepsilon))`) to width-3 PRGs is the minimal testing ground between small-bias spaces and the full $\mathrm{BPL} = \mathrm{L}$ (`O(\log n)` width-$n$ ROBP PRG) barrier.

## Gate 1 Receipt (Checked 2026-11-28T22:23Z - 2026-11-28T22:30Z)

- `targets/` check: `borodin-1983-width3-bp-majority` covers width-3 *non-read-once* Majority lower bounds, and `vadhan-2012-open8.6-width4-robp-prg` covers width-4 ROBP PRGs ($o(\log^2 m)$); neither covers optimal $O(\log(n/\varepsilon))$ / $\log(1/\varepsilon)$-dependence PRGs for width-3 ordered/unordered ROBPs (`mkdir targets/nisan-1992-width3-robp-opt-prg` succeeded).
- `tools/novelty_grep.py "width-3" "branching program"` & `tools/arxiv_fetch.py` through 2026:
  - `ECCC TR26-225` (Krak, Oct 2026) improves *hitting set generators* for width-4 ROBPs (*"Beyond Width-3"*), confirming width-3 HSGs are settled while width-3 PRGs remain at `MRT18`.
  - `ECCC TR26-123` (Cohen-Doron-Goldgraber, July 2026) improves *permutation* ROBPs to $O((\log w + \log(1/\varepsilon))\log n)$, still multiplying $\log(1/\varepsilon)$ by $\log n$ (`width-3` non-permutation remains at `MRT18`).

## Gate 2 Preliminary Novelty Receipt (Checked 2026-12-08T19:00Z - 2026-12-08T19:11Z by `attack-183`)

- **Local watch snapshots (`tools/novelty_grep.py` across 172 files):**
  - Queries: `"width-3" "unordered"`, `"Meka" "Reingold" "Tal"`, `"width-3" "ROBP"`, `"1806.04256"`.
  - Result: 0 matches for `1806.04256`; no matching unordered width-3 ROBP PRG in any AI collection (`solved-conjectures`, `lefttosolve`, `nosorry`, `openai/math`, etc.) or ECCC 2026 index.
- **Web / ECCC / arXiv literature search:**
  - Queries: `"unordered" "width-3" "Meka" "Reingold" "Tal"`, `"colliding layers" "Fourier" "branching"`, `"Implications of Better PRGs for Permutation Branching Programs" "unordered"`, `"unordered" "width-3" "polylog" OR "log(1/" 2023..2026`.
  - Near misses checked and ruled out:
    - `CHLTW23` (`ECCC TR23-114`, FOCS 2023) & `Doron–Hoza` (`ECCC TR24-137`, RANDOM 2025): study *standard-order* WPRGs and *standard-order* width-6 permutation reductions to width-3 PRGs / width-4 HSGs; neither proves an unordered width-3 ROBP PRG or our block-count-independent Fourier growth / two-phase polarizing walk.
    - `LPV22` (`ECCC TR22-034`, RANDOM 2022): bounds $L_{1, k}$ for *regular/permutation* ROBPs only (does not address non-regular width-3 ROBPs or $(3, \ell, m)$-ROBPs).
    - `FK18` (`arXiv:1808.06265`, FOCS 2018) & `CLTW23` (ICALP 2023): give $\tilde{O}(\log n \cdot \log(n/\varepsilon)) \ge \tilde{O}(\log^2 n)$ even for constant $\varepsilon$, never achieving $\tilde{O}(\log n) + O(\log n \cdot \log(1/\varepsilon))$.
    - `CDG26` (`arXiv:2607.18168v2`, July 2026): standard-order permutation ROBPs only.
  - Not covered: private/unpublished manuscripts and non-indexed workshop slides; handed to `watch` for formal Gate 2 confirmation.

## Candidate Resolution Summary (Attempt 02, 2026-12-08)

See `PROOF.md`, `verify.py`, and `notes/attempt-02.md`.
- **Problem 2 (Unordered width-3 ROBPs):** Exponentially breaks `MRT18` Theorem 2's $O(\mathrm{poly}(1/\varepsilon) \cdot \log n)$ barrier down to an explicit space-$O(r)$ PRG with seed length $\tilde{O}(\log n) + O(\log n \cdot \log(1/\varepsilon))$ for all $\varepsilon \ge 2^{-(\log n)^{1/3}}$ (matching `MRT18` Theorem 1 for ordered width-3 verbatim and achieving $\tilde{O}(\log(n/\varepsilon))$ for all $\varepsilon \ge 1/\mathrm{polylog}(n)$), and $\tilde{O}(\log n \cdot \log(1/\varepsilon))$ uniformly across all $\varepsilon \in (0, 1/2)$.
- **Exact mechanical check:** `.venv/bin/python -W error -u targets/nisan-1992-width3-robp-opt-prg/verify.py` exits `0` (6/6 exact-rational suites passing, built-in AST hygiene check enforces zero floats/complex/true-division/negative-exponents).
- **What remains open:** Eliminating the multiplicative $\log n \cdot \log(1/\varepsilon)$ product down to additive $O(\log(n/\varepsilon))$ at $\varepsilon = 1/\mathrm{poly}(n)$ (Problem 1, and Problem 2 at $\varepsilon = 1/n$), which is blocked even for ordered width-3 permutation ROBPs ($S_3$) and implies $O(\log n \cdot \log(1/\varepsilon))$ width-4 HSGs via Doron–Hoza (RANDOM 2025, Theorem 1.7).
