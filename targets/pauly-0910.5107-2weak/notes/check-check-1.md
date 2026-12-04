# Gate 1+2 Independent Verification Report — `targets/pauly-0910.5107-2weak/` (`check-1`)

**Verdict:** **PASS** (`0` blockers, `0` nits).

---

## 1. Gate 1 — Primary Source & Settlement Alignment

Checked `targets/pauly-0910.5107-2weak/TARGET.md` and `PROOF.md` directly against `tools/.arxiv_cache/eprint/0910.5107_tex/main.tex` (`L45–145, L405–452`):

- **Weak Dominance & `2-Weak` (`main.tex L53–62, L106–118`):**
  - `L53–62`: $(I, J) \rightarrow_\leq (I \setminus \{i\}, J)$ iff $\exists i_0 \in I \setminus \{i\}: \forall j \in J, A_{i_0,j} \ge A_{i,j}$ (and symmetrically for columns via $B$); $\rightrightarrows_\leq$ is its reflexive-transitive closure.
  - `L106–118`: `Weak` asks whether $\exists (I, J)$ with $(\{1,\dots,n\}, \{1,\dots,m\}) \rightrightarrows_\leq (I, J)$ and $i \notin I$; `k-Weak` restricts to at most $k$ distinct payoff values. (Swansea Cronfa AM `cronfa36018` / *Theory of Computing Systems* **59**(1):52–75, 2016 defines `2-Weak` via $\max\{|\{A_{ij}\}|, |\{B_{ij}\}|\} \le 2$; our $\{0,1\}$ reduction achieves `= 2` for both definitions.)
- **Open Problem Statement (`main.tex L131`):**
  - Verbatim matches: *"The problem $3\mathrm{-Weak}$ is $NP$-complete. For the case of just two different payoff values, we only establish $P$-hardness of $2\mathrm{-Weak}$, and leave the remaining questions open."*
- **Reduction Template (`Theorem \ref{weakgeneral}`, `main.tex L413–452`):**
  - Original `3-Weak` construction uses payoffs $\{0,1,2\}$ with $A_{s, t_c} = 2$ and $B_{s_d, t_d^i} = 2$, leaving `2-Weak` open; `PROOF.md` modifies $(A, B)$ to $\{0,1\}$ while strengthening the clause normalizer `(P1)–(P3)`.
  - Paywall disclosure: Springer *Theory of Computing Systems* **59**(1):52–75 (2016, `doi:10.1007/s00224-015-9637-1`) publisher PDF is paywalled; verified directly against `arXiv:0910.5107v2/main.tex` (and `notes/lit-check.md` records Swansea Cronfa `cronfa36018` AM check).

---

## 2. Gate 2 — Mathematical Audit of `PROOF.md` (`L1–100`)

- **Logspace Normalizer `(P1)–(P3)` (`L17–32`):**
  - Drops tautologies, deduplicates and sorts literals per clause, deduplicates $k_r = 3$ clauses by scanning earlier $r' < r$ in $O(\log |\Psi|)$ space, expands $k_r = 2$ into $2$ clauses with a fresh local variable $u_r$, expands $k_r = 1$ into $4$ clauses with fresh $u_r, v_r$, and emits $(y_1 \lor y_2 \lor y_3)$ if all clauses were tautological.
  - Guarantees $|C| \ge 1$ `(P1)`, $|V| \ge 3$, $3$ distinct variables per clause `(P2)`, and distinct $3$-literal sets across clauses `(P3)`, preserving satisfiability.
- **Binary Reduction & Soundness (`L35–77`):**
  - Payoff values in both $A$ and $B$ contain both $0$ and $1$ (`|V| >= 3, |C| >= 1`).
  - $(\Rightarrow)$ Eliminates $s_{v+}$ if $\alpha(v) = \mathrm{T}$ else $s_{v-}$ (identical rows in $A$); eliminates each $t_c$ via $t_c^q$ for a true literal $c_q$ (by `(P2)`, $\neg c_q \notin \{c_1, c_2, c_3\}$ so $B_{s_\ell, t_c} = 0$ on non-clause surviving literals, while surviving clause literals have $B = 1$ on both $t_c^q$ and $t_c$, and $B_{s, t_c} = B_{s_d, t_c} = 0$); eliminates $s$ via $s_0 \in I_1$ (`|C| >= 1`).
