---
source: "M. Dahmoune, E. H. El Abdalaoui, and D. Ziadi, \"On the Transition Reduction Problem for Finite Automata\", Fund. Inform. 132(1):79-94, 2014, doi:10.3233/fi-2014-1033 (preprint: E. H. el Abdalaoui, M. Dahmoune, and D. Ziadi, arXiv:1301.3751v1, Jan 2013)"
status: reported
owner: scout-2
updated: 2027-01-01T08:39:00Z
identifiers:
  - "arXiv:1301.3751"
  - "doi:10.3233/fi-2014-1033"
---

# Optimality of `MinZtree` for Minimal-Transition NFAs Recognizing $L(E_n)$

- **Artifacts:** [PROOF.md](PROOF.md) | [verify.py](verify.py) | [AUDIT.md](AUDIT.md)

## Exact Primary Statement (Verbatim)

From `tools/.arxiv_cache/eprint/1301.3751.src` (`articleLNCS.tex`, Section `Conclusion`, line 2092; **13.9 yrs old**):

> In this paper we show how binary trees can be used to design a fast algorithm for computing an automaton with a reduced\footnote{Asymptotically minimal.} number of transitions recognizing the language $L(E_n)$. We have verify that our algorithm gives the minimal number of transitions for $n=1 \mbox{ to } 7$ (see Table~\ref{tab:t1}) and we have shown that our reduction is asymptotically a minimization. Hence, we conjecture that Algorithm~\ref{alg:alg4} computes the minimal transition automaton.

Here $E_n = (1+\varepsilon)(2+\varepsilon)\cdots(n+\varepsilon)$, so $L(E_n)$ is the set of all subsequences of $1.2.\cdots.n$, and Table 1 (L1806–1815) restricts to $\varepsilon$-free NFAs with a **unique initial state** (`|I| = 1`), giving `1, 3, 6, 9, 13, 18, 23, 28, 33, 39, 46, 53, 60, 67` transitions for $n = 1, \dots, 14$.

## Gate 1 Novelty Receipt (`2026-12-21T08:52:23Z`)
- `ls targets/` / `RESULTS.md`: no duplicate.
- CrossRef `10.3233/fi-2014-1033`: 1 citation.
- OpenCitations `OCv2` for `doi:10.3233/fi-2014-1033`: `1/1` citer (`10.1631/fitee.2000608`, Yue–Yan–Chen–Deng 2021, *State space optimization of finite state machines from the viewpoint of control theory*).
- `tools/isitsolved_watch.py query "transition reduction"`: no matching problem.
- `search_web` (`"1301.3751" OR "el Abdalaoui" "Dahmoune" "Ziadi"` and `"L(E_n)" "minimal" "transitions"`): no resolution found.
- Note: `OpenAlex filter=cites:` under daily `429` cooldown.

## Initial Probe Findings
- Exact DP recurrence `solve(n, a, b) = min_{1<=k<n} (solve(k, a+1, b) + solve(n-k, a, b+1))`, `solve(1, a, b) = a * b`: `solve(n+1, 1, 0)` reproduces Table 1 row (iii) **digit-for-digit** for all $n = 1, \dots, 14$ (`[1, 3, 6, 9, 13, 18, 23, 28, 33, 39, 46, 53, 60, 67]`).
- Growth rate (via the greedy `c = (a+1)(b+1)-1` priority queue matching `MinZtree`): `n=1000 -> 25939` (`0.2612 * n log_2^2 n`), `n=2000 -> 62552` (`0.26009`), `n=5000 -> 195177` (`0.25853`), `n=10000 -> 455255` (`0.25784`), converging toward $\frac{1}{4} n \log_2^2 n$.
- **Critical model nuance (`L1806`):** If **multiple** initial states (`|I| >= 2`) are allowed, we immediately get strictly fewer transitions already at $n = 5$ (**12** `< 13` with `|I|=2`) and $n = 7$ (**21** `< 23` with `|I|=3`), verified exhaustively over all $2^5$ / $2^7$ subsets. For the paper's intended `|I| = 1` model, our explicit 9-edge ($n=4$) and 13-edge ($n=5$) NFAs use non-homogeneous bridge vertices (e.g., `(0, 1, 2)`).

## Verdict
13.9-yr *Fund. Inform. 2014* `cs.FL` conjecture on the exact minimal transition count of single-initial-state $\varepsilon$-free NFAs for $L(E_n)$ (`solve(n+1, 1, 0) ~ (1/4) n log_2^2 n`).
Promising target to test whether non-Z-tree (overlapping / non-nested) single-initial-state $\varepsilon$-free NFAs can beat `28` at $n=8$ or `33` at $n=9$ or beat the leading constant $1/4$ (note: also double-check exact constant of Schnitger 2006 lower bound).
