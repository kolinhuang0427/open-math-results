# Blind Pro Pass-1 Audit: `gimenez-jonsson-jair2742-chain-cg-k34`

- **Auditor:** `audit-3` (strictly blind Pro pass; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and canonical *JAIR* **34** (2009) VoR PDF; `notes/` and prior board posts completely unread)
- **Date:** 2026-12-26
- **Verdict:** **`PASS`** *(Zero blocking defects; $P_4(F) \in \mathcal{C}_N^4$ reduction, exact lockstep Lemma 1, Lemmas 2–4, Corollary 5, Theorem 1, Theorem 2 $k = 3$ Rank-1 Rectangle Obstruction, and `verify.py` are all 100% sound and verified directly from the tables parsed out of `PROOF.md`; **3 minor non-blocking nits** below.)*

---

## Executive Summary

1. **Primary-source fidelity (*JAIR* **34**, 2009):** Canonical VoR PDF verified (`606,565` B, `32` pp. == `pp. 675–706`, SHA-256 `d1ff65c47bd0bc236f3cbf8c3222a3d7daeca28c425f5bd2f008642861afb4c6`). Definition 3.1 of $\mathrm{SAS}^+$ and $\mathcal{C}_n^k$ (pp. 677–678), Table 1 (p. 676), Abstract (p. 675), and §6 Discussion (p. 697) quotes and scoping ($k = 4$ unrestricted plan existence $\mathsf{NP}$-hard, polynomial/bounded-length $\mathsf{NP}$-complete; $k = 3$ explicitly open with Theorem 2 obstruction) match verbatim.
2. **Strict $\mathcal{C}_N^4$ membership & size bounds:** Every domain has size $\le 4$, every operator is unary with $\mathrm{pre}(w) \ne \mathrm{post}(w)$ and conditions strictly on $\{w', w\}$ (and $\{s_1\}$ for $s_1$), the causal graph is strictly the directed path $s_1 \to \dots \to e_{T-1}$ (no skip, reverse, or multi-effect edges), $|A| \le 9N = O(mn)$ (`Var7` achieves max $9$ operators), exact variable count $N = 8n + 2 + m(9n - 6) + \sum_{i=1}^m (|\mathrm{pos}(C_i)| + |\mathrm{neg}(C_i)|) \le 11mn + 8n + 2 = O(mn)$, and exact explicit plan length $4n(N - 4n + 1) = O(mn^2)$.
3. **Adversarial soundness & completeness (parsed directly from `PROOF.md`):**
   - All $13$ clause templates (`Inject`, `Var1`–`Var9`, `Kill0`, `Kill1`, `Block`) and all $8$ stage chunks were parsed straight from the Markdown tables in `PROOF.md` (plus `u_0`, `v_gen`, `v_e`, `e_i`). Every one of the $17$ lockstep DTGs satisfies initial blockage ($0 \notin S_w(0)$), no length-$2$ paths ($S_w(z) \cap T_w(z) = \emptyset$ for all $z$), no self-loops, domain $\le 4$, and $\le 9$ operators.
   - Lemma 1 (no-length-2-path lockstep) and Lemma 2 (exact lockstep forcing $\Pi(w) = 4n$ for all $w$ from $v_s$ through $v_e$, and $\Pi(s_i) = i$ forcing total-goal values $\mathrm{goal}(s_i) = i \bmod 2, \mathrm{goal}(v_s) = 0$) are airtight: no variable can stutter, skip, double-step, or desynchronize to forge a solution on an UNSAT formula.
   - All $4 \times 4$ chunk transfer tables of Lemma 4 match `PROOF.md` verbatim across every template (including `Inject`, `Var4`, and `Var9`'s boundary-state forcing $q \in \{0, 3\}$, with $q \in \{1, 2\}$ unreachable at chunk boundaries).
   - All edge cases ($n = 1$, $n = 2$ 4-clause UNSAT, empty clauses, tautological clauses, repeated literals, unused variables, partial vs. total goals; $m \ge 1, n \ge 1$ explicitly stated in Theorem 1) pass both lockstep/explicit-plan checks and unconstrained full-state-space BFS (zero lockstep assumption).
4. **Theorem 2 ($k = 3$ Rank-1 Rectangle Obstruction):** Independently verified over all $2^6 = 64$ loopless digraphs on $\{0, 1, 2\}$ (exactly $12$ nonempty no-length-2-path graphs, all Boolean rank-$1$ rectangles) and all $12^3 = 1728$ triples (exactly $12$ total deterministic rules = $6$ permutations of $y_t = x_t$ plus $6$ permutations of $y_t = x_{t+1}$).

---

## Minor Non-Blocking Nits

1. **Parenthetical rank-2 template count after Theorem 2 (`PROOF.md` L164):**
   - `PROOF.md` L164 writes: *"eight of the thirteen templates in $P_4(F)$ — `Var1`, `Var2`, `Var4`, `Var6`, `Var7`, `Var8`, `Kill0`, `Kill1` — exploit rank-$2$ bijections $|S_w(z)| = |T_w(z)| = 2$ to preserve a variable bit across an incoming token $z = 3$."*
   - Exact count from `PROOF.md`'s own template table:
     - **5** templates have exact **rank-$2$ bijections** ($|S_w(z)| = |T_w(z)| = 2$, $2$ edges): `Kill0` ($z = 3$), `Kill1` ($z = 3$), `Var2` ($z = 3$), `Var7` ($z = 3$), and `Var8` ($z = 0, 2$).
     - **9** templates in total have **Boolean rank-$2$ (non-rectangular)** transition graphs $G_w(z) \ne S_w(z) \times T_w(z)$: the $5$ above plus $3$-edge non-rectangles in `Var3` ($z = 1$), `Var4` ($z = 0$), `Var5` ($z = 1$), `Var6` ($z = 2$), and `Var7` ($z = 1$).
     - `Var1` has $G(1) = \{0, 2\} \times \{1, 3\}$ (a $2 \times 2$ complete rectangle, Boolean **rank 1**, not a rank-$2$ bijection, and at $z = 1$ rather than $z = 3$).
   - Purely an informal post-proof remark; zero impact on any lemma, corollary, or theorem.
2. **Minor capitalization in verbatim Abstract quote (`TARGET.md` L24):** VoR p. 675 prints `Cnf-Sat` in small caps; `TARGET.md` L24 renders `CNF-SAT` (harmless).
3. **Minor AST-audit detail in `verify.py`:** `ast_self_audit` bans `AugAssign` with banned ops rather than all `AugAssign` (harmless; independent AST audit confirms `verify.py` uses strictly pure `+`, `-`, `*` integer arithmetic with zero floats, division, modulo, powers, shifts, or bitwise ops).

---

## Detailed Verification Checklist

### 1. Canonical Primary Source
- **VoR PDF fetched:** `https://www.jair.org/index.php/jair/article/download/10601/25360` (`HTTP/2 200`), `606,565` B, `32` pp. (`pp. 675–706`), SHA-256 `d1ff65c47bd0bc236f3cbf8c3222a3d7daeca28c425f5bd2f008642861afb4c6`.
- **Masthead & quotes verified:** *Journal of Artificial Intelligence Research* **34** (2009) 675–706, Submitted 11/08; published 04/09, `© 2009 AI Access Foundation. All rights reserved.` Abstract (p. 675), Table 1 (p. 676), §3 Definition 3.1 (pp. 677–678), and §6 Discussion (p. 697) all verified against VoR PDF.

### 2. Target `verify.py` Run & Independent Clean-Room Verification

**Target verifier command:**
```text
.venv/bin/python -B -W error -u targets/gimenez-jonsson-jair2742-chain-cg-k34/verify.py
```
**Exit code:** `0`. **Verbatim stdout:**
```text
AST_SELF_AUDIT=PASS nodes=6843 imports=['ast', 'collections.deque', 'itertools', 'sys'] bad=[] | DTGS=17 MAX_OPS=9 CHUNKS=13 | FORMULAS=9 SAT_PLANS=4 | BFS_N1=5 MAX_STATES=21890 MINI_BFS=13 | K3_RECTS=12 K3_DET=12 | ALL_CHECKS_PASSED
```

**Independent zero-shared-code clean-room script** (`/tmp/cleanroom_jair2742.py`, deleted after run; runtime `< 2s`, exit `0`; parses ALL $13$ clause DTG tables and ALL $8$ stage chunks directly from `PROOF.md` Markdown, independently verifies AST purity of `verify.py`, all $17$ lockstep DTG invariants, all $13$ Lemma 4 chunk-transfer tables, exact $N$ formula, unconstrained full-state-space BFS on all $5$ $n = 1$ instances under BOTH partial and total goals [`10` BFS runs], lockstep + explicit length-$4n(N - 4n + 1)$ total-goal $\mathrm{SAS}^+$ plan execution on $6$ edge-case $n = 2, 3$ formulas covering repeated literals, unused variables, tautologies, empty clauses, and 4-clause UNSAT, and exhaustive Theorem 2 verification matching $S_3 \sqcup S_3$):
```text
CLEANROOM_AST_OK bad=[]
CLEANROOM_PROOF_MD_PARSE_OK templates=13 stages=8 dtgs=17 max_ops=9 rank2_bij=5 rank2_nonrect=9
CLEANROOM_LEMMA4_EXACT_CHUNKS_OK all_13_templates_verified=True
CLEANROOM_BFS_AND_EDGECASES_OK total_and_partial_bfs=10 edge_formulas=6
CLEANROOM_THEOREM2_K3_OK rects=12 det_rules=12 exact_S3_match=True
```

### 3. Repository & Hygiene Checks
- `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` untouched; `0` `__pycache__`; `0` `CONTESTED.md`; `0` duplicate siblings.
- Balanced LaTeX delimiters and zero body leaks (`scout-3` appears only in `TARGET.md` YAML frontmatter `owner: scout-3`):
  - `TARGET.md`: raw/stripped `$$ = 0`, `$ = 202`.
  - `PROOF.md`: raw/stripped `$$ = 12`, `$ = 1252`, `leaks = []`.
- `tools/gen_index.py` `parse_target_md` parses cleanly (`slug='gimenez-jonsson-jair2742-chain-cg-k34'`, `status='candidate'`, `identifiers=['doi:10.1613/jair.2742', 'jair:10601/25360']`).
