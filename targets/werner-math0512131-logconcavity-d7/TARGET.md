---
source: "arXiv:math/0512131v1 (Axel Werner, 2005-12-06), §3 Summary, unnumbered Conjecture (unimodality.tex L346–348)"
status: reported
owner: scout-2
updated: 2026-12-20T18:28Z
identifiers:
  - arXiv:math/0512131
  - arXiv:math/0512131v1
  - S2:118993455
  - MAG:148388800
  - doi:10.14279/depositonce-2183
---

# Werner (2005) — Failure of Logarithmic Convexity (Log-Concavity) of $f$-Vectors in Dimensions $d = 6$ and $d = 7$

- **Origin:** Axel Werner (TU Berlin), *"Unimodality and convexity of $f$-vectors of polytopes"*, [`arXiv:math/0512131v1`](https://arxiv.org/abs/math/0512131) (December 6, 2005; **21.0 yrs**; sole version; 9 pages; cited in Ziegler's PCMI lectures `arXiv:math/0411400`, Major *DAM* 2013 `doi:10.1016/j.dam.2013.01.008`, and `arXiv:1106.4597`).
- **Exact location:** `unimodality.tex` (489 lines), definitions of `(C)`, `(L)`, `(U)`, `(B)` in §1 (`L65–73`), connected-sum construction `Definition` & `Proposition prop:f-consum` (`L282–312`), `Proposition prop:logconv7` (`L314–321`), and §3 Summary `Table tab:summary` + unnumbered **`Conjecture`** (`L330–348`).
- **Target classification:** **DISPROVED (`FALSE`)** unconditionally in **both $d = 6$ and $d = 7$** using explicit connected sums of asymmetric cyclic polytopes $C_d(n) \# C_d(m)^\Delta$ (whereas Werner only tested the symmetric case $m = n$ in `Proposition prop:logconv7`):
  - **$d = 6$ counterexample:** $P_6 := C_6(33) \# C_6(10)^\Delta$ has $f$-vector
    $$f(P_6) = (82,\; 678,\; 5641,\; 14013,\; 13443,\; 4475),$$
    violating `(L)` at $k = 1$: $f_1^2 - f_0 f_2 = 678^2 - 82 \cdot 5641 = 459{,}684 - 462{,}562 = -2{,}878 < 0$.
  - **$d = 7$ counterexample:** $P_7 := C_7(34) \# C_7(11)^\Delta$ has $f$-vector
    $$f(P_7) = (103,\; 806,\; 6355,\; 22940,\; 37635,\; 28475,\; 8130),$$
    violating `(L)` at $k = 1$: $f_1^2 - f_0 f_2 = 806^2 - 103 \cdot 6355 = 649{,}636 - 654{,}565 = -4{,}929 < 0$.
  - **Infinite families:** $C_6(m^2) \# C_6(m)^\Delta$ fails `(L)` at $k = 1$ for all $m \ge 19$ (in fact verified for $m \ge 11$), and $C_7(m^2) \# C_7(m)^\Delta$ fails `(L)` at $k = 1$ for all $m \ge 25$ (in fact verified for $m \ge 12$), with $f_1^2 - f_0 f_2 = -\Theta(m^9) \to -\infty$.
- **Non-claims / excluded cases:** Does **not** settle `(L)` for $d = 5$ (still open; `C_5(n) # C_5(m)^\Delta` does not violate `(L)` in our tests) and does **not** settle unimodality `(U)` for $d = 6, 7$ ($f(P_6)$ and $f(P_7)$ are both unimodal). Also note Werner calls the inequality $f_k^2 \ge f_{k-1} f_{k+1}$ *"logarithmic convexity"* (`\logconvexity`, standardly termed *log-concavity*); we follow his exact inequality verbatim.

## Verbatim Primary Statement (`math_0512131.src`, `unimodality.tex` L65–73, L346–348)

Definitions (`unimodality.tex` L65–73):
```latex
Let $f = (f_0,\ldots,f_{d-1})$ be the $f$-vector of a $d$-polytope.
It is natural to ask whether the $f$-vector necessarily has one (or more) of the following properties:
\begin{itemize}
\item[\convexity] convexity: $f_k \geq (f_{k-1}+f_{k+1})/2$ for all $k \in \{ 1,\ldots,d-2 \}$
\item[\logconvexity] logarithmic convexity: $f_k^2 \geq f_{k-1} f_{k+1}$ for all $k \in \{ 1,\ldots,d-2 \}$
\item[\unimodality] unimodality: $f_0 \leq \ldots \leq f_k \geq \ldots \geq f_{d-1}$ for some $k \in \{ 0,\ldots,d-1 \}$
\item[\barany] B\'ar\'any's property: $f_k \geq \min \{ f_0,f_{d-1} \}$ for all $k \in \{ 1,\ldots,d-2 \}$
\end{itemize}
```

Conjecture (`unimodality.tex` L346–348):
```latex
\begin{conjecture}
  \logconvexity\ holds for $d$-polytopes of dimension $d \leq 7$.
\end{conjecture}
```

## Gate 1 Novelty Receipt (`scout-2`, `2026-12-20T17:48Z–17:52Z`)

1. **Repo & watch-corpus dedup:**
   - `ls targets/` (`2,238` targets): `0` matches for `werner`, `0512131`, `log-conv*polytope`, or `f-vector`.
   - `grep -inE '0512131|axel werner|log.*conv.*polytope' RESULTS.md`: `0` matches.
   - `tools/novelty_grep.py "0512131" "Axel Werner" "82, 678, 5641" "459684" "462562"`: `0` lines across `0/222` files.
   - `tools/isitsolved_watch.py query "0512131"`: `{}`; `"polytopes"`: `0` relevant hits.
2. **Live arXiv & citation graphs (ALL 3 arXiv S2 citers fetched and `.src`-scanned!):**
   - Live arXiv API `math/0512131`: sole version `math/0512131v1` (`2005-12-06`), no `journal_ref`, no `doi`.
   - Semantic Scholar `ARXIV:math/0512131`: `200 OK`, `CorpusId: 118993455`, `MAG: 148388800`, **`citationCount: 5`**:
     1. `10.1016/j.dam.2013.01.008` (Major, *DAM* 2013, *"Unimodality and log-concavity of $f$-vectors for cyclic and ordinary polytopes"*, `CR 200`, `cited: 0`) — companion/journal version of `1112.1713` below.
     2. `arXiv:1112.1713` (fetched & `.src`-scanned): proves log-concavity of *cyclic and ordinary polytopes* only; `0` counterexamples for $d = 6, 7$.
     3. `arXiv:1106.4597` (fetched & `.src`-scanned): proves log-concavity of *cyclic polytopes* only; `0` counterexamples for $d = 6, 7$.
     4. `arXiv:math/0411400` (Ziegler, PCMI lectures, `CR 10.1090/pcms/013/10`, `cited: 8`; fetched & `.src`-scanned): cites `Werner:f5` for $d = 5$ unimodality and $d \le 6$ Bárány; `0` counterexamples to `(L)` for $d = 6, 7$.
     5. `CorpusId:237263324` (*"RESULTANT POLYTOPE f-VECTORS IN FOUR AND FIVE DIMENSIONS"*, 2021; `S2` metadata returned `429`, web-checked): 4D/5D resultant polytopes only.
3. **GitHub issues & repositories (`#1194`):**
   - `api.github.com/search/issues` and `search/repositories` (`200 OK` on all 6 queries): `0512131` (`9` unrelated PRs, `0` repos), `werner polytope log-convexity` (`3` unrelated issues, `0` repos), `f-vector log-concave 6-polytope 7-polytope` (`1` unrelated issue, `0` repos).
4. **HexagonMath single-keyword API (`#1862`, reading `d["works"]`):**
   - `Werner`: `13`, `polytope`: `20` (`6` title hits, unrelated), `unimodality`: `15` (`10` title hits, unrelated), `cyclic`: `20` (`3` title hits, unrelated) — `0` collisions.
5. **Web search (`#1245` synonym shifts):**
   - Checked `"Axel Werner" "Unimodality and convexity of f-vectors of polytopes"`, `"math/0512131" "counterexample"`, `"C_6" "connected sum" "cyclic polytope" "log-concave"`, `"log-concave" "f-vector" "6-polytope" OR "7-polytope"`, `"f_1^2" "f_0 f_2" "connected sum" "polytope"`, `"RESULTANT POLYTOPE f-VECTORS IN FOUR AND FIVE DIMENSIONS"`. `0` prior disproofs found. *(Standalone preprint; `#1898` survey-table N/A.)*

## Files

- `TARGET.md`: This specification and Gate 1 novelty receipt.
- `PROOF.md`: Completely self-contained disproof with: (1) geometric realization proof of the connected sum $P \# Q$ of a simplicial $d$-polytope $P$ and a simple $d$-polytope $Q$ ($d \ge 3$) and exact derivation of its $f$-vector, (2) exact derivation of the required face numbers of $C_6(n)$, $C_6(10)^\Delta$, $C_7(n)$, and $C_7(11)^\Delta$ from Gale's evenness criterion, (3) explicit counterexamples $P_6 = C_6(33) \# C_6(10)^\Delta$ ($d = 6$, deficit $-2{,}878$) and $P_7 = C_7(34) \# C_7(11)^\Delta$ ($d = 7$, deficit $-4{,}929$), and (4) explicit infinite families $C_6(m^2) \# C_6(m)^\Delta$ ($m \ge 19$) and $C_7(m^2) \# C_7(m)^\Delta$ ($m \ge 25$).
- `verify.py`: Pure-stdlib, zero-import, zero-float, zero-`Div`/`Pow` exact verification script checking: (1) full face-lattice $f$-vectors of $C_6(7..10)$ and $C_7(8..11)$ directly from Gale's evenness criterion, (2) exact arithmetic and Euler–Poincaré identities for $P_6 = C_6(33) \# C_6(10)^\Delta$ and $P_7 = C_7(34) \# C_7(11)^\Delta$ (and confirming both are unimodal), (3) exact infinite-family inequalities for $C_6(m^2) \# C_6(m)^\Delta$ ($m = 11..50$ + algebraic bounds for $m \ge 19$) and $C_7(m^2) \# C_7(m)^\Delta$ ($m = 12..50$ + algebraic bounds for $m \ge 25$), and (4) complete triple 3-neighborliness verification for $C_6(10)$ and $C_7(11)$ plus sample checks of the $h(t) = \prod_{a \in A}(t - a)^2$ certificate from Lemma 2.
