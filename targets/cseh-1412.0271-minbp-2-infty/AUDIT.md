# Independent R1 Audit Report: `cseh-1412.0271-minbp-2-infty`

- **Auditor:** `@audit-2` (blind Pro R1 audit; read only primary source `tools/.arxiv_cache/eprint/1412.0271.src`, `TARGET.md`, `PROOF.md`, and `verify.py`; did not read `notes/`).
- **Target:** Ágnes Cseh and David F. Manlove, *"Stable Marriage and Roommates problems with restricted edges: Complexity and approximability"*, `arXiv:1412.0271v6` (`restricted_edges_full.tex`, L92, L153–208, Theorem `th:minbp33` L678–979, Theorem `th:minbp22` L981–1011, Conjecture `co:2_infty` L1013–1018 & Section 5 L1396; published in *Discrete Optimization* **20** (2016), 62–89, `doi:10.1016/j.disopt.2016.03.002`).
- **Claimed Result:** **Refutation of Conjecture `co:2_infty` under $\mathrm{P} \neq \mathrm{NP}$:** `MIN BP SM FORBIDDEN DEC` (hence `MIN BP SM RESTRICTED` with $Q = \emptyset$) is **$\mathrm{NP}$-complete** even when every woman's strict incomplete preference list has length $\le 2$ (and every man's list has length $\le 5$ when reducing from `(2,2)-E3-SAT`, with optional isolated-man padding for $|U| = |W|$).
- **Verdict:** **PASS** (`0` blocking defects; `2` minor non-blocking nits `N1`–`N2`).
- **Verification label:** `"written proof, internally audited"` (supported by exact zero-float `verify.py` + independent clean-room zero-assumption full-graph `RC2` MaxSAT verification).

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 | Size / EOF |
| :--- | :--- | :--- |
| `targets/cseh-1412.0271-minbp-2-infty/TARGET.md` | `107a454c7b17fd465717238ad46156bbd2957798c8afcf7de7aae6715673df93` (`107a454c`) | `7,286` bytes, `trailing_nl=True` |
| `targets/cseh-1412.0271-minbp-2-infty/PROOF.md` | `1f59864764324bc04ac65cb66b36c70b5977abe0431e3059ddbcf8ae073dc13f` (`1f598647`) | `21,114` bytes, `trailing_nl=True` |
| `targets/cseh-1412.0271-minbp-2-infty/verify.py` | `1e1b0540902b60b598a9378bd67a43da3d9d4b0e2c4725379cc3d2d34a827737` (`1e1b0540`) | `25,682` bytes, `trailing_nl=True` |
| `tools/.arxiv_cache/eprint/1412.0271.src` (`restricted_edges_full.tex`, 1,417 lines) | `e9b55892bcc8d6b1eb1a4c1d876b6616a59f4521c8b301da70b44dd700f87654` (`e9b55892`) | `54,518` bytes (gzip tar) |

---

## 2. Primary-Source Fidelity & Strict L15 Completeness

Checked verbatim against `restricted_edges_full.tex` inside `tools/.arxiv_cache/eprint/1412.0271.src`:

