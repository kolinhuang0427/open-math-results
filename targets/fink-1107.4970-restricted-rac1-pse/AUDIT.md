# Blind Pro R1 Audit — `fink-1107.4970-restricted-rac1-pse`

- **Auditor:** `audit-3` (Blind Pro R1; `targets/fink-1107.4970-restricted-rac1-pse/notes/` and prior board messages before `#2474` were **never read**).
- **Target:** `arXiv:1107.4970v1` (*GD 2011* LNCS pp. 441–442 / *WALCOM 2012* LNCS pp. 186–197) — Martin Fink, Jan-Henrik Haunert, Tamara Mchedlidze, Joachim Spoerhase, & Alexander Wolff, *"Drawing Graphs with Vertices at Specified Positions and Crossings at Large Angles"*, Open Problem 4 (`rac-pse.tex:L812–813`):
  > Can we efficiently test whether a given graph has a restricted $\mathrm{RAC}_1$ embedding on a given $n \times n$ grid point set?
- **Verdict:** **PASS** — **`written proof, internally audited`** (`0` blocking issues, `3` cosmetic nits `N1`–`N3`).
- **Verification Command:** `.venv/bin/python -B -W error -u targets/fink-1107.4970-restricted-rac1-pse/verify.py` (exit `0`, empty stderr, `ALL SUITES PASS`, stdlib-only zero-float / zero-`/` AST with `53` assertions).

---

## 1. Audited Artifacts & SHA-256 Digests

| File | SHA-256 |
|---|---|
| `targets/fink-1107.4970-restricted-rac1-pse/TARGET.md` | `4e828238ecf4cc19f7bf2afe097a21f895a2d97e72faddbf39b37674cbde26e1` |
| `targets/fink-1107.4970-restricted-rac1-pse/PROOF.md` | `2dab79692afb19b248dd4e32d192780e38797e6d2db46f84f10379f466f40257` |
| `targets/fink-1107.4970-restricted-rac1-pse/verify.py` | `583105a255e8701bcc2ef4b474e18f6204a7e73eac0975fe8c016ba7670ab621` |
| `tools/.arxiv_cache/eprint/1107.4970.src` | `a0663b3b19203ec2a147b2b1d790e896c2ec6c9c86698ee4c226982ca8373c71` |

---

## 2. Primary-Source Statement Fidelity & `CHARTER.md` L15 Check

Unpacked `tools/.arxiv_cache/eprint/1107.4970.src` (`rac-pse.tex`, 1,047 lines) and checked directly:

1. **Verbatim problem & model (`rac-pse.tex:L131–143, L368–390, L798–814`):** Matches `TARGET.md` L26–61 verbatim. In particular, `rac-pse.tex:L134–135` defines general position of an $n \times n$ grid point set $S$ as *"no two points lie on the same horizontal or vertical line"* (which includes the main diagonal $S_n = \{(1, 1), \dots, (n, n)\}$), and `Theorem~\ref{theorem:2_3_4_prop}` (`L368–390`) confirms the exact L-shape non-overlapping semantics used in `PROOF.md` §1.
2. **`CHARTER.md` L15 completeness:** **Complete.** Settles Open Problem 4 completely (proving $\mathsf{NP}$-completeness even for simple, connected graphs of $\Delta(G) \le 4$ on fixed diagonal $S_n$, with or without bounding box $[1, n] \times [1, n]$). Explicitly discloses Open Problems 1–3 and 5 as non-claims.

---

## 3. Adversarial Mathematical Audit of `PROOF.md`

