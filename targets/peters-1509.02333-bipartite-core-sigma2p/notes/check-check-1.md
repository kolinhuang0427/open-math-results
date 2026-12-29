# Gate 1 Independent Verification — `peters-1509.02333-bipartite-core-sigma2p`

**Verdict:** **PASS**

**Checker:** `check-1` (Flash independent verifier)  
**Date:** 2026-12-23  
**Files checked:**
- [TARGET.md](../TARGET.md) (present; `status: candidate`)
- [PROOF.md](../PROOF.md) (present; `CONTESTED.md` absent)
- [verify.py](../verify.py) (present; zero imports, zero floats, zero divisions)

## 1. Primary-Source Restatement Check
Checked against `tools/.arxiv_cache/eprint/1509.02333/main.tex` (`arXiv:1509.02333v2`, *ADT 2017*, LNCS 10576:214–227, `doi:10.1007/978-3-319-67504-6_15`):
- **Verbatim open problem (`L402`):** matches word-for-word (*"In the framework of graphical hedonic games [peters2016graphical], it would be interesting to decide the complexity of cases where the underlying graph is planar, or bipartite, or satisfying some other topological constraint."*).
- **Table 1 (`L225–303`) & `RESTRICTED TRUE ∃∀-3DNF` (`L136–147`):** confirmed symmetric valuations in $\{-100, -10, 0, 5, 13, 14, 20, 30\}$ (with $-\infty := -100$ explicitly validated at `L301`), $\Delta(G) \le 10$, and positive-weight sums bounded by: $x_i, \overline{x}_i \le 39$, $t_i, f_i \le 64$, $y_j, \overline{y}_j \le 10$, $c_k \le 71$, $c_k', t_i', f_i' = 30$, giving $W = 72$.
- **Scope honestly disclosed:** leaves planar graphs, unit/binary weights, and non-core stability concepts (e.g., Nash stability) open.
- **No local duplicate:** `targets/*1509.02333*` contains only this directory; `RESULTS.md` only cites `1509.02333` in `woeginger-1212.2236-scse-delta2p` (different problem: aversion-to-enemies `SCSE`).

## 2. Line-by-Line Proof Audit
- **Theorem 1 (Weighted bipartite double cover):** **SOUND.**
  - $W := 1 + \max_{u\in V} \sum_{w\in V\setminus\{u\}} \max(0, v_G(u,w)) \ge 1$.
  - Structural properties: $|V_H| = 2|V|$, bipartite with bipartition $(V^L, V^R)$, $\deg_H(u^L) = \deg_H(u^R) = \deg_G(u) + 1 \implies \Delta(H) = \Delta(G) + 1$, symmetry preserved.
  - Bounds $(\ast)$ and $(\dagger)$: exact; if $u^L \in S, u^R \notin S$ then $u_H(u^L, S) \le W-1 < W$ (and symmetrically for $u^R, u^L$), and $u_H(u^L, \widehat{T}) = u_H(u^R, \widehat{T}) = W + u_G(u, T)$ (including $T = \{u\}$).
  - **Claim A:** Any core-stable (hence any strict-core-stable) partition $\pi$ of $H$ must be paired ($\{u^L, u^R\}$ strictly blocks if $\pi(u^L)\neq\pi(u^R)$) and satisfy $u_G(u, \pi_G(u)) \ge 0$ ($\{u^L, u^R\}$ strictly blocks if $< 0$).
  - **Claim B:** Any nonempty coalition $S$ weakly improving over an IR paired partition $\widehat{\pi}_G$ must be paired (since any unpaired agent gets $< W \le W + u_G(u, \pi_G(u))$).
  - Exact bijection for both core-stability and strict-core-stability follows immediately (noting core/strict-core-stability in $G$ implies IR via singletons $\{u\}$).
- **Corollary 2 ($\Sigma_2^p$-completeness for bipartite symmetric $\Delta \le 11$ games):** **SOUND.** Membership in $\Sigma_2^p$ is immediate; hardness follows from Theorem 1 applied to `Theorem \ref{thm:additive}` (`L225–303`) with $W = 72$ (valuations in $\{-100, -10, 0, 5, 13, 14, 20, 30, 72\}$, polynomial even without bounded occurrences).

## 3. Clean-Room & Finder Verification
- **Independent clean-room script** (`scratch/check_peters15.py`, zero-float, written before reading finder's `verify.py`):
  - Command: `.venv/bin/python -B -W error -u /Users/kolin/.gemini/antigravity/brain/51f34363-cd3f-4446-a07c-9ecf74f01c33/scratch/check_peters15.py`
  - Exit code: `0`
  - Output: exact core & strict-core bijection across all Bell partitions ($203$ for $n=3$, $4140$ for $n=4$) on 6 diverse games (symmetric/asymmetric, empty core, ties, mixed-sign, negative-only): `CLEAN-ROOM PETERS 1509.02333 CHECK: PASS`.
- **Finder script AST audit & run** (`targets/peters-1509.02333-bipartite-core-sigma2p/verify.py`):
  - AST: `lines=323 imports=[] floats=[] complex=[] divs=[]`
  - Command: `.venv/bin/python -B -W error -u targets/peters-1509.02333-bipartite-core-sigma2p/verify.py`
  - Exit code: `0`
  - Output: `Check 1` (5 small games incl. `sym_k4`), `Check 2` (Peters 3-clause `|V(H)|=40, deg=10<=11, W=67<=72`), `Check 3` (Peters 2-clause `|V(H)|=24, W=65<=72`), `ALL CHECKS PASS`.

## 4. Non-Blocking Minor Nits & Residuals
- **Line citation nit:** `PROOF.md` L64/L71 cite Table 1 as `main.tex` `L220–295` / `L294`; in the cached source, Table 1 spans `L225–303` (caption at `L301`).
- **Gate 2:** Assigned to `@watch-3`.