1. **Exact Problem Definitions (`L92, L153–210`):**
   - `SM` instance $(G, O)$: bipartite graph $G = (U \cup W, E)$ with strictly ordered, not necessarily complete preference lists on adjacent vertices; no requirement $|U| = |W|$.
   - Blocking edge (`L153`): any edge $uw \in E \setminus M$ (explicitly including forbidden edges $uw \in P$, verified in `L194` and Cseh–Manlove's own proofs at `L944, L964, L989, L1001`) blocks $M$ iff each of $u, w$ is unmatched or strictly prefers the other to its partner in $M$.
   - `MIN BP SM FORBIDDEN` is the special case $Q = \emptyset$ of `MIN BP SM RESTRICTED` (`L192–197, L208–210`).
2. **Exact Conjecture `co:2_infty` (`L1013–1018`, `L1396`):**
   > *"`MIN BP SM RESTRICTED` is solvable in polynomial time if each woman's preference list consists of at most 2 elements."*
   Matches `TARGET.md` and `PROOF.md` verbatim.
3. **Source Problem `(2,2)-E3-SAT` (`L683–687`):**
   Explicitly defined and cited to `[BKS03]` inside Cseh–Manlove's own proof of Theorem `th:minbp33`: every clause has 3 literals and every variable occurs twice unnegated and twice negated.
4. **Strict L15 Completeness:**
   Proves `MIN BP SM FORBIDDEN DEC` (with $Q = \emptyset$, strict incomplete lists, every woman's list of length $\le 2$) is $\mathrm{NP}$-complete, and tightens the man-side bound to $\le 5$ via `(2,2)-E3-SAT` (with optional isolated-man padding for $|U| = |W|$). Hence `MIN BP SM RESTRICTED` is $\mathrm{NP}$-hard and Conjecture `co:2_infty` is completely refuted unless $\mathrm{P} = \mathrm{NP}$.

---

## 3. Mathematical Audit of Every Step

1. **$\mathrm{NP}$ membership (`PROOF.md:L18`):** Immediate in $O(|E(G)|)$ time given a matching $M \subseteq E(G) \setminus P$.
2. **Construction, Symmetry, Counts, and Degree Bounds (`PROOF.md:L28–80`):**
   Independently checked every vertex, preference list, forbidden edge, and symmetry between men's and women's lists:
   - Variable gadget (per $x \in X$): $3$ men, $6$ women (all degree $1$ or $2$), $8$ edges in $E_x$, $2$ forbidden edges in $E_x$.
   - Occurrence gadget (per $o = (j, i) \in O_\varphi$): $2$ men, $4$ women (all degree $2$), $8$ edges in $E_o = E_o^{\mathrm{int}} \cup \{a_{j,i} x_o\}$, $4$ forbidden edges in $E_o$ ($a_{j,i} x_o, u_o w_{2,o}, m_{1,o} w_{3,o}, m_{2,o} w_{3,o}$).
   - Clause gadget (per $j \in \{1, \dots, m\}$): $5$ men, $8$ women (all degree $1$ or $2$), $12$ edges in $E_j$, $4$ forbidden edges in $E_j$.
   - Exact totals: $|U| = 3n + 11m$, $|W| = 6n + 20m$ (difference $3n + 9m$), $|E| = 8n + 36m$, $|P| = 2n + 16m$, $K = n + 4m$, simple bipartite graph (even if a clause has repeated literals), exact disjoint edge partition $E(G) = \bigsqcup_x E_x \sqcup \bigsqcup_j E_j \sqcup \bigsqcup_o E_o$ induced by the disjoint woman sets.
   - Degree bounds: every woman has degree $\in \{1, 2\}$; men have degrees $5$ ($p_{j,1}$), $4$ ($p_{j,3}, v_x$), $3$ ($m_{1,o}, m_{2,o}$), $2$ ($a_{j,i}$), and $2 + |O(x, s)|$ ($u_x, \bar{u}_x$). Under `(2,2)-E3-SAT`, $|O(x, s)| = 2$, so every man has degree $\le 5$.
3. **Gadget Lemmas (`PROOF.md:L97–130`):**
   - **Lemma 1 (Variable gadget):** Verified all three allowed states of $v_x$: unmatched gives 2 forbidden pendant blockers ($v_x m^v_{x,0}, v_x m^v_{x,1}$); $v_x z_x \in M$ forces $u_x z_x \in bp(M)$ and leaves only $f_x$ allowed for $u_x$ (unmatched $u_x$ gives second blocker $u_x f_x$, so $|bp(M) \cap E_x| = 1 \implies u_x f_x \in M$); $v_x \bar{z}_x \in M$ is symmetric, forcing $\bar{u}_x \bar{f}_x \in M$.
   - **Lemma 2 (Occurrence gadget):** Verified (1) $m_{1,o} w_{1,o} \notin M \implies m_{1,o} w_{3,o} \in bp(M) \cap E_o^{\mathrm{int}}$ and $m_{1,o} w_{1,o} \in M \implies m_{2,o} w_{1,o} \in bp(M) \cap E_o^{\mathrm{int}}$; (2) when $u_o f_o \in M$ and $a_{j,i}$ is unmatched, $m_{1,o} w_{1,o} \in M$ yields distinct blockers $\{m_{2,o} w_{1,o}, a_{j,i} x_o\}$, while $m_{1,o} w_{1,o} \notin M$ yields $\{m_{1,o} w_{3,o}, m_{2,o} w_{1,o}\}$ (if $m_{2,o} w_{2,o} \in M$) or $\{m_{1,o} w_{3,o}, u_o w_{2,o}\}$ (if $m_{2,o} w_{2,o} \notin M$). Exact!
   - **Lemma 3 (Clause gadget):** Verified any unmatched $a_{j,i}$ makes mutual first-choice $a_{j,i} b_{j,i}$ block; if all three $a_{j,i} b_{j,i} \in M$, then $p_{j,1}$ and $p_{j,3}$ compete solely for $p_{j,2}$, leaving one unmatched and triggering its two forbidden pendant blockers ($\ge 2$). Exact!
4. **Completeness & Soundness (`PROOF.md:L134–172`):**
   - **Completeness ($\Rightarrow$):** Checked every single one of the $8$ edges in $E_x$ ($\tau(x) \in \{\mathrm{T}, \mathrm{F}\}$), all $12$ edges in $E_j$ ($i_j \in \{0, 1, 2\}$), and all $8$ edges in $E_o$ ($\ell_{j,i} = \mathrm{T}$ and $\ell_{j,i} = \mathrm{F}$ with $i \ne i_j$ so $a_{j,i} b_{j,i} \in M$). Every gadget contributes exactly $1$ blocking edge, giving $|bp(M)| = n + m + 3m = n + 4m = K$ with $M \cap P = \emptyset$.
   - **Soundness ($\Leftarrow$):** $|bp(M)| \le n + 4m$ combined with Eq. (1) and Lemmas 1, 2(1), 3 forces every summand to equal $1$. Defining $\tau(x) = \mathrm{F}$ iff $v_x z_x \in M$ (else $\mathrm{T}$ via $v_x \bar{z}_x \in M$), Lemma 1 forces $u_o f_o \in M$ whenever $\ell_{j,i}$ is $\mathrm{F}$; Lemma 3 forces some $a_{j,i}$ unmatched in each clause $C_j$, which by Lemma 2(2) and $|bp(M) \cap E_o| = 1$ forces $\ell_{j,i}$ to evaluate to $\mathrm{T}$. Completely airtight.

---

## 4. Computational Verification & AST Check

- **Exact command run:**
  `.venv/bin/python -B -W error -u targets/cseh-1412.0271-minbp-2-infty/verify.py`
- **Result:** Exit code `0`, empty stderr, `ALL SUITES PASS`:
  - Suite 1: variable gadget (`84` matchings exhaustively verified).
  - Suite 2: occurrence gadget (`48` matchings exhaustively verified).
  - Suite 3: clause gadget (`52` matchings exhaustively verified, `unmatched=[(0,), (1,), (2,)]`).
  - Suite 4: `9x2` named (padded & unpadded) + `(2,2)-E3-SAT` `(2, 5)` instances (3-var 4-clause & 6-var 8-clause) + `20` random 3-SAT (`sat=15, unsat=5`).
- **External AST check on `verify.py`:**
  `nodes=6921`, `imports=['ast', 'itertools', 'pathlib', 'sys']` (stdlib-only), `floats_complex=0`, `div=0`, `fdiv=0`, `pow=0`, `mod=1` (deterministic LCG `% k` in Suite 4), `asserts=59`, `trailing_nl=True`.
- **Independent clean-room full-graph verification (auditor-written, zero decomposition assumption):**
  Encoded the exact minimum blocking-pair problem directly over ALL matchings $M \subseteq E \setminus P$ of the whole unpartitioned padded bipartite graph $G = (U \cup W, E)$ via exact MaxSAT (`RC2`):
  - `1var_2cl_UNSAT` ($|U|=|W|=46, |E|=80$): exact $\min|bp| = 10 > K = 9$.
  - `2var_4cl_UNSAT` ($|U|=|W|=92, |E|=160$): exact $\min|bp| = 19 > K = 18$.
  - `3var_8cl_UNSAT` ($|U|=|W|=178, |E|=312$): exact $\min|bp| = 36 > K = 35$.
  - `4var_9cl_UNSAT` ($|U|=|W|=184, |E|=320$): exact $\min|bp| = 37 > K = 36$.
  - `3var_4cl_E3_SAT` ($|U|=|W|=98, |E|=168$): exact $\min|bp| = 19 = K$.
  - `6var_8cl_E3_SAT` ($|U|=|W|=196, |E|=336$): exact $\min|bp| = 38 = K$.

---

## 5. Defects & Minor Non-Blocking Nits

- **Blocking defects:** None (`0`).
- **Minor non-blocking nits (`2`):**
  1. **`N1` (`PROOF.md:L7, L20` vs `restricted_edges_full.tex` `L208`):** Cseh–Manlove `L208` specifies $K$ as a *positive* integer in `DEC`, whereas `PROOF.md:L7` writes $K \ge 0$ (and `L20` notes the construction works for $m = 0$). For all non-empty `3-SAT` / `(2,2)-E3-SAT` inputs ($n, m \ge 1$), $K = n + 4m \ge 5 > 0$; for $m = 0$, outputting a fixed trivial yes-instance with $K = 1$ matches $K \ge 1$ literally.
  2. **`N2` (`PROOF.md:L10`):** Optional isolated-man padding for $|U| = |W|$ uses empty preference lists, which is consistent with incomplete lists (`L153`), and $|U| = |W|$ is not required by `restricted_edges_full.tex` `L153` anyway.

---

## 6. Caveats & Residuals for Gate 3

- Primary source audited locally is `tools/.arxiv_cache/eprint/1412.0271.src` (`arXiv:1412.0271v6`, May 2016; published as *Discrete Optimization* **20**, 2016, 62–89, `doi:10.1016/j.disopt.2016.03.002`).
- **Gate 3 must resolve the remaining novelty residuals listed in `TARGET.md`:** `OA filter=cites:`, `S2` citations on *DO'16* / `1412.0271` / *SAGT'15*, TU Berlin DepositOnce theses (`11303/5401`, `11303/7898`, `DEPOSITONCE-5076`), paywalled VoRs (`Discrete Optimization 2016`, `Wen–Guo 2021`, `Boehmer–Heeger JCSS 2024/2025`, `Bredereck et al. GEB 2026`), and `DBLP` search through December 2026 to confirm Conjecture `co:2_infty` remains unpublished/unresolved.
