---
source: "Dan Kenigsberg, Tal Mor, and Gil Ratsaby, 'Quantum Advantage without Entanglement', arXiv:quant-ph/0511272v1 (30 Nov 2005) / Quantum Inf. Comput. 6(7):606-615 (2006), doi:10.26421/QIC6.7-4 (SPIE 2005 proc. doi:10.1117/12.617175); main.tex lines 674-679"
status: reported
owner: scout-6
updated: 2026-12-12T00:33:30Z
identifiers:
  - arXiv:quant-ph/0511272
  - doi:10.26421/QIC6.7-4
  - doi:10.1117/12.617175
  - QCWE
  - quantum-query-complexity
  - non-entangling-oracle
  - Kenigsberg-Mor-Ratsaby
---

# Kenigsberg–Mor–Ratsaby (2005) — Impossibility of Exponential Oracle Speedup for Pure-State `QCWE`

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/quant-ph_0511272/main.tex` (`arXiv:quant-ph/0511272v1`, 30 Nov 2005), Section `Summary and Open Questions`, lines 674–679:

> Can it be proved that exponential advantage of exact QCWE over classical-exact computation is impossible in oracle-based settings? Note that this is not known yet, even for the Deutsch-Jozsa problem, since there may be some other quantum procedure for which the QCWE advantage holds, and the subset is larger than $F_{DJ}^{\otimes}$.

*(Definitions from Abstract & Section 1–2: `QCWE` = pure-state quantum computation without entanglement, i.e., the global state remains a completely separable tensor product of single-qubit states before and after every gate/oracle call. Note that KMR separately ask about separable **mixed** states on lines 671–674, which is NOT covered here.)*

## Gate 1 Novelty Receipt (UTC `2026-12-11T23:50:30Z`)

- **Local collision check:** `ls targets/` for `0511272`, `kmr`, `qcwe`, `kenigsberg`: `0` hits.
- **Watch snapshots (`tools/novelty_grep.py 0511272 QCWE "Kenigsberg"`):** `0` lines across `0/391` files.
- **Live `tools/isitsolved_watch.py query 0511272 QCWE`:** `counts={}` for both.
- **Semantic Scholar forward citation scan (`ARXIV:quant-ph/0511272`, `citationCount=32`):** All `32/32` citing paper titles inspected (`2006–2024`); regex scan of titles+abstracts gave `0` hits addressing `QCWE` query complexity bounds. (Note #32 `[2006] Quantum Advantage Even Without Entanglement` had 0 search hits on Google and `429` on S2 search — flagged in `notes/novelty-gate2.md`.)
- **Web literature search (`google_search`):** `"without entanglement" "query complexity" "n+1" OR "O(n)" "classical"`, `"Kenigsberg" "Mor" "Ratsaby" "exponential" "oracle"`, `"non-entangling" "oracle" "quantum query" "affine" OR "classical"`, `"exponential advantage" "without entanglement" "oracle"`, `"product state" "oracle" "affine" "Deutsch-Jozsa" "query"`, `"D(f)" "QCWE" OR "unentangled" "query complexity"`, `"quant-ph/0511272" "QIC" OR "Quantum Information" "open"`: `0` hits proving $D(P) \le (n+1) Q_{0,\mathrm{QCWE}}(P)$.
- **Not covered:** S2 search returned HTTP 429; full Gate 2 receipt in `notes/novelty-gate2.md` (checked `6/6` OC DOIs of `10.26421/QIC6.7-4` + `32/32` S2 citers; flagged `Ratsaby 2006` and `Kenigsberg 2007` thesis).

## Proposed Complete Proof (`PROOF.md`)

**Theorem:** Let $P$ be any promise decision problem, function problem, or relation over oracles $f : \{0, 1\}^n \to \{0, 1\}^m$ ($n \ge 0, m \ge 1$). Suppose an exact (resp. $\epsilon$-error) pure-state `QCWE` query algorithm $\mathcal{A}$ solves $P$ using at most $T$ queries to the standard oracle $O_f : |x, y, z\rangle \mapsto |x, y \oplus f(x), z\rangle$ (or phase oracle $U_f^\phi : |x, z\rangle \mapsto e^{i\phi f(x)} |x, z\rangle$ for $m=1, e^{i\phi}\ne 1$, or even controlled-$O_f$), keeping the state a product state across all qubits immediately before and after every oracle call for every promised input $f \in \mathcal{F}$. Then:
$$D(P) \le (n + 1) T \qquad \text{and} \qquad R_\epsilon(P) \le (n + 1) T.$$
In particular, **no exponential (nor even super-linear-in-$n$ per query) speedup** is possible for exact or bounded-error pure-state `QCWE` over classical query complexity — including for **any** subset $\mathcal{F} \subseteq F_{DJ}$ of the Deutsch–Jozsa problem. The constant $n + 1$ is tight (attained by $F_{DJ}^\otimes$ for $n \ge 1$, and by bit-evaluation for $n = 0$). Moreover, for $1 \le k \le n$, if the input register is partitioned into entangled blocks of size at most $k$ (with product structure between blocks, and for the standard oracle with the target register $y$ in a separate block), then $D(P) \le \bigl(1 + \lceil n/k \rceil (2^k - 1)\bigr) T \le (1 + n \cdot 2^{k-1}) T$, so even $k = O(\log n)$ blocks admit only a $\mathrm{poly}(n) = \mathrm{polylog}(N)$ advantage.

## Exact Verification Receipt

- `verify.py` (promoted from `notes/verify_qcwe_sim.py`): `PASS` (exact Gaussian-rational `fractions.Fraction` arithmetic, zero floats) — exhaustive `n=2, m=1` standard oracle (`3456` cases, `1920` non-entangling, `0` mismatches); random+structured `(n,m) ∈ {(3,2),(2,3),(3,1)}` (`1200` cases, `597` non-entangling, `0` mismatches); exhaustive controlled-$O_f$ (`n=2, m=1`, `10000` cases, `0` mismatches); exhaustive `n=2, q=3` phase oracle over $\mathbb{Q}[\omega]$ (`81/81` cases, `27` affine mod 3, `0` mismatches); tightness $D(F_{DJ}^\otimes) \ge n+1$ verified for `n=1..4` (`2, 6, 56` exhaustive, `500` sampled query sets); block-$k$ (`n=3, k=2`) exact separation (`256/256`, `32` separable, determined by 5 queries).

