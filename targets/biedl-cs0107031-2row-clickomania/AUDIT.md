# Independent Blind Audit — `biedl-cs0107031-2row-clickomania`

- **Pass-1 Verdict:** **`FAIL`** *(written proof in [draft-proof.md](notes/draft-proof.md) had two blocking proof-text gaps at `L149`, `L151`, and `L158–159`).*
- **Pass-2 Verdict (2026-12-31 UTC):** **`FAIL`** *(all Pass-1 defects resolved; single 1-line regression at `L158`).*
- **Pass-3 Final Verdict (2026-12-31 UTC):** **`PASS`** *(the `L158` regression is cleanly fixed; the full proof in [draft-proof.md](notes/draft-proof.md) and exact verifier [verify.py](../../scratch/probe_biedl_2row/verify.py) are mathematically sound, complete, and ready for staging/promotion).*
- **Target:** [TARGET.md](TARGET.md) — T. C. Biedl, E. D. Demaine, M. L. Demaine, R. Fleischer, L. Jacobsen, and J. I. Munro, *"The Complexity of Clickomania,"* `arXiv:cs/0107031` (*More Games of No Chance*, 2002), Section *Conclusion* (`paper.tex:L960`), Problem 2 (first part): *"What is the complexity of Clickomania with two rows? $O(1)$ rows?"*
- **Audited artifacts:** [draft-proof.md](notes/draft-proof.md) (`193` lines) and [verify.py](../../scratch/probe_biedl_2row/verify.py) (`836` lines), checked against the primary source `tools/.arxiv_cache/eprint/cs_0107031.src` (`paper.tex:L105–140, L955–968`) and [CHARTER.md](../../CHARTER.md).

---

## 1. Executive Summary

