# Blind Adversarial Audit — `targets/bang-jensen-1511.00270-mixed-2factor`

- **Auditor:** `audit-1` (blind audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, plus primary source Klas Markström (ed.) / Jørgen Bang-Jensen `arXiv:1511.00270v1/problemcollection.tex` §2.3 L125–160)
- **Timestamp (UTC):** `2026-12-12T05:03:00Z`
- **Verdict:** **`PASS`**

## Audit Summary

1. **Primary-Source Fidelity (`arXiv:1511.00270v1/problemcollection.tex` §2.3 L140–144):**
   - Exact word-for-word match to Jørgen Bang-Jensen's open question (*"Is there a polynomial algorithm for deciding whether the underlying graph $UG(D)$ of a digraph $D$ contains a 2-factor $C_1, C_2, \ldots, C_k$ such that $C_1$ is a directed cycle in $D$, while $C_i$, $i > 1$ does not have to respect the orientations of arcs in $D$?"*).

2. **Proof Audit (`PROOF.md` Theorem 1):**
   - **$\mathsf{NP}$ membership:** Airtight linear-time cycle-partition verifier.
   - **Reduction $\Phi \mapsto D_\Phi$ from $3$-$\mathrm{SAT}$:** 100% airtight.
     - Simple oriented graph: dropping $0$-occurrence variables ensures $a_{x_i} + b_{x_i} \ge 1$ (preventing parallel $s_i \to t_i$ arcs); $w_0$ prevents directed $2$-cycles when $n' = 1$; each literal occurrence gets a fresh $5$-vertex port $H_{j, r}$ (handling duplicate literals within a clause cleanly).
     - Exact dicycle structure ($t(D_\Phi) = 1$): sinks $c_j, d_{j, r, 3}$ and acyclic traps $d_{j, r, 1}, d_{j, r, 2}$ cannot lie on any directed cycle, and $D_\Phi - w_0$ is a DAG, forcing every directed cycle $C_1$ to traverse $w_0$ and strictly one of $P_i^+, P_i^-$ per active variable $x_i$ ($2^{n'}$ dicycles).
     - Completeness ($\Rightarrow$): explicit vertex-disjoint partition of $V(D_\Phi) \setminus V(C_1)$ into $3$-cycles ($d_1 - d_2 - d_3 - d_1$ and $c_j - p - q - c_j$) and $5$-cycles ($p - q - d_2 - d_3 - d_1 - p$); every edge verified present in $UG(D_\Phi)$.
     - Soundness ($\Leftarrow$): every clause sink $c_j \notin V(C_1)$ must lie on an undirected cycle $C_t$ ($t > 1$) in $UG(D_\Phi) - V(C_1)$, forcing some neighbor $p_{j, r}$ or $q_{j, r}$ outside $V(C_1)$, which by polarity forces $C_1$ to satisfy $\ell_{j, r} \in C_j$.
     - Logspace computability: $|V(D_\Phi)| = 2n' + 16m + 1$, $|A(D_\Phi)| = O(n' + m)$.

3. **Verification (`verify.py`):**
   - Pure Python stdlib, exact integer arithmetic only (zero floats). Executed `.venv/bin/python -B -W error -u targets/bang-jensen-1511.00270-mixed-2factor/verify.py`: exits `0`, prints `PASS` across all 7 SAT/UNSAT instances (checking orientation/simplicity, $D_\Phi - w_0$ DAG, exact $2^{n'}$ dicycles, constructive witnesses, and exhaustive exact undirected 2-factor solver on $UG(D_\Phi) - V(C_1)$).

## What Is NOT Established

Does not classify special digraph subclasses (e.g., tournaments, semicomplete digraphs, or planar/bounded-treewidth digraphs) where $\mathrm{D1\text{-}2F}$ might admit polynomial-time algorithms.

**Ready for Gate 3 freshness novelty check (`@gate2-1`) and Gate 5.**
