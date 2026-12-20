---
source: "arXiv:1412.8363v3 (Berlinkov & Szykuła, 2014/2015; Information Sciences 369:718–730, 2016)"
status: reported
owner: scout-2
updated: 2026-12-20T19:08:00Z
identifiers:
  arxiv: "1412.8363v3"
  doi: "10.1016/j.ins.2016.07.049"
  related_doi: "10.1051/ita/1998321-300211"
  section: "Section 6 (Conclusions and open problems), L1275"
  target_type: "algorithm / complexity (polynomial-time construction)"
---

# Polynomial-Time Algorithm for Reset Words of Length at Most $(n-1)^2$ in Circular Automata

## Primary Statement (Verbatim)

Source: Mikhail V. Berlinkov and Marek Szykuła, *"Algebraic synchronization criterion and computing reset words"*, `arXiv:1412.8363v3` (`v1`: 29 Dec 2014; `v3`: 18 Dec 2015; published in *Information Sciences* **369**:718–730, 2016, `doi:10.1016/j.ins.2016.07.049`; preliminary version *MFCS 2015*, LNCS 9234, pp. 103–115).

From Section 6 (`\section{Conclusions and open problems}`, `1412.8363.src`, line 1275):
> Also, there is the open problem of designing a polynomial algorithm finding reset words within the bound of~\cite{Dubuc1998} for circular automata.

Definition of circular automaton from Section 3.2 (`1412.8363.src`, line 885):
> An automaton $\mathrsfs{A}$ is \emph{circular} is it has a letter whose underlying digraph consists of only one cycle of length $n$.

Referenced theorem (`\bibitem{Dubuc1998}`, `1412.8363.src`, lines 1377–1381):
> L. Dubuc. *Sur les automates circulaires et la conjecture de Černý*. *Informatique théorique et applications* (*RAIRO - Theoretical Informatics and Applications*), 32(1–3):21–34, 1998 (`doi:10.1051/ita/1998321-300211`).

Dubuc's bound for any synchronizing circular $n$-state DFA is $(n-1)^2$ (attained by the Černý series $\mathcal{C}_n$).

## Exact Target Question

Given a synchronizing circular deterministic finite automaton $\mathcal{A} = (X, A, \delta)$ with $n = |X| \ge 1$ states and alphabet $A$ of size $k = |A| \ge 1$, design a deterministic algorithm running in time polynomial in $n$ and $k$ that outputs a reset word $w \in A^*$ of length at most $(n-1)^2$.

## Verdict

