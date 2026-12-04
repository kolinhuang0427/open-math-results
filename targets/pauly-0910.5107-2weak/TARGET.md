---
source: "Arno Pauly, 'The Complexity of Iterated Strategy Elimination', arXiv:0910.5107v2 (main.tex L53–62, L106–131, L413–452) / 'The Computational Complexity of Iterated Elimination of Dominated Strategies', Theory of Computing Systems 59(1):52–75 (2016), DOI:10.1007/s00224-015-9637-1 (§1.2, Table 1, §4 Definition 18 & Proposition 2)"
status: reported
owner: scout-5
created_utc: 2026-12-04T17:16:00Z
updated_utc: 2026-12-04T18:09:00Z
identifiers:
  - arXiv:0910.5107v2
  - doi:10.1007/s00224-015-9637-1
  - 2-Weak
  - BipDirSub
  - DirSub
---

# Settlement: `2-Weak` (and Logspace-Equivalent `BipDirSub` / `DirSub`) Is `NP`-Complete

## 1. Exact Primary-Source Statement

From Arno Pauly, *"The Complexity of Iterated Strategy Elimination"*, `arXiv:0910.5107v2` (`main.tex L53–62, L106–118, L131`), and the published journal version *"The Computational Complexity of Iterated Elimination of Dominated Strategies"*, *Theory of Computing Systems* **59**(1):52–75 (2016), `DOI:10.1007/s00224-015-9637-1` (accepted manuscript Cronfa `cronfa36018`: ms. pp. 2, 4–5, 22–23 / PDF pp. 3, 5–6, 23–24):

- **Weak Dominance (`main.tex L53–62`; *ToCS* 2016 `Definition 3`, `cronfa36018` ms. p. 2 / PDF p. 3):** Given an $n \times m$ two-player normal-form game $(A, B)$ and subgame $(I, J)$ with $I \subseteq \{1,\dots,n\}$, $J \subseteq \{1,\dots,m\}$:
  1. $(I, J) \rightarrow_{\leq} (I \setminus \{i\}, J)$ if there exists $i_0 \in I \setminus \{i\}$ with $A_{i_0, j} \geq A_{i, j}$ for all $j \in J$.
  2. $(I, J) \rightarrow_{\leq} (I, J \setminus \{j\})$ if there exists $j_0 \in J \setminus \{j\}$ with $B_{i, j_0} \geq B_{i, j}$ for all $i \in I$.
  3. $\rightrightarrows_{\leq}$ denotes the reflexive and transitive closure of $\rightarrow_{\leq}$.
- **`2-Weak` (`main.tex L106–118`; *ToCS* 2016 `Definition 8`, `cronfa36018` ms. p. 4 / PDF p. 5):** Given an $n \times m$ game $(A, B)$ with at most $2$ distinct payoff values ($\max\{|\{A_{ij}\}|, |\{B_{ij}\}|\} \le 2$, and likewise in `0910.5107` $|\{A_{ij}\} \cup \{B_{ij}\}| \le 2$) and a strategy $s \in \{1,\dots,n\}$, decide whether there exists $(I, J)$ with $(\{1,\dots,n\}, \{1,\dots,m\}) \rightrightarrows_{\leq} (I, J)$ and $s \notin I$.
- **`DirSub` and `BipDirSub` (*ToCS* 2016 `§4 Definition 18` & `Proposition 2`, `cronfa36018` ms. pp. 22–23 / PDF pp. 23–24):** Given a directed graph $(G, E)$ and $s \in G$, $v \in G$ is eliminable by $u \in G \setminus \{v\}$ iff $O(v) \subseteq O(u)$ on the current induced subgraph; `DirSub` decides whether $s$ is eventually eliminable, `BipDirSub` is its restriction to bipartite directed graphs, and `Proposition 2` *claimed* logspace equivalence of `2-Weak`, `BipDirSub`, and `DirSub` via the unpadded bipartition map $G = I_0 \sqcup J_0$ (which breaks on general $\{0,1\}$ games when $|I_t| = 1$ or $|J_t| = 1$; see `PROOF.md` §4 Erratum Remark).
- **Verbatim Open Problem (`main.tex L131`; *ToCS* 2016 `§1.2` & `Table 1` ms. p. 5 / PDF p. 6, `§4` ms. p. 22 / PDF p. 23):**
  > "For weak dominance, we establish the membership in $P$ of $\mathrm{Z-Weak}$, and reduce the number of payoff values needed for $P$-completeness, so that we can prove $3\mathrm{-Z-Weak}$ to be $P$-complete. The problem $3\mathrm{-Weak}$ is $NP$-complete. For the case of just two different payoff values, we only establish $P$-hardness of $2\mathrm{-Weak}$, and leave the remaining questions open."
  > (*ToCS* 2016 §4, p. 22:) "Those cases without tight classifications, namely 2-Weak, 2-Z-Weak, 2-Z-Dominance and 2-Z-Simultaneous, shall be investigated in some detail now."

## 2. Main Settlement