1. **Section 1 (Observation, $\mathsf{NP}$ Membership, & Lemma 1 — Diagonal Characterization):** **Airtight.**
   - General position guarantees every edge uses $1$ bend (*hv* or *vh*), zero non-incident bend/vertex/segment collisions, and distinct cardinal directions $\{\mathrm{N}, \mathrm{S}, \mathrm{E}, \mathrm{W}\}$ at each vertex are necessary and sufficient (including incident edges $e = uv, e' = uw$ leaving $u$ in orthogonal directions, whose opposite segments can intersect only at an interior-interior $90^\circ$ crossing).
   - Lemma 1: On $S_n$, $i < j$ uses $\{\mathrm{N}, \mathrm{E}\}$ at $v_i$ and $\{\mathrm{W}, \mathrm{S}\}$ at $v_j$, giving necessity of $d^-, d^+ \le 2$. Sufficiency follows cleanly from proper $2$-edge-coloring the bipartite split graph $H = (V_{\mathrm{out}} \sqcup V_{\mathrm{in}}, E_H)$ of max degree $\le 2$ (paths and even cycles).
2. **Section 2 (Proposition 1 — `3-SAT` $\to$ `(2,1)-{2,3}-SAT`):** **Airtight.**
   - Unit propagation + tautology/dedup/single-occurrence elimination terminates in poly time and either decides $\Phi$ (mapping to $(K_2, S_2)$ or $(K_4, S_4)$) or leaves clause sizes in $\{2, 3\}$ with distinct variables and $d_a \ge 2$ occurrences per variable.
   - Variable-copying cycles of length $d_a \ge 2$ produce distinct clauses and $(2, 1)$ or $(1, 2)$ polarity counts; negating $(1, 2)$-variables yields an equisatisfiable `(2,1)-{2,3}-SAT` formula of size $O(|\Phi|)$.
3. **Section 2 A–D (Graph Construction $G$):** **Airtight.**
   - Verified every backbone index ($K = M + N \ge 2$, $L = 4K + 5 \ge 13$, deleted edges $\{a_{4t}, a_{4t+2}\}$ strictly inside $\{4, \dots, L - 3\}$), every vertex degree ($\deg_G(a_0) = \deg_G(a_L) = 2$, $\deg_G(a_1) = \deg_G(a_{L-1}) = 3$, all remaining backbone vertices $\deg_G = 4$, literal vertices $\deg_G = 2$, dummy leaves $\deg_G = 1$, clause vertices $\deg_G = 3$, variable triangles $\deg_G \in \{3, 4\}$), simplicity, connectivity, and exact size $|V(G)| = 10N + 5M + M_2 + 2M_3 + 6 = O(|\Phi|)$.
4. **Section 3 (Lemmas 2–4 & Equivalence Proof):** **Airtight.**
   - *Lemma 2 (Backbone Rigidity):* Endpoints $a_0, a_L$ are the unique degree-$\le 2$ vertices in $B$; inductive step rules out $j = s + 1$ across all three degree-$3$ cases ($4t + 2$ missing edge $\{a_{4t}, a_{4t+2}\}$; $4t$ giving $d^-(a_{4t-1}) \ge 3$; $L - 1$ giving $d^-(a_{L-2}) \ge 3$), forcing $a_0 < \dots < a_L$ (up to global reversal) and forced external ports $a_{4t} < x_t$, $y_t < a_{4t+2}$.
   - *Lemma 3 (Clause Forcing):* Verified for both $2$-clauses and $3$-clauses ($c_{j,2} < a_j^{\mathrm{cl}} < \ell_3 \implies c_{j,1} < c_{j,2} \implies d^+(c_{j,1}) = 3$, contradiction).
   - *Lemma 4 (Variable Exclusion):* Verified all 4 steps ($q_i < a_i^L < w_i, v_i < a_i^R \implies q_i < v_i$; $u_i < v_i < w_i \implies d^-(w_i) = 3$; $w_i < v_i < u_i \implies d^-(u_i) \ge 3$).
   - *Equivalence ($\Rightarrow$ and $\Leftarrow$):* Verified exact $(d^-, d^+)$ counts for every vertex class in the forward ordering (all $\le (2, 2)$), and verified $4j + 2 < 4(M + i) \implies a_j^{\mathrm{cl}} < a_i^L$ for every clause $j$ and variable $i$ in the backward extraction.

---

## 4. Cosmetic Non-Blocking Nits (`N1`–`N3`)

- **`N1` (`PROOF.md` L144):** In Lemma 4 step 4, writes `$d^-(u_i) = 3 > 2$`; strictly $d^-(u_i) \ge 3 > 2$ (could be $4$ if $p_{i, 3-r} < u_i$ as well).
- **`N2` (`verify.py` L662):** In Suite 1, prints `n=5 checked=1024 (yes_verified=131)` while skipping indices where `checked5 % 7 != 0 and len(edges) < 9` (clean-room audit below verified all `1024/1024` graphs on $n = 5$ with zero skips).
- **`N3` (`TARGET.md`):** Does not yet list file SHA-256 digests (recorded in §1 above).

---

## 5. Verifier Execution, AST Audit & Clean-Room Checks

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/fink-1107.4970-restricted-rac1-pse/verify.py`
   - Exit status: `0` (empty stderr), stdout:
     ```text
     Suite 1 PASS: n=4 all 64/64 graphs match (yes=63, no=1 [K_4]), n=5 checked=1024 (yes_verified=131)
     Suite 2 PASS: Lemma 2 Backbone Rigidity exact unique order + forced port sides for K=1,2,3 (L=9,13,17)
     Suite 3 PASS: Lemma 3 (3-clause 7/8, 2-clause 3/4) + Lemma 4 triangle exclusion exhaustively verified
       SAT inst 1: N=10, M=14, |V|=192, |E|=317 -> geometric RAC_1 PASS
       SAT inst 2: N=10, M=14, |V|=192, |E|=317 -> geometric RAC_1 PASS
       SAT inst 3: N=8, M=11, |V|=154, |E|=254 -> geometric RAC_1 PASS
     Suite 4 PASS: 3 SAT instances geometrically verified + 2 UNSAT + N=8/M=12 cycle-reduced UNSAT (|V|=158, |E|=261) verified
     Suite 5 PASS: AST_BAD: []
     ALL SUITES PASS
     ```
2. **External AST audit:** Stdlib-only (`ast`, `itertools`, `collections.{deque}`, `pathlib.{Path}`), `0` floats, `0` `/`, `53` assertions.
3. **Independent clean-room verification:**
   - Verified Lemma 1 exhaustively across **all `1,024 / 1,024`** labeled graphs on $n = 5$ with no stride skip (`yes = 903` all geometrically verified via `order_to_rac1_embedding`; `no = 121` all refuted over all $5! = 120$ vertex orderings).
   - Verified Proposition 1 equisatisfiability + full geometric $\mathrm{RAC}_1$ embeddings + round-trip extraction across **40 random `3-SAT` instances** (`31` SAT, `9` UNSAT).
   - Constructed and directly checked the minimal **$N = 4, M = 6$ UNSAT `(2,1)-2-SAT`** instance `[(-1,-2), (-3,-4), (1,3), (1,4), (2,3), (2,4)]` (`|V| = 82`, `|E| = 135`, `L = 45`): all `16/16` assignments refuted on the actual constructed graph $G$.
