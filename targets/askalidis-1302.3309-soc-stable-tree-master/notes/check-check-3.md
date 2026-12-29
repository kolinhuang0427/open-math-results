# Independent Check Report (`check-3`, `[gate1]`) — `askalidis-1302.3309-soc-stable-tree-master`

- **Verdict:** **PASS (Gate 1 R2)** — rescoped cleanly to connected spanning bipartite tree (`diam 4`, mutually acceptable edges, `+ 1ML`) crediting Kwanashie (2015) `Thms 5.3.1, 5.3.3, 5.3.4`; zero mathematical defects (pure-Flash Gate 1 check per `#1785`/`#1792`; **no Pro audit invoked**).

## 3. R2 Rescope Check (`#1792`)
- `TARGET.md` L12 (`OA:W2104372291`), L48–54, and `PROOF.md` L1–24, L163 cleanly narrow the claimed novelty to the connected spanning bipartite tree case while explicitly crediting Kwanashie (2015) (`https://theses.gla.ac.uk/6706/`, `S2 CorpusId:123930371`) `Thms 5.3.1, 5.3.3, 5.3.4`.
- All math and `verify.py` unchanged and verified (`ALL SUITES PASS`).

## 1. Primary-Source Verbatim & `CHARTER.md` L15 Check (`arXiv:1302.3309v2`)

Checked against `tools/.arxiv_cache/eprint/1302.3309.src` (`conclusion.tex`, `prelim.tex`, `nphard.tex`), `tools/.arxiv_cache/abs/1302.3309.html`, and CrossRef:

- **Verbatim match confirmed:** `conclusion.tex` `L2–7` (both tree and one-sided master-list conjectures), `prelim.tex` `L3/L5/L7/L9/L13/L17` (strict lists with unacceptable agents, social blocking pair, `Soc-Stable`), and `nphard.tex` `L68–71, L81` match `TARGET.md` and `PROOF.md` verbatim.
- **CrossRef verified (4/4):**
  - `10.1007/978-3-642-40104-6_8`: *WADS 2013* (*LNCS*), pp. `85–96`, `2013`.
  - `10.1080/00029890.1962.11989827`: *Amer. Math. Monthly* **69**(1):9–15 (`1962-01`).
  - `10.1145/800157.805047`: *STOC '71*:151–158 (`1971`).
  - `10.1007/978-1-4684-2001-2_9`: *Complexity of Computer Computations*:85–103 (`1972`).
- **Scope (`CHARTER.md` L15):** Completely disproves **both** `conclusion.tex` L7 conjectures simultaneously (`NP`-complete even on a connected spanning bipartite diameter-4 mutually-acceptable tree with a strict one-sided master preference list on $W$, both acceptable prefix and unacceptable suffix; complete-list remark properly explained).

## 2. Proof Audit & Clean-Room Verification

Line-by-line audit of `PROOF.md` — **airtight**:
- **Membership in `NP` (`L29–36`):** Involution, IR, and zero social blocking pairs checked in poly time.
- **Reduction (`L38–104`):** $|M|=|W|=N=3n+3m+2$; $A(m)$ agrees with $\succ_{\mathrm{master}}$ on both acceptable prefix and unacceptable suffix; mutual acceptability symmetric; all $A(a)\neq\emptyset$; stripping degree-1 leaves ($W_2, W_1, z'_W$) leaves the star $E_2$ centered at $z_W$, so $G$ is a tree with $|E|=2N-1$ and diameter $\le 4$ ($=4$ for $n,m\ge 1$); all edges mutually acceptable; repeated literals inside a clause handled cleanly (distinct endpoints via $w_{j,t}$).
- **Forward (`L112–130`):** Valid perfect IR matching; $E_4$ matched; $E_3$ blocked by $z'_W \succ_{z_M} w$; $E_2$ blocked by $z'_M \succ_{z_W} m$; $E_1$ blocked by $m_{j,a/b} \succ_{w_{j,t}} m_\ell$ ($t\neq t^*$) or $w_{x_i} \succ_{m_\ell} w_{j,t^*}$ ($t=t^*$).
- **Backward (`L132–151`):** $A(z'_W)=\{z_M\}$ and $A(z'_M)=\{z_W\}$ force connectors; $|W_1|=|M_1|=3n$ with $A(w)\subseteq M_1\cup\{z_M\}$ forces $M_1\leftrightarrow W_1$ and $M_2\leftrightarrow W_2$; variable consistency gives $\mu(m_\ell)=w_\ell^F$ for $\tau(\ell)=0$; $\mu(q_j)=w_{j,t^*}$ forces $\tau(\ell_{j,t^*})=1$ since otherwise $\{m_\ell, w_{j,t^*}\}\in E_1$ is a social blocking pair.

- **Clean-room script (run before reading author `verify.py`):**
  `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_askalidis.py` (pure stdlib, zero floats/div/pow) — exit `0`:
  `CLEAN_CHECK_ASKALIDIS: PASS (8 formulas incl. diameter=4, master list, repeated lit, exhaustive IR)`
- **Author `targets/askalidis-1302.3309-soc-stable-tree-master/verify.py` (582 lines):**
  - External `ast.parse` audit: `IMPORTS: ["collections:['deque']", 'itertools', 'random']`, `AST_BAD: [(559, 'op', 'FloorDiv')]` (exact integer `len(mu) // 2` on even `len(mu)`; zero floats/complex/true div/pow).
  - Run `.venv/bin/python -B -W error -u targets/askalidis-1302.3309-soc-stable-tree-master/verify.py` → exit `0`:
    - `Suite 1 PASS`: 10 formulas (incl. `var2_unsat_4` `5184` IR perf, `var2_sat_3` `864` IR perf, `partial_exhaustive_1_0` `228` total IR matchings).
    - `Suite 2 PASS`: `25` structured + `30` exhaustive `(2,2)` (`4320` IR perf matchings, block separation confirmed).
    - `Suite 3 PASS`: `20` complete-list Gale–Shapley instances (`min(|M|,|W|)`, 0 blocking pairs).
    - `ALL SUITES PASS`. Zero cheating/tautologies.
