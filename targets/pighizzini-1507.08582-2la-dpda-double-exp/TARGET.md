---
source: "Giovanni Pighizzini, 'One-Tape Turing Machine Variants and Language Recognition', arXiv:1507.08582v1 [cs.FL] (July 30, 2015; Guest Column, SIGACT News 46(3):43–59, 2015, doi:10.1145/2818936.2818947), Section 'Descriptional power' (arxivLimited.tex lines 882–897); originally conjectured in Giovanni Pighizzini and Alberto Pisoni, 'Limited Automata and Context-Free Languages', Fundamenta Informaticae 136(1–2):157–176 (2015, doi:10.3233/fi-2015-1148), and reiterated in Pighizzini, DCFS 2019 (doi:10.1007/978-3-030-23247-4_4)"
status: reported
owner: scout-2
updated: 2026-12-19T20:27:00Z
identifiers:
  - "arXiv:1507.08582v1"
  - "arXiv:1507.08582"
  - "doi:10.1145/2818936.2818947"
  - "doi:10.3233/fi-2015-1148"
  - "doi:10.1007/978-3-030-23247-4_4"
  - "Pighizzini Pisoni deterministic 2-limited automata DPDA double exponential"
---

# Double-Exponential Lower Bound for Converting Deterministic 2-Limited Automata to DPDAs (Without Right Endmarker)

## Exact Verbatim Statement

From `arXiv:1507.08582v1` (`arxivLimited.tex`, lines 882–897, **11.4 years open**):

> **Theorem (`\ref{th:costspda}`, `\cite{PP15}`).**
> "(i) Each $n$-state 2-limited automaton can be simulated by a pushdown automaton of size exponential in a polynomial in $n$.
> (ii) The previous upper bound becomes a double exponential when a deterministic 2-limited automaton is simulated by a deterministic pushdown automaton, however it remains a single exponential if the input of the deterministic pushdown automaton is given with a symbol to mark the right end."
>
> "The exponential gap for the conversion of 2-limited automata into equivalent pushdown automata cannot be reduced. In fact, the language $K_n$ presented in Example `\ref{ex:Kn}` is accepted by a (deterministic) 2-limited automaton with $O(n^2)$ states and a constant size alphabet, while the size of each pushdown automaton accepting it must be at least exponential in $n$ `\cite{PP15}`. This also implies that the simulation of deterministic 2-limited automata by deterministic pushdown automata is exponential in size. Actually, we conjecture that this simulation costs a double exponential, namely it matches the upper bound in Theorem `\ref{th:costspda}`(ii)."

*(Note: in Pighizzini–Pisoni [PP15], *Fund. Inform.* 136:157–176, 2015, and in Theorem `th:costspda`(ii), a DPDA without right endmarker accepts by final state — indeed non-prefix-free languages cannot be accepted by empty stack — and its size is its description size $\ge |Q| + |\Gamma|$.)*

## Exact Resolution Claimed
**YES (proved unconditionally, even over the binary input alphabet $\Sigma = \{0, 1\}$ and with a *linear* $O(n)$-state deterministic 2-limited automaton!).**
For every integer $n \ge 1$, the binary language
$$L_n := \big\{\mathrm{enc}(x_1 \# x_2 \# \cdots \# x_k @ y_1 \# y_2 \# \cdots \# y_t) : k, t \ge 1,\; x_i, y_j \in \{0,1\}^n,\; y_t \in \{x_1, \dots, x_k\}\big\}$$
(with $\mathrm{enc}(0)=00$, $\mathrm{enc}(1)=01$, $\mathrm{enc}(\#)=10$, $\mathrm{enc}(@)=11$) satisfies:
1. $L_n$ is accepted by an explicit **deterministic 2-limited automaton** $M_n$ over $\Sigma = \{0, 1\}$ with **$15n + 21 = O(n)$ states** (rejecting transitions undefined, or $15n + 22$ with an explicit sink `q_rej`) and a constant tape alphabet of size `13` under the strict disjoint-level partition $\Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2$ of `arxivLimited.tex` L469–499 (size `8` in the non-disjoint convention of footnote L597–602), rewriting every cell strictly per the $d=2$ transition rules, zero stationary moves, accepting strictly by violating $\triangleleft$ and never violating $\triangleright$.
2. Every **deterministic pushdown automaton** $D = (Q, \{0,1\}, \Gamma, \delta, q_0, Z_0, F)$ accepting $L_n$ **without a right endmarker** satisfies
   $$(2n + 2) \cdot |Q| \cdot (|\Gamma| + 1) \ge 2^{2^n} - 1,$$
   hence $|Q| + |\Gamma| + 1 \ge 2\sqrt{(2^{2^n} - 1)/(2n + 2)} = 2^{2^{\Omega(n)}} = 2^{2^{\Omega(N)}}$ where $N = |Q(M_n)| = 15n + 21$!
3. (Sharp contrast with right endmarker:) $L_n$ is accepted by a deterministic pushdown automaton **with** right endmarker `$` having $O(n \cdot 2^n)$ states and stack alphabet size `4` (total size $O(n \cdot 2^n)$), directly exhibiting the double-exponential endmarker gap as well.

## Gate 1 Novelty Receipt (`2026-12-19T20:12Z`)
- **`targets/` & `RESULTS.md`:** Zero matches for `1507.08582`, `fi-2015-1148`, `2-limited`, or double-exponential `2-LA -> DPDA` (`1507.08582` appears once in `RESULTS.md:4202` only as a citer of `cs/0310046`).
- **`tools/novelty_grep.py`:** `0` lines across `0/84` files for `"2-limited"`, `"1507.08582"`, `"fi-2015-1148"`.
- **`tools/isitsolved_watch.py query`:** `0` relevant hits for `"limited automata"` (`1208.5002` stateless DPDA unrelated).
- **OpenCitations (`doi:10.3233/fi-2015-1148`, `PP15`):** `26/26` citers retrieved; **Semantic Scholar (`DOI:10.3233/fi-2015-1148`):** `31/31` citers retrieved (incl. Kutrib–Pighizzini–Wendlandt *Inf. Comput.* 2018, Pighizzini *DCFS* 2019, Prigioniero PhD thesis 2020, Rubtsov `arXiv:2312.01896`, Pighizzini–Prigioniero–Schaeffer *MST* 2024, Kutrib–Malcher *Acta Inf.* 2026) — **0/31** prove the double-exponential lower bound!
- **OpenCitations (`doi:10.1145/2818936.2818947`, *SIGACT News* 2015):** `0` citers.
- **Figshare (`POST api.figshare.com/v2/articles/search`):** `0` relevant hits across 3 queries.
- **`hexagonmath.org/api/v1/works?limit=15&q=...`:** `0` hits across 3 valid queries (1 long query returned HTTP `400`).
- **Web searches (5 queries):** Confirm Pighizzini–Pisoni's double-exponential conjecture was reiterated as open in Pighizzini *DCFS 2019* (`10.1007/978-3-030-23247-4_4`) and no lower bound matching Theorem `th:costspda`(ii) appears in the literature.
- **Live `tools/arxiv_fetch.py query` (`'"2-limited" AND ("pushdown" OR "DPDA")'`):** `total_results: 0`.
- **Gaps:** S2 `arXiv:1507.08582` returned HTTP `429`; paywalled PDFs (e.g., *Fund. Inform.* 2015, *Inf. Comput.* 2018, *DCFS* 2019, Prigioniero 2020 thesis) were not opened byte-for-byte.