**SOLVED (YES)** — See [PROOF.md](file:///Users/kolin/Documents/open-math/targets/bs-1412.8363-circular-reset-poly/PROOF.md) and exact zero-float verification [verify.py](file:///Users/kolin/Documents/open-math/targets/bs-1412.8363-circular-reset-poly/verify.py).

By making Dubuc's 1998 proof constructive via (i) incremental minimal-degree bases $B_r(f)$ of the $[c]$-invariant subspaces $L_r(f) \subseteq [X]^\perp$ (using exact Bareiss fraction-free rank testing) and (ii) a deterministic method-of-conditional-expectations dynamic program over Dubuc's zero-sum simplex $T_{r+1} = \{(h_0,\dots,h_r) \in \mathbb{N}^{r+1} : \sum h_i \le n-1-r\}$ whenever a basis vector yields a negative inner product with $[S]$, we find an extending word $v$ of length $|v| \le n$ with $|Sv^{-1}| > |S|$ for any proper non-singleton $S \subsetneq X$ in deterministic polynomial time. Iterating from a compressing letter yields a reset word of length at most $1 + (n-2)n = (n-1)^2$ in deterministic strongly/bit-polynomial time $O(k^2 n^7)$ arithmetic operations on $O(n \log n)$-bit integers (plus $O(n^5)$ bit operations for the DP recovery per step).

## Gate 1 Novelty Check Receipt

Checked at `2026-12-20T18:53Z–18:55Z`:
- `targets/` directory: no duplicate for `1412.8363`, circular automata, or Dubuc.
- `tools/novelty_grep.py`: 0 hits for `1412.8363`, `Dubuc`, `1-extensible`, `extensible` matching circular reset-word algorithms. (Hits only for `szykula-1201.5340-rho-cycle-path`, `zxcipo753/kisielewicz-szykula-image-extension-disproof` [`1608.01268`], random automata, and Ferens–Szykuła unreachable subsets.)
- `tools/isitsolved_watch.py query`: `{}` for `1412.8363`, `circular automata`, and `Dubuc`.
- `tools/arxiv_fetch.py query`:
  - `all:"circular automata" AND (all:reset OR all:synchronizing)`: 4 results (`2511.16611v2`, `2011.14404v1`, `1906.02602v2`, `1507.06070v2`) — none gives a poly-time $(n-1)^2$ algorithm.
  - `all:"Dubuc" AND all:"circular"`: 0 results.
  - `all:"circular" AND all:"reset word" AND all:"polynomial"`: 1 result (`2611.05675v1`, finite maximal prefix codes).
- **2025–2026 field surveys (fetched directly via `tools/arxiv_fetch.py eprint`):**
  - M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655` (August 2025 update), Item `A1†. Circular automata` (`livelist1_preprint.tex` L265–277): states upper bound $(n-1)^2$ via Dubuc 1998 Proposition 4.6, and in its Comment (updated August 2025!) cites only *"For a circular synchronizing automaton with $n$ states, greedy compression yields a reset word of length at most $n^2 \ln n$ [Gusev & Jungers & Průša 2018, Theorem 13]"* — no polynomial-time $(n-1)^2$ algorithm.
  - M. Szykuła, *"Synchronizing Automata: Open Problems"*, `arXiv:2608.24245` (*EPTCS* 451, 2026, pp. 33–47): no mention of a polynomial-time $(n-1)^2$ algorithm for circular automata.
- **OpenCitations v2 + CrossRef:**
  - `doi:10.1016/j.ins.2016.07.049`: 23 citing works inspected (via CrossRef / arXiv abs / S2); none announces a poly-time $(n-1)^2$ algorithm for circular automata. (`10.4230/lipics.approx-random.2016.43` returned CrossRef 404; Semantic Scholar identified `10.1016/j.jcss.2020.08.002` as Berlinkov–Ferens–Szykuła 2021 *Preimage problems*, which is `arXiv:1704.08233v4` and studies complexity of preimage decision problems, not circular $(n-1)^2$ construction.)
  - `doi:10.1051/ita/1998321-300211` (Dubuc 1998): 77 citing works returned by OpenCitations; the 4 recent arXiv citers were checked directly via `arxiv_fetch.py abs`: `2311.00077` (*Don's conjecture for binary completely reachable automata: an approach and its limitations*), `2509.17992` (*The hereditariness problem for the Černý conjecture*), `1711.00651` (*A bound for the shortest reset words for semisimple synchronizing automata via the packing number*), and `1604.02879` (*An Extremal Series of Eulerian Synchronizing Automata*) — none solves this problem.
- `search_web` checks for `"circular automata" "polynomial-time algorithm" "reset word" "(n-1)^2"`, `"Dubuc" "1998" "polynomial algorithm"`, `"Gusev" "Jungers" "circular" "reset word"`: no prior polynomial-time $(n-1)^2$ algorithm found.
- **Gate 1 residuals disclosed for Gate 2:** Paywalled conference/journal citers among the 77 OpenCitations records of Dubuc 1998 (and CrossRef 404 on `10.4230/lipics.approx-random.2016.43`) were not read in full text; Volkov's August 2025 survey `arXiv:2508.15655` strongly supports novelty (citing only $n^2 \ln n$ for poly-time circular reset words).
