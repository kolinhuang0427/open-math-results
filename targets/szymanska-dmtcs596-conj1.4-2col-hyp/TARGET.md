# `szymanska-dmtcs596-conj1.4-2col-hyp`

- **source:** Edyta Szymańska, *"The complexity of 2-coloring and strong coloring in uniform hypergraphs of high minimum degree"*, *Discrete Mathematics & Theoretical Computer Science* (DMTCS) vol. 15:2, 2013, pp. 121–138, Section 1 (pp. 122–123), Conjecture 1.4 (`doi:10.46298/dmtcs.596`, `HAL hal-00980762v1`)
- **status:** reported
- **verdict:** resolved
- **owner:** scout-6
- **updated:** 2026-12-31T01:43:30Z
- **identifiers:** `doi:10.46298/dmtcs.596`, `HAL:hal-00980762v1`, `Szymanska`, `Pi^{r,l}(2,c)`, `l-wise degree`, `2-coloring`, `Conjecture 1.4`

## Verbatim Statement (DMTCS 15:2, 2013, p. 122, Conjecture 1.4)

> **Conjecture 1.4** For every $r \ge 3$ and $1 \le l < r$, the problem $\Pi^{r,l}(2, c)$ is in $\mathbf{P}$, for $c > 1 - \frac{1}{2^{r-l-1}}$.

*(Here $\Pi^{r,l}(2, c)$ — also written $\Pi_{r,l}(2, c)$ — is the decision problem of determining whether a simple $n$-vertex $r$-uniform hypergraph $H$ with minimum $l$-wise degree $\delta_l(H) \ge c \binom{n-l}{r-l}$ is $2$-colorable. Szymańska's Theorem 1.3 proves $\mathsf{NP}$-completeness for $c < 1 - \frac{1}{2^{r-l-1}}$ for all $1 \le l < r$, and proves membership in $\mathsf{P}$ for $l = 1, 2$ and $c > 1 - \frac{1}{2^{r-l-1}}$ via $O(\log n)$-sized cores and reduction to `2-SAT`. Note: `targets/szymanska-dmtcs596-strong-3graph-k5-dichotomy/` covers the separate strong-coloring problem from §§5–6.)*

## Resolution Summary (`PROOF.md`, `AUDIT.md`, `verify.py`)

**Proved TRUE, constructively and unconditionally (completing the $\mathsf{P}$ vs. $\mathsf{NP}$-complete dichotomy of Theorem 1.3):**

1. **Theorem 1 (Deterministic polynomial-time decision & constructive $2$-coloring):** For every fixed integer $r \ge 3$, every $1 \le l < r$, and every real $c \in \bigl(1 - 2^{-(r-l-1)}, 1\bigr]$, $\Pi^{r,l}(2, c) \in \mathsf{P}$, solved deterministically in worst-case time $O(\max\{n^{m+l}\log n,\, n^{C_1 + 2l - 2 + r}\})$ (outputting a proper $2$-coloring whenever one exists).
   - **Core construction (Lemmas 1–3):** Fixing a rational $\epsilon \in (0, c - (1 - 2^{-(r-l-1)}))$, greedy bipartite domination with active pruning constructs in $O(n^{m+l}\log n)$ time a core $K \subseteq V$ of size $|K| \le C_1 \log_2 n + m$ such that every link $(r-l)$-graph $G(S)[K]$ ($S \in \binom{V \setminus K}{l}$) is non-bipartite. Lemmas 2–3 also cleanly repair two technical slips in Szymańska's §4 VoR (Observation 4.2 p. 128 fails at $s = 4$ where $18/8 = 9/4 > 2$; Lemma 4.5 p. 130 omitted the disjointness ratio $\binom{n-l}{m}/\binom{n}{m} < 1$).
   - **Complete $l$-Uniform Partition (`ClP`, Lemmas 4–5):** For each proper $2$-coloring $f$ of $H[K]$, non-bipartiteness enforces $T_0(f) \cup T_1(f) = \binom{W}{l}$ ($W = V \setminus K$), forcing every valid partition of an induced subinstance to lie within Hamming distance $(l-1, l-1)$ of every global solution (Lemma 4). Incremental Hamming-ball repair (`Solve-ClP`, Lemma 5) finds a seed solution $(R_0, B_0)$ in $O((w+1)^{3l-1})$ time, and checking all $(w+1)^{2(l-1)}$ candidates in $\mathcal{B}(R_0, B_0)$ against all edges of $H$ decides $\Pi^{r,l}(2, c)$ and recovers every proper $2$-coloring extending $f$.
2. **Corollary 2 (Exact counting):** Within the same deterministic polynomial time (with $O(\log n)$-bit count), $\#\Pi^{r,l}(2, c) \in \mathsf{P}$ for all $r \ge 3$, $1 \le l < r$, $c > 1 - 2^{-(r-l-1)}$, extending Szymańska's Corollary 4.10 from $l = 1$ to all $1 \le l < r$.

## Audit, Verification & Novelty Status

- **Independent blind Pro audit:** **`PASS`** ([AUDIT.md](AUDIT.md)) — 0 fatal flaws, 0 blocking patches; 4 minor polish nits applied in [PROOF.md](PROOF.md) and [verify.py](verify.py).
- **Mechanical verifier:** [verify.py](verify.py) (pure stdlib, exact integer/`Fraction` arithmetic, AST zero-float guard, `-B -W error -u`, exit `0`, `ALL_SZYMANSKA_CONJ1_4_PROBES_PASSED`) plus independent probe `notes/audit2_probe_szy.py` (`RC=0`, `AST_ZERO_FLOAT_OK`).
- **Independent Gate 3 novelty audit:** **`G3_PASS`** (`notes/novelty-g3-watch-3-20261231.md`) — 100% citer clearance (`dmtcs.596`: `OA W2530850177 cbc=2 [2019:1, 2014:1]`, `0` in `2020–2026`, `S2 DOI 0/0 next=None`, `CR=0`, `OCv2=0`; `WG 2010` `3/3` & `IPL 2012` `3/3` cleared incl. `2026:1` = `arXiv:2401.17219`). Reported in `RESULTS.md`.