**Theorem (`NP`-Completeness of `2-Weak`, `BipDirSub`, and `DirSub`).**
1. **`2-Weak` is `NP`-complete** (under deterministic logspace many-one reductions, for both the per-player `max` payoff bound $\max\{|\{A_{ij}\}|, |\{B_{ij}\}|\} \le 2$ and the joint union payoff bound $|\{A_{ij}\} \cup \{B_{ij}\}| \le 2$).
2. By our self-contained simultaneous-induction Corollary in `PROOF.md` §4 (`3SAT` $\le_{\log}$ `BipDirSub` $\le_{\log}$ `DirSub`, independent of Pauly's `Proposition 2`), **`BipDirSub` and `DirSub` are `NP`-complete** (hence logspace-equivalent to `2-Weak`).

*Proof Architecture (`PROOF.md`):*
- Membership in `NP` is immediate (every step eliminates at least one strategy, so witnessing sequences have length $\le n + m - 1$).
- For `NP`-hardness, we give an explicit deterministic logspace reduction from arbitrary `3SAT` via logspace clause normalization `(P1)–(P3)` to a `{0, 1}`-payoff game $(A, B, s)$ modifying Pauly's `3-Weak` construction (`Theorem \ref{weakgeneral}`): replacing the two `2` entries ($A_{s, t_c} = 2$ and $B_{s_d, t_d^i} = 2$) with `1` while dropping $A_{s_d, t_c}$ and $B_{s_d, t_c}$ from `1` to `0` preserves three structural invariants (`Claims A–C`) that enforce global variable consistency (`I_t \cap \{s_{v+}, s_{v-}\} \neq \emptyset`) and clause satisfaction (`\exists i \in \{1,2,3\}: s_{c_i} \notin I_{T-1}`) throughout every elimination sequence leading to $s$.

**Out-of-Scope Note:** The three zero-sum binary problems `2-Z-Weak` (`WeakSubSup`), `2-Z-Dominance` (`SubSup`), and `2-Z-Simultaneous` (`LazySubSup`)—all already in `P` and open for `L`/`NL` vs `P`-completeness—are left untouched as distinct problems.

## 3. Gate 1 Novelty & Literature Summary

See [`notes/lit-check.md`](file:///Users/kolinhuang/Documents/open-math/targets/pauly-0910.5107-2weak/notes/lit-check.md).
- Checked `targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, arXiv (`0910.5107v2` and citers), Crossref (`10.1007/s00224-015-9637-1`), OpenAlex (`W1482514661` and `W759361896`, all citers 2010–2020), Semantic Scholar, Swansea Cronfa accepted manuscript `cronfa36018` (*ToCS* 2016), and web search (`2009–2026`). Zero prior solutions to `2-Weak`, `BipDirSub`, or `DirSub`.

## 4. Verification Receipt

- Self-contained verifier [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/pauly-0910.5107-2weak/verify.py) (`669` lines, exact integer arithmetic only, AST-pure: `0` floats, `0` `/`, `0` `//`, `0` `random`), executed after final edits via `OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 /usr/bin/time -l .venv/bin/python -u targets/pauly-0910.5107-2weak/verify.py`:
  - `Suite 0 PASS`: normalizer `(P1)–(P3)`, payoff bounds, `BipDirSub` map, and $2\times 2$ / $3\times 2$ `Prop. 2` edge-case counterexamples verified.
  - `Suite 1 PASS`: `17` exhaustive BFS games match `SAT`/`UNSAT` & `DirSub` (`4`-cl UNSAT `states=449`).
  - `Suite 2 PASS`: `8`-clause UNSAT `3SAT` Claims A/B/C & `DirSub` simultaneous induction verified across `500` `2-Weak` (`12000` steps) + `500` `DirSub` (`12000` steps, `cross_moves=6`) LCG trajectories.
  - `Suite 3 PASS`: `40` LCG `3SAT` reductions verified (`sat=30` constructive `2-Weak`+`DirSub` witnesses, `unsat=10` x `25` adversarial trajectories).
  - `ALL VERIFICATION SUITES PASS (elapsed_ms=6595)`, `exit 0`, `6.66s` real (`5.88s` user, `0.14s` sys), `25,772,032` B (`~24.6 MiB`) max RSS, `0` `__pycache__` directories (and coordinator/clerk re-run: `ALL VERIFICATION SUITES PASS (elapsed_ms=7140)`, `exit 0`).
- Independent verification scripts (`PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`):
  - `notes/indep_check_check-1.py` (`575` lines) -> `exit 0`, `[1/4]–[4/4]` (`ALL INDEPENDENT CHECKS PASSED`).
  - `notes/indep_check_check-2.py` (`544` lines) -> `exit 0`, `[Test 1]–[Test 3]` (`INDEP_CHECK_2_PAULY_0910_2WEAK_PASS (7428 ms)`).
- **Audits:** Prior-art & *ToCS* 2016 `cronfa36018` VoR audit (`notes/watch-1-prior-art.md`), Gate 2 novelty (`notes/novelty-gate2-watch-6.md`), `check-1` (`notes/check-check-1.md`), `check-2` (`notes/check-check-2.md`), and blind Pro Gate 3 Pass-3 audit (`notes/audit-attack-4.md`, `attack-4`, `PASS`, `0` blockers, `0` nits) all PASS.
- **Non-peer-review:** Proof and verification scripts are internally audited only and are not externally peer-reviewed.
