# Blind Adversarial Audit — `farzad-cjtcs2008.001-timestamp-no-pne` (Pass 1 — Final)

- **Auditor:** `audit-2` (strictly independent blind Pro auditor; `notes/` unread; OpenAlex not called)
- **Target:** `targets/farzad-cjtcs2008.001-timestamp-no-pne/` (authored by `audit-3`)
- **Files audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py` (none edited by auditor)
- **Verdict:** **`PASS`**

---

## Executive Summary

The disproof of the multicommodity timestamp-game pure Nash equilibrium (PNE) existence conjecture of Farzad, Olver, and Vetta (*CJTCS* 2008, Article 1, Section 2.4, p. 10) is **completely sound, self-contained, and verified against the compiled Version of Record PDF and an independent zero-shared-code pure-integer simulator**. All primary-source metadata and verbatim quotes, every mathematical claim and table entry in `COUNTEREXAMPLE.md`, `verify.py` (including its hardened AST self-audit), and all packaging/hygiene requirements pass on Pass 1 with zero blocking issues.

---

## 1. Primary-Source Verification

Verified directly against the DOI redirect, Crossref metadata, the *CJTCS* VoR HTML contents page, and the compiled 29-page VoR PDF (`https://cjtcs.cs.uchicago.edu/articles/2008/1/cj08-01.pdf`, inspected via text extraction on pp. 1–11 and high-resolution page images on pp. 5–6 and 9–10):

- **DOI & VoR resolution:** `https://doi.org/10.4086/cjtcs.2008.001` → `302` → `http://cjtcs.cs.uchicago.edu/articles/2008/1/contents.html` → `301` → `https://cjtcs.cs.uchicago.edu/articles/2008/1/contents.html` (`200 OK`); PDF `cj08-01.pdf` (`200 OK`, 29 pages).
- **Bibliographic metadata & license:**
  - Title: *A Priority-Based Model of Routing* — **exact match**.
  - Authors: PDF p. 1 and Crossref list *Babak Farzad, Neil Olver, and Adrian Vetta* (McGill University); the *CJTCS* HTML contents page prints *"Barak Farzad"*. `TARGET.md` notes this accurately.
  - Dates: HTML contents page records *(Submitted January 16, 2007)* and *5 February, 2008*; PDF p. 1 is dated *February 5, 2008* — **exact match**.
  - Venue & pagination: *Chicago Journal of Theoretical Computer Science* (*CJTCS*) 2008, Article 1, pp. 1–29 — **exact match**.
  - License: HTML contents page states *"Published by Dept. CS U. Chicago. Copyright 2007 CJTCS and the authors."* (pure diamond OA) — **exact match**.