1. **Scope & Primary-Source Match (`PASS`):**
   - `paper.tex:L118–137` defines Clickomania's rules verbatim: maximal orthogonally connected monochromatic groups of size $\ge 2$, downward settling within columns, deletion of empty columns (column shifting), and the *"basic decision question"* of whether all blocks can be removed (distinguished from the optimization version).
   - `paper.tex:L960` explicitly poses Problem 2 as two questions: *"What is the complexity of Clickomania with two rows? $O(1)$ rows?"*
   - [draft-proof.md](notes/draft-proof.md) accurately formalizes the exact two-row Clickomania rules (including height-$1$ columns) and transparently scopes Theorem 1 to the two-row **decision** version for arbitrary $k$ (noting optimization and $r \ge 3$ rows remain open). This settles the first standalone complexity question of Problem 2 (matching the decision-version focus of Biedl et al.'s main hardness theorems at `paper.tex:L110–112`) and satisfies [CHARTER.md](../../CHARTER.md).

2. **Algorithm & Mechanical Verification (`PASS`):**
   - The $O(n^3 \min(k, n))$-time, $O(n^2 \min(k, n))$-space dynamic program (`Can` / `Chain`) is **mathematically sound and complete** on all tested instances and under full case-by-case structural analysis.
   - Re-running [verify.py](../../scratch/probe_biedl_2row/verify.py) under `-B -W error -u` with `PYTHONHASHSEED=1, 2, 3` exits `0` every time (`AST_SELF_AUDIT=PASS`, `14/14` handcrafted, `1024/1024` exhaustive $2 \times 5$ 2-color, `1094/1094` exhaustive canonical $2 \times 4$ 3-color, `187/187` exhaustive canonical $2 \times 3$ 4-color, `2000/2000` random BFS, `1288/1288` strict exact-component simulation, `2000/2000` reverse-generated solvable boards).
   - Independent adversarial stress testing (written from scratch against the primary-source Clickomania rules, covering all $6^4 = 1{,}296$ height-$\le 2$ $2 \times 4$ 2-color boards, all $12^3 = 1{,}728$ height-$\le 2$ $2 \times 3$ 3-color boards, $3{,}000$ targeted random BFS boards, $2{,}000$ deeply nested top-over-bottom solvable boards, and multi-wall `INT`-nested boards up to $n = 9$) yielded **zero** discrepancies (`0` false positives, `0` false negatives, `0` simulation failures).

3. **Written Proof Audit (`FAIL` — 2 Blocking Proof-Text Gaps + Minor Nits):**
   - Despite the algorithm being correct, **Theorem 1's written proof in [draft-proof.md](notes/draft-proof.md) contains a literally false mathematical assertion in the Completeness proof (`L149`)** — refuted by a $5$-column counterexample — and **both an inaccurate induction measure (`L151`) and an incomplete acyclicity/splicing argument (`L158–159`) in the Soundness proof**. Both gaps have clean, self-contained mathematical fixes (detailed below), requiring no change to the DP algorithm itself.

---

## 2. Blocking Defects (Must Fix Before Promotion)

### Blocking Defect 1 — False Claim in Completeness Proof (`draft-proof.md:L149`)

- **Location:** [draft-proof.md](notes/draft-proof.md) line `149`.
- **Quoted text:**
  > *"Define $\nu_{a, L} \in \{0, 1\}$ to be $1$ iff $M_a$ takes at least one block strictly inside $(q_{a-1}, q_a)$ (and does not also contain $o_{q_{a-1}}$), and $\nu'_{a} = 1 - \nu_{a, L}$ (unless $M_a$ also contains $o_{q_{a-1}}$, in which case branch `QC` sets $\mathrm{rel} = \mathrm{SAME}$ and $\nu = 0$ on both sides). Check the total size of $M_a$: if $M_a$ contains two consecutive leftovers $o_{q_a}, o_{q_b}$, it already has size $\ge 2$ (`QC` applies at every internal gap of $M_a$'s contiguous wall range, and `QA` or `QB` applies at its endpoints)..."*
- **Why this is false:**
  Branch `QC` calls $\mathrm{Can}(q_{a-1}, q_a, (c_p, r_p, 0), (q_c, q_r, 0), b_{q_{a-1}}, q_b, \mathrm{SAME})$, which forces $M_a$ to be the **last** move of the gap $(q_{a-1}, q_a)$. However, a move $M_a$ containing two consecutive wall leftovers $o_{q_{a-1}}$ and $o_{q_a}$ need **not** be the last move of $(q_{a-1}, q_a)$!
- **Explicit $5$-column counterexample:**
  $$\text{cols} = ((2, 1),\; (2, 3),\; (2, 2),\; (2, 3),\; (2, 1)).$$
  - This board is solvable by a unique $3$-move sequence:
    1. $M_1$ (color $2$) removes $\{(0,0),(1,0),(2,0),(2,1),(3,0),(4,0)\}$;
    2. $M_2$ (color $3$) removes $\{(1,1),(3,1)\}$ (which settle to row $0$ and become adjacent after column $2$ is deleted);
    3. $M$ (color $1$, last move) removes $\{(0,1),(4,1)\}$.
  - Here $M$ has consecutive walls $q_1 = 0$ and $q_2 = 4$, both with leftover color $2$ on row $0$, and $M_1$ contains both $o_{q_1} = (0, 0)$ and $o_{q_2} = (4, 0)$.
  - Direct evaluation of the DP on internal gap $(0, 4)$ confirms:
    - **`QC` fails:** $\mathrm{Can}(0, 4, (2, 0, 0), (2, 0, 0), (2, 1), (2, 1), \mathrm{SAME}) = \mathrm{false}$, because $M_2$ (color $3$) must fire strictly **after** $M_1$ inside $(0, 4)$.
    - **`QA` succeeds:** $\mathrm{Can}(0, 4, (2, 0, 1), (2, 0, 1), (2, 1), (2, 1), \mathrm{ANY}) = \mathrm{true}$ (with root branch `INT` on color $3$).
- **Exact mathematical fix required in `L149`:**
  When $M_a$ contains both $p_L$ (whether $p_L = o_{q_{a-1}}$ for $a \ge 2$ or $p_L = L$ for $a = 1$) and $o_{q_a}$, let $\sigma_a$ be the restriction of $\sigma$ to $(q_{a-1}, q_a) \cup \{p_L, o_{q_a}\}$ and split into two cases:
  1. **$M_a$ is the last move of $\sigma_a$** (which always covers the case where $M_a$ takes $0$ blocks strictly inside $(q_{a-1}, q_a)$): then `QC` ($\mathrm{rel} = \mathrm{SAME}$, $\nu = 0$ on both sides, clearing any $\mathrm{prev\_need} = 1$ on $p_L$) applies and sets $\nu'_a = 0$.
  2. **$M_a$ is not the last move of $\sigma_a$:** let $M^*$ be the last move of $\sigma_a$. Since $M_a$ already removed both $p_L$ and $o_{q_a}$ strictly before $M^*$, $M^*$ is purely internal (`INT`) to $(q_{a-1}, q_a)$. Because every wall $u \in (q_{a-1}, q_a)$ of $M^*$ survives when $M_a$ fires and separates $p_L$ from $o_{q_a}$, Lemma 2(2) forces $M_a$ to contain a leftover block $o_u$ of **every** wall $u$ of $M^*$. Hence $M^*$ has no mode-`BT` wall; since $|M^*| \ge 2$, $M^*$ has at least $2$ walls $u_1 < u_2$ in $(q_{a-1}, q_a)$, so $M_a$ contains at least $2$ blocks ($o_{u_1}, o_{u_2}$) strictly inside $(q_{a-1}, q_a)$. Therefore $\sigma_a$ satisfies **both** $\nu_L = \mathrm{prev\_need}$ (even if $\mathrm{prev\_need} = 1$) and $\nu_R = 1$, so branch **`QA`** ($\mathrm{rel} = \mathrm{ANY}$, $\nu_R = 1$, $\nu'_a = 0$) applies!
  - Also state the symmetric closing check at the final gap $(q_t, j)$ when $M_t = M_R$ (and $\nu'_t = 1$): either $M_t$ is the last move of $(q_t, j)$ (so `SAME` or base case `J` applies, ignoring $\nu_L = 1$), or the last move of $(q_t, j)$ is `INT` with $\ge 2$ walls whose leftovers all lie in $M_t$, automatically satisfying $\nu_L = 1$ (and $\nu_R$).
  - Finally, correct the index typo *"two consecutive leftovers $o_{q_a}, o_{q_b}$"* (to consecutive boundary leftovers $p_L$ and $o_{q_a}$).

### Blocking Defect 2 — Incorrect Induction Measure and Incomplete Multi-Wall Acyclicity Proof in Soundness (`draft-proof.md:L151, L158–159`)

- **Location:** [draft-proof.md](notes/draft-proof.md) lines `151`, `158`, `159`.
- **Sub-defect 2a — False induction measure (`L151`):**
  Line `151` writes *"By strong induction on the recursion tree (equivalently on $(j - i, \text{chain length})$)"*. This is inaccurate: when `TL`, `TR`, or `SAME` closes immediately with $t = 0$ walls (e.g., $\mathrm{Can}(i, j, L, R) \to \mathrm{TL} \to \mathrm{Chain}(t=0) \to \mathrm{Can}(i, j, \bot, R)$), $j - i$ does not decrease while the child $\mathrm{Can}$ call's chain length can increase from $0$ to $\Theta(n)$.
  - **Fix:** Replace $(j - i, \text{chain length})$ with the genuinely strictly decreasing lexicographic measure $(j - i,\; \mathbf{1}[L \neq \bot] + \mathbf{1}[R \neq \bot])$ across $\mathrm{Can}$ calls (and $j - \mathrm{pos}$ along $\mathrm{Chain}$ calls), proving the recursion DAG is finite and acyclic.
- **Sub-defect 2b — False restriction and missing acyclicity proof for multi-wall merges (`L159`):**
  Line `159` claims: *"when a single merged move $M'$ spans $\ge 3$ consecutive walls (via `QB` followed by one or more `QC` links ending at `QA` or `QC`), scheduling all pre-$M'$ subsequences $\alpha_a$ across every gap touching $M'$ strictly before the single firing of $M'$ and all post-$M'$ subsequences $\beta_a$ strictly after it remains acyclic..."*
  - First, a merged move $M'$ spanning $\ge 3$ walls does **not** have to use `QC` links: on the $9$-column solvable board `((2,1),(2,3),(2,2),(2,3),(2,1),(2,4),(2,2),(2,4),(2,1))`, $M_1$ (color $2$) spans walls $0, 4, 8$ of $M$ (color $1$) via `QB -> QA -> QA`, where both internal gaps merge $L$ and $R$ via nested `INT` moves (colors $3$ and $4$).
  - Second, asserting *"remains acyclic"* without proving it omits the core structural reason why arbitrary combinations of `QA`/`QB`/`QC`/`Q0` and nested `INT` merges never form a cycle.
  - **Fix (clean $4$-line general proof):** Inductively, each gap $(q_{a-1}, q_a)$ ($a = 1, \dots, t + 1$, with $q_0 = i, q_{t+1} = j$) admits a valid total order $\sigma_a$ (a DAG) on pairwise-disjoint move sets $V_a$. Splicing across walls $q_1, \dots, q_t$ glues, for each $a \in \{1, \dots, t\}$ with $o_{q_a} \neq \bot$, the **single** vertex $M_{a, R} \in V_a$ (the move removing $o_{q_a}$ in $\sigma_a$) to the **single** vertex $M_{a+1, L} \in V_{a+1}$ (the move removing $o_{q_a}$ in $\sigma_{a+1}$). Gluing two vertex-disjoint DAGs along a single cut-vertex can never create a directed cycle (any cycle visiting both sides would have to enter and exit the new DAG through the single cut-vertex, already forming a cycle inside it). By induction on $a = 1, \dots, t$, the combined precedence graph over all gaps is a DAG — even when $M_{a, L} = M_{a, R}$ inside arbitrary gaps via `QC` or nested `QA`/`INT` — so any topological order schedules all pre-$M'$ moves before every merged move $M'$ and all post-$M'$ moves after it, preserving all wall displays; appending $M$ as a common sink yields a valid sequence for $(i, j)$.
- **Sub-defect 2c — Undefined and mismatched internal tag names (`L158`):**
  Line `158` cites *"the `L0`/`CNJ`/`CJ` check"*. None of these tag abbreviations are defined in Section 3 (they are internal strings in `verify.py`). Moreover, for $M'_L$ removing only $\{o_{q_a}\}$ (which is the **right** boundary $R$ of gap $(q_{a-1}, q_a)$), the base-case check in `verify.py` is `R0`/`B_LR`/`B_RL` (not `L0`, which applies to the left boundary of $(q_a, q_{a+1})$!), and if $M'_L$ is not the last move of $(q_{a-1}, q_a)$, maximality follows directly from the inductive hypothesis on $\sigma_L$ rather than from a closing check.
  - **Fix:** Refer directly to the inductive hypothesis on $\sigma_L$ and $\sigma_R$ (which already guarantees maximality of $M'_L$ against $i$ and all earlier/later blocks in $(q_{a-1}, q_a)$, and of $M'_R$ against $j$ and $(q_a, q_{a+1})$) instead of citing undefined internal code tags.

---

## 3. Minor Editorial & Verification Nits

1. **Row-index typo in Complexity (`draft-proof.md:L167`):** Writes `$L \in \{(b_p, 0, \nu), (t_p, 0, \nu)\}$`; when $t_p$ is the leftover (Mode `B`), it sits on row `1`, so the second tuple should be **`(t_p, 1, \nu)`**. (The state bound $\le 4$ with $L \neq \bot$, total $\le 7$, is unaffected.)
2. **Primary-source line citation (`draft-proof.md:L3`):** Cites `paper.tex:L959-960`; Problem 2 is specifically `paper.tex:L960` (`L959` is Problem 1 on two colors).
3. **Color-enumeration detail in Complexity (`draft-proof.md:L170`):** Claims *"Each state tests at most $\min(k, 2n)$ colors $c$ appearing in $(i, j)$ in $O(1)$ time per color"*. Either note that iterating over the global precomputed set of $\le \min(k, 2n)$ distinct board colors takes $O(\min(k, n))$ per `Can` state, or note that scanning $(i, j)$ (as in `verify.py:L231–237`) adds $O(n)$ per `Can` state = $O(n^3)$ total, still dominated by $O(n^3 \min(k, n))$.
4. **Verifier path on promotion (`draft-proof.md:L180`):** References `scratch/probe_biedl_2row/verify.py`; when promoted to `PROOF.md`, copy the verifier to `targets/biedl-cs0107031-2row-clickomania/verify.py` and link to `verify.py`.
5. **Verifier docstring & dead-branch nits (`verify.py`):**
   - `verify.py:L17` docstring states `n in 3..7`, while `verify.py:L778` runs `n = rng.randint(3, 6)` (matching `draft-proof.md:L187`).
   - `verify.py:L157–230` checks `rel in (0, 1)` and `rel in (0, 2)`, which are unreachable dead branches (`can` is only ever invoked with `rel=0` or `rel=3`).
   - `verify.py:L25` docstring says *"or shifts"*, whereas `ast_self_audit` (`L47–51`) only bans `Div`, `FloorDiv`, `Mod`, `Pow` (no shift operators appear in the script).

---

## 4. Independent Verification Log

### 4.1. Multi-Seed Replay of `scratch/probe_biedl_2row/verify.py`

Command:
```sh
PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_biedl_2row/verify.py
for s in 2 3; do PYTHONHASHSEED=$s .venv/bin/python -B -W error -u scratch/probe_biedl_2row/verify.py >/dev/null || exit 1; done && echo MULTI_SEED_PASS
```
Raw output (exit `0` on all three seeds):
```text
AST_SELF_AUDIT=PASS
HANDCRAFTED_CASES_PASS=14/14
EXHAUSTIVE_2x5_2COL_PASS=1024/1024
EXHAUSTIVE_2x4_3COL_PASS=1094/1094
EXHAUSTIVE_2x3_4COL_PASS=187/187
RANDOM_BFS_EQUIV_PASS=2000/2000
STRICT_EXACT_SIMULATION_PASS=1288/1288 (out of 4000 boards)
REVERSE_GEN_COMPLETENESS_PASS=2000/2000 (max_n=14)
STATE_COUNT n=10 k=2: can=171, chain=437
STATE_COUNT n=14 k=4: can=828, chain=4128
STATE_COUNT n=18 k=4: can=1174, chain=4830
ALL_BIEDL_2ROW_CLICKOMANIA_EXACT_CHECKS_PASS!!
MULTI_SEED_PASS
```

### 4.2. Independent Adversarial Stress Tests & Counterexample to `L149`

1. Independent height-$\le 2$ exhaustive + targeted adversarial BFS & nested-move stress suite (`scratch/audit_biedl_2row/adversarial_test.py`, exit `0`):
```text
ADV_HANDCRAFTED_PASS=14/14
EXHAUSTIVE_2x4_H1_2COL_PASS=1296/1296
EXHAUSTIVE_2x3_H1_3COL_PASS=1728/1728
TARGETED_RANDOM_BFS_PASS=3000/3000
NESTED_TOP_OVER_BOTTOM_PASS=2000/2000
ALL_ADVERSARIAL_AUDIT_CHECKS_PASS!!
```
2. Targeted `QC`-vs-`QA` counterexample and multi-wall `INT`-nested stress test (`scratch/audit_biedl_2row/check_gaps.py`, exit `0`):
```text
COUNTEREXAMPLE_TO_L146_148: cols=((2, 1), (2, 3), (2, 2), (2, 3), (2, 1))
  QC (rel=SAME) on gap (0, 4) -> False
  QA (rel=ANY, nu_L=1, nu_R=1) on gap (0, 4) -> True (root tag=INT)
MULTI_WALL_OK n=9 dp=True cols=((2, 1), (2, 3), (2, 2), (2, 3), (2, 1), (2, 4), (2, 2), (2, 4), (2, 1))
MULTI_WALL_OK n=7 dp=True cols=((2, 1), (2, 3), (2, 2), (2, 3), (2, 1), (5, 5), (2, 1))
MULTI_WALL_OK n=7 dp=True cols=((2, 1), (5, 5), (2, 1), (2, 3), (2, 2), (2, 3), (2, 1))
MULTI_WALL_OK n=7 dp=True cols=((2, 1), (2, 3), (2, 4), (2, 2), (2, 4), (2, 3), (2, 1))
MULTI_WALL_OK n=9 dp=True cols=((2, 0), (2, 1), (2, 3), (2, 2), (2, 3), (2, 1), (5, 5), (2, 1), (2, 0))
MULTI_WALL_OK n=4 dp=True cols=((2, 1), (3, 1), (3, 1), (2, 1))
MULTI_WALL_OK n=4 dp=True cols=((2, 1), (1, 0), (1, 0), (2, 1))
MULTI_WALL_OK n=3 dp=True cols=((2, 1), (1, 1), (2, 1))
MULTI_WALL_OK n=3 dp=True cols=((1, 2), (3, 3), (1, 2))
```

---

## 5. Pass-1 Summary Verdict

- **Pass-1 Verdict:** **`FAIL`**
- **Action needed to clear Pass-1:** Patch the two blocking proof-text gaps in [draft-proof.md](notes/draft-proof.md) (Completeness Subcase `QA` via $M^*$ having $\ge 2$ non-`BT` walls at `L149`, and Soundness induction measure + single-vertex DAG gluing + removing undefined code tags at `L151, L158–159`) along with the minor nits in Section 3 (especially the `(t_p, 1, \nu)` typo at `L167` and `paper.tex:L960` at `L3`). No change to the core DP recurrence or algorithm is needed.

---

## 6. Pass-2 Surgical Re-Audit (2026-12-31 UTC)

### 6.1. Pass-1 Checklist Verification (`ALL RESOLVED`)

Checked the repaired [draft-proof.md](notes/draft-proof.md) (`204` lines) and [verify.py](../../scratch/probe_biedl_2row/verify.py) (`847` lines) line by line against every Pass-1 item:

1. **Pass-1 Defect 1 (`L149` Completeness `QC` vs `QA/INT`) — RESOLVED (`L149–157`):**
   - Explicitly splits Case 1 ($p_L \in M_a$) into Subcase 1a ($M_a$ last move of $\sigma_a \implies$ `QC`) and Subcase 1b ($M_a$ not last move of $\sigma_a \implies$ internal last move $M^*$ has no mode-`BT` wall and $\ge 2$ walls whose leftovers all lie in $M_a \implies$ `QA` satisfies both $\nu_L = \text{prev\_need}$ and $\nu_R = 1$).
   - Case 2 ($p_L \notin M_a$) and the `R \in M_t` closing check (`L157`) are mathematically airtight.
2. **Pass-1 Defect 2a (`L151` Soundness induction measure) — RESOLVED (`L162`):**
   - Replaced with the strictly decreasing lexicographic measure $\mu(\mathrm{Can}(i, j, L, R, \dots)) := (j - i,\; \mathbf{1}[L \neq \bot] + \mathbf{1}[R \neq \bot])$ (and $j - \mathrm{pos}$ along `Chain`), proving finiteness and acyclicity of the recursion DAG.
3. **Pass-1 Defect 2b (`L159` Multi-wall acyclicity) — RESOLVED (`L169`):**
   - Replaced with the general single-vertex cut-vertex DAG gluing proof across $V_1, \dots, V_{t+1}$, covering arbitrary combinations of `QA`, `QB`, `QC`, and nested `INT` merges.
4. **Pass-1 Defect 2c (`L158` undefined `L0/CNJ/CJ` tags) — RESOLVED (`L168`):**
   - Removed all undefined internal tags and derived maximality cleanly from the inductive hypothesis on $\sigma_L$ and $\sigma_R$.
5. **Pass-1 Minor Nits — RESOLVED:**
   - `draft-proof.md:L3` fixed to `paper.tex:L960`;
   - `draft-proof.md:L178` fixed to `(t_p, 1, \nu)`;
   - `draft-proof.md:L181` clarifies global color set vs. $O(n)$ scan of $(i, j)$;
   - `verify.py` updated docstring (`n in 3..6`, removed shift mention), removed dead `rel in (0, 1)/(0, 2)` branches, and added both `((2,1),(2,3),(2,2),(2,3),(2,1))` (with explicit `QC_FALSE_QA_TRUE_CHECK`) and the $9$-column `QB->QA->QA` board (`16/16` handcrafted cases). *(Note: `draft-proof.md:L189` still cites `scratch/probe_biedl_2row/verify.py`, which should become relative `verify.py` upon promotion to `PROOF.md`.)*

### 6.2. New Blocking Defect Introduced During Pass-1 Repair (`draft-proof.md:L158`)

- **Location:** [draft-proof.md](notes/draft-proof.md) line `158`.
- **Quoted text:**
  > *"- If $R \notin M_t$ (i.e., $M_t \neq M_R$): then $M_t$ must remove at least one block strictly inside $(q_t, j)$ (satisfying $\nu_L = 1$ directly), and the last move $M^*$ of $\sigma_{t+1}$ is `TR` or `INT` (since $o_{q_t}$ is removed strictly before $M^*$)."*
- **Why this clause is literally false:**
  While $o_{q_t}$ is removed strictly before the **parent** move $M$, it need **not** be removed strictly before the last move $M^*$ of the child gap $\sigma_{t+1}$: $M_t$ itself can be the last move of $\sigma_{t+1}$ (branch **`TL`**, removing $o_{q_t}$ together with $\ge 1$ block strictly inside $(q_t, j)$)!
- **Explicit $3$-column counterexample:**
  $$\text{cols} = ((1, 0),\; (1, 2),\; (2, 2)).$$
  - Unique solution: move $1$ ($M_2$, color $2$) removes $\{(1, 1), (2, 0), (2, 1)\}$; move $2$ ($M$, color $1$) removes $\{(0, 0), (1, 0)\}$.
  - Here $M$ touches walls $q_1 = 0, q_2 = 1$ ($t = 2, q_t = 1, j = 3$), `QB` fires at $q_2 = 1$ setting $\nu'_2 = 1$, and $R = \bot \notin M_2$.
  - On the final gap $(q_2, j) = (1, 3)$, $\sigma_3$ consists solely of $M_2$: its last move is $M^* = M_2$ (branch **`TL`**, **not** `TR` or `INT`), and $o_{q_2} = (1, 1)$ is removed **by** $M^*$ (not strictly before $M^*$).
- **Exact $1$-line fix:**
  Replace the final clause of `L158` (`", and the last move $M^*$ of $\sigma_{t+1}$ is \`TR\` or \`INT\` (since $o_{q_t}$ is removed strictly before $M^*$)."`) with:
  > `", so $\sigma_{t+1}$ satisfies the inductive hypothesis for $\mathrm{Can}(q_t, j, (q_c, q_r, 1), R_{\mathrm{rem}}, q_b, b_R, \mathrm{ANY})$ (whether its last move is \`TL\`, \`TR\`, or \`INT\`)."`
  *(No other mathematical errors remain anywhere in [draft-proof.md](notes/draft-proof.md) or [verify.py](../../scratch/probe_biedl_2row/verify.py).)*

### 6.3. Pass-2 Verification Log

Commands:
```sh
PYTHONHASHSEED=1 .venv/bin/python -u scratch/probe_biedl_2row/verify.py
for s in 2 3; do PYTHONHASHSEED=$s .venv/bin/python -B -W error -u scratch/probe_biedl_2row/verify.py >/dev/null || exit 1; done && echo MULTI_SEED_PASS
```
Raw output (exit `0` on all three seeds):
```text
AST_SELF_AUDIT=PASS
QC_FALSE_QA_TRUE_CHECK=PASS qc=False qa=True tag=INT
HANDCRAFTED_CASES_PASS=16/16
EXHAUSTIVE_2x5_2COL_PASS=1024/1024
EXHAUSTIVE_2x4_3COL_PASS=1094/1094
EXHAUSTIVE_2x3_4COL_PASS=187/187
RANDOM_BFS_EQUIV_PASS=2000/2000
STRICT_EXACT_SIMULATION_PASS=1288/1288 (out of 4000 boards)
REVERSE_GEN_COMPLETENESS_PASS=2000/2000 (max_n=14)
STATE_COUNT n=10 k=2: can=171, chain=437
STATE_COUNT n=14 k=4: can=828, chain=4128
STATE_COUNT n=18 k=4: can=1174, chain=4830
ALL_BIEDL_2ROW_CLICKOMANIA_EXACT_CHECKS_PASS!!
MULTI_SEED_PASS
```

### 6.4. Pass-2 Verdict

- **Pass-2 Verdict:** **`FAIL`** (1-line regression at `draft-proof.md:L158` only; once that single clause is fixed, the entire proof and verifier are ready for immediate `PASS`).

---

## 7. Pass-3 Final Verification Addendum (2026-12-31 UTC)

- Verified [draft-proof.md](notes/draft-proof.md) line `158`:
  > *"- If $R \notin M_t$ (i.e., $M_t \neq M_R$): then $M_t$ must remove at least one block strictly inside $(q_t, j)$ (satisfying $\nu_L = 1$ directly), so $\sigma_{t+1}$ satisfies the inductive hypothesis for $\mathrm{Can}(q_t, j, (q_c, q_r, 1), R, q_b, b_R, \mathrm{ANY})$ (whether its last move is `TL`, `TR`, or `INT`)."*
- Confirmed:
  1. The $3$-column board `((1, 0), (1, 2), (2, 2))` (where the final gap $(1, 3)$ has sole/last move $M_2$ via branch `TL`) is now handled accurately.
  2. Notation for the active right boundary leftover $R$ is consistent with `L149` and `L157` (with Section 3.3 `L108–110` explicitly distinguishing `R_rem = \bot` when $\mathrm{hit\_j} = \mathrm{true}$ vs. `R_rem = R` when $\mathrm{hit\_j} = \mathrm{false}$).
  3. All three branches `TL`, `TR`, and `INT` are valid possibilities under $R \notin M_t$, while `SAME` is impossible since $M_t \neq M_R$.
  4. Document hygiene on [draft-proof.md](notes/draft-proof.md): `204` lines, zero absolute local-URI links, balanced math delimiters (`$$`: `2`, `$`: `1842`). *(On staging to `PROOF.md`, update the single verifier reference at `L189` from `scratch/probe_biedl_2row/verify.py` to relative `verify.py`.)*
- **Final Verdict:** **`PASS`**