- **Completeness Invariants `Claims A–C` (`L78–98`):**
  - `Claim A`: As long as $s \in I_t$ ($t \le T-1$), some $t_d^q \in J_t$ protects $s_d$ (unique $1$ in column $t_d^q$), and $s_d \in I_t$ protects the last surviving $t_d^q$ (only $t_d^1, t_d^2, t_d^3$ have $1$ in row $s_d$).
  - `Claim B`: Both $t_v \in J_t$ (row $s$ separates $t_v$ from all $t_c, t_c^q$, and surviving $r_v \in I_t \cap \{s_{v+}, s_{v-}\}$ separates $t_v$ from $t_{v'}$ for $v' \neq v$) and $I_t \cap \{s_{v+}, s_{v-}\} \neq \emptyset$ (column $t_v$ protects the sole survivor) hold throughout $0 \le t \le T - 1$.
  - `Claim C`: Removing $s$ at $T - 1 \to T$ requires all $t_c \notin J_{T-1}$; at the step $t < T - 1$ eliminating $t_c$ by $c' \in J_t \setminus \{t_c\}$, conditions `(P2)` and `(P3)` rule out $c' = t_{c'}$ ($c' \neq c$), $c' = t_d^q$ (only $2$ literal $1$s), and $c' = t_v$ ($1$-variable rows only) whenever $\{s_{c_1}, s_{c_2}, s_{c_3}\} \subseteq I_t$, forcing some $s_{c_i} \notin I_{T-1}$.
  - Extracted $\alpha(v) = \mathrm{T} \iff s_{v+} \notin I_{T-1}$ consistently satisfies every clause (`Claim B` ensures $s_{v-} \notin I_{T-1} \implies s_{v+} \in I_{T-1} \implies \alpha(v)=\mathrm{F}$).
- **`BipDirSub` / `DirSub` Equivalence (`L100`):**
  - On the Proposition 2 bipartite digraph $G = I_0 \sqcup J_0$, any cross-player elimination requires empty active out-neighborhood on the opposite side; `Claims A–B` keep $|I_t| \ge |C| + |V| + 1 \ge 5$ and $|J_t| \ge |C| + |V| \ge 4$ for all $0 \le t \le T-1$, so an empty-out-neighborhood vertex is simultaneously dominated by any surviving strategy on its own side.

---

## 3. Blind Independent Verification (`notes/indep_check_check-1.py`) & Author Verifier (`verify.py`)

### 3.1 Blind Independent Verifier (`notes/indep_check_check-1.py`, 575 lines)
Written and executed strictly before reading `verify.py`:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/pauly-0910.5107-2weak/notes/indep_check_check-1.py`
- Output:
  - `[1/4] Normalizer (P1)-(P3) equisatisfiability + binary game PASS: formulas=24`
  - `[2/4] Exact Exhaustive BFS (2-Weak == BipDirSub == 3SAT) PASS: bfs_states=4419`
  - `[3/4] 8-clause UNSAT Claims A/B/C + DirSub invariance PASS: steps_2weak=12000, steps_dirsub=12000` (500 `2-Weak` + 500 `allow_cross=True` `DirSub` trajectories)
  - `[4/4] LCG 3SAT stress PASS: sat=39, unsat=1`
  - `ALL INDEPENDENT CHECKS PASSED`
- Resources & AST: `14.49 real` (`10.61 user`, `0.62 sys`), `20,103,168` B max RSS (`~19.2 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`.

### 3.2 Author Verifier (`verify.py`, 610 lines)
Read in full (`L1–610`) and executed after `indep_check_check-1.py` passed:
- Command: `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/pauly-0910.5107-2weak/verify.py`
- Output:
  - `Suite 0 PASS: normalizer (P1)-(P3), payoff bounds, and Prop. 2 BipDirSub equivalence verified.`
  - `Suite 1 PASS: 17 exhaustive BFS games match SAT/UNSAT & DirSub (4-cl UNSAT states=449).`
  - `Suite 2 PASS: 8-clause UNSAT 3SAT Claims A/B/C & DirSub invariance verified across 1000 LCG trajectories (24000 steps).`
  - `Suite 3 PASS: 40 LCG 3SAT reductions verified (sat=30 constructive 2-Weak+DirSub witnesses, unsat=10 x 25 adversarial trajectories).`
  - `ALL VERIFICATION SUITES PASS (elapsed_ms=9036)`
- Resources & AST: `9.16 real` (`6.76 user`, `0.41 sys`), `24,936,448` B max RSS (`~23.8 MiB`), `exit 0`; AST purity: `{'floats': [], 'divs': [], 'random': []}`; `0` `__pycache__` directories.