- **Verbatim definitions and conjecture (checked against high-res page images of pp. 5, 6, 10):**
  - Section 2.1 (pp. 4–5): atomic unsplittable model, priority relation $\succ_{\mathcal{P}, e}$, prior flow $x_e^{(j)}(\mathcal{P})$, Eq. (2) player cost $C_j(\mathcal{P})$, Eq. (3) Nash equilibrium condition, and delay interpretation $C_j(\mathcal{P})/w_j$ plus p. 5 remark on alternative delay $f_e(x_e^{(r)})$ — **verbatim match**.
  - Section 2.2 (p. 6): timestamp game simulation, arrival-time priority determination, and ties remark — **verbatim match**.
  - Section 2.4 (p. 10): *"In the single-commodity case, the timestamp game and the fixed priority game are equivalent—the players can be ordered by their starting time. Our conjecture is that existence is guaranteed even in the multicommodity case for the timestamp game."* — **word-for-word verbatim match**. (Note: the authors' own p. 10 slip writing "fixed priority" for "global priority" does not affect the conjecture or our disproof.)

---

## 2. Line-by-Line Mathematical Audit

- **Instance validity (Section 2, `COUNTEREXAMPLE.md`):**
  - Directed graph $G = (V, E)$ with $|V| = 12$ and $|E| = 16$; $n = 2$ unweighted players ($w_1 = w_2 = 1$), starting times $\tau_1 = \tau_2 = 0$; homogeneous strictly increasing continuous linear latency functions $f_e(x) = a_e x$ with $a_e \in \{2, 6\}$ (all nonnegative and increasing, satisfying Section 2.1).
  - Under Eq. (2) with $w_j = 1$, $\int_x^{x+1} a_e z\,dz = \frac{a_e}{2}(2x + 1)$ yields exact integer delays $1, 3$ (for $a_e = 2$, $x \in \{0, 1\}$) and $3, 9$ (for $a_e = 6$, $x \in \{0, 1\}$), equal to edge traversal times since $C_{j,e}/w_j = C_{j,e}$.
  - Order-4 rotational automorphism $\rho$ ($u_i \mapsto u_{i+1}, v_i \mapsto v_{i+1} \pmod 4$, $s_1 \leftrightarrow s_2$, $t_1 \leftrightarrow t_2$) preserves all directed edges, slopes, and starting times while swapping Player 1 and Player 2.
- **Simple-path enumeration (Lemma 1):** Because $s_1, s_2$ have in-degree $0$ and out-degree $2$, $t_1, t_2$ have out-degree $0$, each $u_i$ has out-degree $1$ (to $v_i$), and each $v_i$ has out-degree $2$ (along the directed 8-cycle or exiting to a sink), each player has **exactly $4$ simple $s_j - t_j$ paths** (two 5-edge short paths, two 9-edge long paths), yielding $16$ simple-path profiles. Airtight.
- **Short-path best-response 4-cycle (Lemma 2):** Verified $(S_1^0, S_2^1)$ step-by-step directly by hand and via clean-room simulation: unique shared edge $e_1 = (u_1, v_1)$ with strict arrival times $(t_1, t_2) = (5, 1)$ (gap $4$, $2 \succ_{e_1} 1$) and costs $(9, 7)$. Successive application of $\rho$ produces the strict best-response 4-cycle $(S_1^0, S_2^1) \xrightarrow{P1} (S_1^2, S_2^1) \xrightarrow{P2} (S_1^2, S_2^3) \xrightarrow{P1} (S_1^0, S_2^3) \xrightarrow{P2} (S_1^0, S_2^1)$ with costs $(9,7) \to (7,9) \to (9,7) \to (7,9)$. Note that simultaneous arrivals at *distinct* edges (at $t = 0, 1, 2, 5$) cannot affect any load or timestamp since all edge delays are $\ge 1 > 0$. Airtight.
- **Long-path elimination & full 16-profile table (Lemma 3 & Section 4.3):** Every long 9-edge path has unloaded cost $1 + 4(1) + 3(3) + 1 = 15$ (and actual cost $\ge 17$ across all $16$ profiles), while against any $P_2 \in \mathcal{P}_2$, Player 1's short path starting opposite $P_2$'s entry strictly precedes $P_2$ on every shared edge (arrival times $1 < 5$, $2 < 6$, $5 < 9$) and achieves cost $7 < 15$; symmetrically for Player 2. Every single cost pair, shared edge set, arrival-time pair $(t_1, t_2)$, and minimum gap ($4$) in the Section 4.3 table is exact. Airtight.
- **Robustness variants (Proposition 2):**
  1. **Distinct starting times $\tau = (0, 1)$:** Shifting $t_2$ by $+1$ preserves every shared-edge arrival inequality (since $|t_1 - t_2| \ge 4$), leaving minimum shared-edge gap $3 > 0$, identical $4 \times 4$ payoff matrix, and zero PNEs. Airtight.
  2. **Arbitrary non-simple $s_j - t_j$ walks:** Since $s_j$ has in-degree $0$, $t_j$ has out-degree $0$, and the interior is a single directed 8-cycle of unloaded delay $16$, every non-simple walk completes at least one full cycle plus a short path (length $\ge 13$, unloaded cost $\ge 23$). Against *any* finite $s_2 - t_2$ walk $W_2$, Player 1 on $S_1^0$ traverses $e_0$ at $t = 1 < 5$ and $c_0$ at $t = 2 < 6$ unloaded, and reaches $e_1$ at $t = 5$ before any second traversal of $e_1$ by $W_2$ (which takes $\ge 1 + 16 = 17 > 5$), so prior load on $e_1$ is $\le 1$ and $C_1(S_1^0, W_2) \le 9 < 23$; symmetrically $C_2(W_1, S_2^1) \le 9 < 23$. Airtight.
  3. **Alternative p. 5 edge-delay conventions:** Both post-load $f_e(x + 1)$ on $f_e(x) = a_e x$ and pre-load $f_e(x)$ on strictly positive affine $f_e(x) = a_e(x + 1)$ produce identical delays $a_e(x + 1)$, short-path costs $\{(14, 16), (16, 14)\}$, minimum shared-edge arrival gap $8$, minimum long-path cost $32 > 14$, and zero PNEs; the affine latencies $f_e(x) = a_e(x + 1)$ also give zero ties and zero PNEs under integral Eq. (2) (min gap $12$, min long cost $47$) and post-load $f_e(x + 1)$ (min gap $16$, min long cost $62$). Airtight.

---

## 3. Computational & AST Verification

1. **Target script execution:**
   - Command: `.venv/bin/python -B -W error -u targets/farzad-cjtcs2008.001-timestamp-no-pne/verify.py`
   - Result: **exit `0`** (`AST_SELF_AUDIT=PASS`, `SUITE1_OK vertices=12 edges=16 simple_paths=(4,4) rot_automorphism=4`, `SUITE2_OK profiles=16 shared_checks=48 ties=0 min_gap=4 pne_count=0`, `SUITE3_OK distinct_tau=(0,1) ties=0 min_gap=3 pne_count=0`, `SUITE4_OK walks=(8,8) profiles=64 min_nonsimple=23 max_short_vs_walk=(9,9) pne_count=0`, `SUITE5_OK postload_linear:gap=8 preload_affine:gap=8 integral_affine:gap=12 postload_affine:gap=16 all_pne_count=0`, `SUITE6_OK single_commodity_pnes=2 global_priority_pnes=4`, `ALL_CHECKS_PASSED`). Zero `__pycache__`.
   - Inspected `verify.py`: no dead/trivial loops; `ast_self_audit()` enforces explicit import allowlist `{"ast", "pathlib", "sys"}` for both `Import` and `ImportFrom`, bans `float`/`complex` constants, bans `(ast.Div, ast.FloorDiv, ast.Pow)` on both `BinOp` and `AugAssign`, and bans `float, complex, Decimal, Fraction, eval, exec, compile, __import__, pow` on both `Name` and `Attribute`.
2. **External AST audit & independent zero-shared-code pure-integer simulator (`/tmp/audit2_farzad_check.py`, exit `0`):**
   - External AST audit of `verify.py`: `EXT_AST_OK imports=['ast', 'pathlib', 'sys'] violations=0`.
   - Independently constructed the 12-vertex, 16-edge graph, enumerated all simple paths (4, 4), and verified **every single entry** of the 16-profile Section 4.3 table (all 16 cost pairs, all 48 shared-edge arrival-time pairs, both tie-breaking orders, `ties=0`, `min_gap=4`, `pnes=0`).
   - Independently verified `tau=(0, 1)` (`min_gap=3`, `shared_ties=0`, `pnes=0`).
   - Independently enumerated and simulated all bounded non-simple walks up to length $25$ (3 full cycles: 12 walks per player, 144 profiles; `NONSIMPLE_WALKS_OK walks=(12,12) profiles=144 pnes=0`, verifying unloaded non-simple $\ge 23$ and short-path cost $\le 9$ against every walk).
   - Independently verified all 4 alternative delay modes (`post_linear`: gap 8, short `{(14,16),(16,14)}`, min long 32; `pre_affine`: gap 8, short `{(14,16),(16,14)}`, min long 32; `eq2_affine`: gap 12, short `{(21,23),(23,21)}`, min long 47; `post_affine`: gap 16, short `{(28,30),(30,28)}`, min long 62; all zero ties, zero PNEs).

---

## 4. Packaging & Hygiene Audit

- `TARGET.md` YAML frontmatter: bare `status: candidate`, bare `owner: audit-3`, `outcome: disproved`, top-level `source`, `vor_url`, `license`, and `identifiers: ["doi:10.4086/cjtcs.2008.001"]` — **PASS**.
- Links: relative links `[COUNTEREXAMPLE.md](COUNTEREXAMPLE.md)`, `[verify.py](verify.py)`, `[TARGET.md](TARGET.md)` — **PASS**.
- Hygiene: zero `.tex`/`.src`/cache/line-number/macro/internal-agent leaks; zero `CONTESTED.md`; zero `__pycache__`; complete `## Scope and Non-Claims` in both `TARGET.md` and `COUNTEREXAMPLE.md` — **PASS**.

**Final Decision:** **`PASS`** — cleared for independent Gate 3 novelty audit.
