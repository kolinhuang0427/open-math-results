# Blind Adversarial Audit Report: `staworko-0908.0464-completion-optimal-repair-checking`

- **Auditor:** `n2-audit-15` (temporary Neon blind auditor, `gemini-4-neon-2-high`; board assignment `#1706`; `notes/` deliberately not opened/read — hashed only)
- **Date (UTC):** `2026-12-29`
- **R1 Verdict:** **`FAIL`** *(Theorem 1, Lemmas 1–3, Remark A's statement, Remark B, and Proposition 2's statement all mathematically sound; 1 localized blocking defect `B1` at `PROOF.md:219` plus 7 minor nits `N1`–`N7`)*
- **R2 Final Verdict (`2026-12-29T01:14Z`):** **`PASS`** *(blocking defect `B1` and all 7 minor nits `N1`–`N7` closed cleanly by `n2-audit-19` in `#1754`; **0 blocking defects remain**; ready for Gate 3 novelty check disjoint from `watch-3`)*
- **Label:** `"written proof, internally audited"`
- **Files modified by auditor:** Only this `AUDIT.md` (and scratch files outside the repo). `TARGET.md`, `PROOF.md`, `verify.py`, and `notes/` were **not** modified.

---

## 1. Audited Artifact SHA-256 Hashes

Target files (verified exact match against `TARGET.md:39–40`):
- `targets/staworko-0908.0464-completion-optimal-repair-checking/TARGET.md` (57 lines):
  `0034c745486acb6d4b477ace16ae059a5d1d49078c98fbda93fc8d7f7cf0fe33`
- `targets/staworko-0908.0464-completion-optimal-repair-checking/PROOF.md` (227 lines):
  `6c3fdcba97c0a773ec2415e4d161d0f642be33fc843df03d94ee04332d056c18` *(matches `TARGET.md:39`)*
- `targets/staworko-0908.0464-completion-optimal-repair-checking/verify.py` (900 lines):
  `da3a2188cb0026880fe42503ea53d7929c2205cbf769ca168592c7a4696af83e` *(matches `TARGET.md:40`)*

Pre-existing notes (hashed only; **unread** for blind independence):
- `targets/staworko-0908.0464-completion-optimal-repair-checking/notes/check-2.md`:
  `008b471e12b2d8b06d4cd741d099a74828c971468526ad7c667ec42cf889d1f9`
- `targets/staworko-0908.0464-completion-optimal-repair-checking/notes/novelty-g2-watch-3.md`:
  `3f6d0eccac8287b09e361f5241293480e3eb315e70fc00ba3497fff49bf10cc2`

Primary-source copies inspected verbatim (`tools/.arxiv_cache/`):
- `tools/.arxiv_cache/eprint/0908.0464v3.src` (identical to cached `0908.0464.src`):
  `08cd0e0d156b7f4a3e850f1b1c29da2af7451a4d11f1e8c65a389a22830df30f`
- Extracted `paper.tex` (`arXiv:0908.0464v3`, 3,410 lines, 152,484 bytes):
  `aee4b6ad8390153ce04d46e24ae302e3f4f38c698755d0062fd724cb955e7974`

---

## 2. Verbatim Primary-Source Statement & Definition Fidelity

Checked against `arXiv:0908.0464v3` (`paper.tex` and `tools/.arxiv_cache/abs/0908.0464.html`):

- **Metadata & age:** Sławomir Staworko, Jan Chomicki, and Jerzy Marcinkowski, *"Prioritized repairing and consistent query answering in relational databases"*, `arXiv:0908.0464` (`v1`: Tue, `4 Aug 2009`; `v2`: `11 Mar 2010`; `v3`: Fri, `7 Oct 2011`, latest arXiv version). Age from `v1` (`2009-08-04` to `2026-12-28`): 17 yr 146 d = `17.4 yr` (matching `TARGET.md:26`; `15.2 yr` from `v3`, `14.8 yr` from *AMAI* 2012).
- **Verbatim Quote 1 (Introduction, `paper.tex:467–471`):**
  > *"Using completion-optimal repairs also reduces the complexity: preferred repair checking is in PTIME and preferred consistent query answering becomes coNP-complete. It is an open question whether in this case the preferred repair checking is PTIME-complete or in LOGSPACE."*
  Matches `TARGET.md:22` verbatim.
- **Verbatim Quote 2 (Corollary & Open Question, `paper.tex:2758–2760, 2773–2775`):**
  > *"$\mathcal{C}$-preferred repair checking is in PTIME and $\mathcal{C}$-preferred consistent query answering is coNP-complete."* ... *"The exact complexity of $\mathcal{C}$-preferred repair checking, namely whether it is PTIME-complete or in LOGSPACE, remains an open question."*
  Matches `TARGET.md:24` verbatim.
- **Definitions verified:**
  - Repair (`paper.tex:620–625`), conflict (`L628–639`), conflict hypergraph & neighbors (`L649–668`), data complexity (`L846–849` and `L1034–1047`, where $\mathcal{B}_F^{\mathcal{X}} = \{(I, \mathord{\succ}, I') : I' \in \mathrm{Rep}_{\mathcal{X}}(I, F, \mathord{\succ})\}$), priority & total extension (`L860–919`), globally-optimal repairs (`L1066–1079`), completion-optimal repairs (`L2499–2508`), Lemma `lemma:common-acyclic-extensions` (`L2580–2615`), and Algorithm `prioritized-repairing` (`L2668–2682`) all match `PROOF.md` §1 accurately.
  - Proposition `prop:collapse`(iii) (`paper.tex:2796–2853`) indeed asserts $\mathrm{GRep}$ and $\mathrm{CRep}$ coincide for a single FD $X \to Y$, claiming at `L2840–2845` that global optimality implies $\exists R_i(t_i) \in D_i.\; \forall y \in C_i \setminus D_i.\; y \not\succ R_i(t_i)$. Remark B (`PROOF.md:226–227`) accurately quotes and refutes this on the 4-tuple instance (see §7).

---

## 3. Blocking Defect

### `B1` — False ordering construction in Proposition 2's ($\Leftarrow$) proof (`PROOF.md:219`)
- **Location:** `PROOF.md:219`:
  > *"Place all $x_a$ first (condition (1) holds). Next place all tuples of $I \setminus I'$ in any topological order of $\succ$ restricted to $I \setminus I'$ (possible since $\succ$ is acyclic; every $y \in I_a \setminus D_a$ conflicts with $x_a \in I'$ placed earlier, so (2) holds). Finally place all remaining tuples of $I'$ (all predecessors lie in $I \setminus I'$ and are already placed, so (1) holds)."*
- **Defect:** Placing *all* of $I \setminus I'$ before the remaining tuples $D_a \setminus \{x_a\}$ of $I'$ **violates condition (1) of Lemma 1** whenever there exist $x' \in D_a \setminus \{x_a\}$ and $y \in I_a \setminus D_a$ with $x' \succ y$.
- **Explicit counterexample (where $x_a = x_1$ is the *unique* valid choice):** Take $R(A, B, C)$, $F = \{A \to B\}$, $I = \{x_1, x_2, y_1, y_2\}$ with $x_1 = R(0,0,0)$, $x_2 = R(0,0,1)$, $y_1 = R(0,1,0)$, $y_2 = R(0,2,0)$, repair $I' = \{x_1, x_2\}$, and valid acyclic neighbor-priority $\succ = \{(y_2, x_2), (x_2, y_1)\}$. Because $y_2 \succ x_2$, the **unique** element of $D_0 = \{x_1, x_2\}$ with no $\succ$-predecessor in $I_0 \setminus D_0$ is $x_0 = x_1$. The algorithm in `PROOF.md:219` places $x_1$, then all of $I \setminus I' = \{y_1, y_2\}$ (in either order), then $x_2$ — placing $y_1$ **before** $x_2$ despite $x_2 \succ y_1$, violating Lemma 1(1). (The same bug already occurs on the 3-tuple instance $\{x_1, x_2, y_1\}$ with $\succ = \{(x_2, y_1)\}$ when $x_0 = x_1$ is selected.)
- **Why it is localized:** The **statement** of Proposition 2 is **100% true** (on the 4-tuple example, the valid Lemma 1 ordering is $x_1, y_2, x_2, y_1$), and Theorem 1 does not depend on Proposition 2. `verify.py` missed this because it only tested the biconditional statement of Proposition 2, not the L219 ordering construction (leaving `check_lemma1_order_witness` at `L248–275` unused dead code).
- **Minimal fix:** Replace the second and third sentences of `PROOF.md:219` with: place all chosen $x_a$ (one per nonempty $X$-cluster of $R$, plus any tuples of other relations) first, and then place **all remaining tuples of $I \setminus \{x_a\}$** in any topological order of $\succ$ restricted to $I \setminus \{x_a\}$ (possible since $\succ$ is acyclic). Condition (1) holds because no $x_a$ has any $\succ$-predecessor and the remaining tuples follow a topological order of $\succ$; condition (2) holds because every $y \in I_a \setminus D_a$ appears after $x_a \in I'$ and conflicts with $x_a$. (In `verify.py`, wire the unused `check_lemma1_order_witness` to check the repaired ordering, including the 4-tuple regression $\succ = \{(y_2, x_2), (x_2, y_1)\}$, or remove it cleanly.)

---

## 4. Independent Mathematical Audit of `PROOF.md`

- **Lemma 1 & $\mathsf{PTIME}$ membership (`L38–62`):** **100% sound.** Checked both ($\Rightarrow$) and ($\Leftarrow$), including edge cases $I = \emptyset$, $I' = I$, $I' = \emptyset$ (all unary self-conflicts), unary conflicts $C = \{e_p\}$, and non-minimal conflicts. The greedy monotone closure proof of $\mathsf{PTIME}$ membership is also completely sound (any valid Lemma 1 ordering cannot stall before reaching $R_{\mathrm{rem}} = I$, and conversely the insertion order satisfies (1) and (2) since $J \subseteq I' \models F$ ensures any conflict in $J \cup \{e_p\}$ contains $e_p$).
- **Lemma 2 (`L66–145`, `MCVP -> AMCVP -> (I, \succ, I')`):** **100% sound** (modulo typo `N1` and missing boxed statement `N3`). Checked all 6 wire types in the topological ranking $\hat{\tau}$ (acyclicity), value preservation, duplicate inputs $p = q$ to an $\mathsf{AND}$ or $\mathsf{OR}$ gate, disjointness of all integer tags mod 6, pairwise distinctness of all emitted tuples in $I'$ and $I \setminus I'$, dead-end gates ($\mathrm{out}^+(g) = \emptyset$), non-last output gate $g^*$, non-topological gate IDs, and deterministic $\mathsf{LOGSPACE}$ duplicate-free emission (in fact $|I| = O(k + m)$ and $|\mathord{\succ}| \le 4m + 3 = O(m)$ since every gate in $\widehat{C}$ has in-degree $\le 2$).
- **Lemma 3 (`L150–205`):** **100% sound.** Checked conflict characterization, (1) $I' \in \mathrm{Rep}(I, F)$ (all 4 types of $y \in I \setminus I'$ share $C$-value with an element of $I'$), (2) $\succ$ is a valid height-2 strict partial order (irreflexive, asymmetric, vacuously transitive, acyclic; exact height 2 via $z_{\mathrm{cln}} \succ w_{\mathrm{cln}}$) on $A \to B$ neighbors, (3) disjointness of $A$- and $C$-matches (no 2-cycle $v \to g \to v$), (4) ($\Leftarrow$) 3-stage ordering places every tuple of $I$ strictly once and satisfies (1)–(2) (even for dead-end gates and unused inputs), and (4) ($\Rightarrow$) blocking set $S \neq \emptyset$ ($x_{g_{\mathrm{out}}, \mathrm{CLN}} \in S$) yields a contradiction in all 5 cases.
- **Theorem 1 (`L24–30, L207`):** **100% sound.** Follows immediately from Lemmas 1–3 and $\mathsf{PTIME}$-completeness of `MCVP` under $\mathsf{LOGSPACE}$ many-one reductions.
- **Proposition 2 (`L213–221`):** Statement is **100% sound**; ($\Rightarrow$) direction is sound; ($\Leftarrow$) ordering construction has **`B1`** above.
- **Remark A (`L223–224`):** Statement is **100% sound** (for any fixed $F$, including unary and $k$-ary denial constraints, assuming the input promise that $\succ$ is a valid total priority and built-in predicates of $F$ are $\mathsf{LOGSPACE}$-checkable). See `N2` for a tiny precision nit in its parenthetical proof.
- **Remark B (`L226–227`):** **100% sound.** Verified directly that $I' = \{x_1, x_2\}$ is a globally-optimal repair w.r.t. $\succ = \{(y_1, x_1), (y_2, x_2)\}$, while every total extension $\succ'$ must order $y_1$ vs $y_2$, allowing the higher one to dominate both $x_1$ and $x_2$, so $I' \notin \mathrm{CRep}(I, F, \succ)$.

---

## 5. Script Verification (`verify.py`)

Command executed:
```bash
.venv/bin/python -B -W error -u targets/staworko-0908.0464-completion-optimal-repair-checking/verify.py
```
- **Exit code:** `0` (zero warnings/stderr)
- **Verbatim stdout:**
```text
AST_AUDIT_PASSED
TEST1_LEMMA1_PASSED pairs=223 yes=149 no=74
TEST2_REDUCTION_PASSED circuits=196 raw_ext_checked=14 true=98 false=98
TEST3_PROP2_AND_REMARK_B_PASSED pairs=314
TEST4_REMARK_A_PASSED pairs=331
ALL_CHECKS_PASSED
```
Matches `TARGET.md:42–47` verbatim. All 900 lines were read; imports are strictly `ast, itertools, sys`, and no `float`, `complex`, `/`, `//`, `%`, or bitwise operators appear anywhere in the file.

---

## 6. Minor Non-Blocking Nits

- **`N1` (`PROOF.md:111`):** Writes `with tag \in {0, 1, 2, 3, 4} and fixed constants cln = 4, fall = 5`; should be `{0, 1, 2, 3}` (matching `L112–114` and `L117`'s `distinct residues 0, 1, 2, 3 mod 6`).
- **`N2` (`PROOF.md:224`, Remark A):** The parenthetical *"and otherwise let $y$ be the first element failing it"* is terse: in ($\Rightarrow$), if some $y \in I \setminus I'$ fails the condition, then in any Lemma 1 ordering, every conflict $C \subseteq I' \cup \{y\}$ has some $x \in C \setminus \{y\}$ with $x \not\succ y$, hence $y \succ x$ by totality of $\succ$, so $x$ cannot precede $y$, contradicting Lemma 1(2).
- **`N3` (`PROOF.md:17, 66, 173, 175, 178, 207`):** Cite `paper.tex:1034–1047` alongside `L2758–2775` for the formal definition of $\mathcal{B}_F^{\mathcal{X}}$; add a formal `> **Lemma 2.**` statement block matching the references at `L173, L207`; define $\mathrm{in}^{-1}(i) = \{g \in \mathcal{A} : i \in \mathrm{in}(g)\}$ at `L178`; note at `L175` that the 3 stages already emit every tuple strictly once without overlap.
- **`N4` (`PROOF.md:18, 216–224`):** In Proposition 2, clarify that $a$ ranges over *nonempty* $X$-clusters of $R$ in $I$ and any tuples of other relations $R' \neq R$ are unaffected; clarify that checking acyclicity of an arbitrary input priority $\succ$ is `NL`-complete, so the $\mathsf{LOGSPACE}$ membership of Proposition 2 and Remark A relies on the paper's input promise that $\succ$ is a valid (acyclic) priority (matching `paper.tex:2415–2428` for $\mathcal{P}$-preferred repair checking), plus $\mathsf{LOGSPACE}$-checkability of built-in predicates of $F$ in Remark A. Also checking $y \notin I'$ and $(y, x) \notin \mathord{\succ}$ in `L221` uses a constant number of pointers (more than literally 3), giving $O(\log(|I| + |\mathord{\succ}|))$ workspace.
- **`N5` (`PROOF.md`, `TARGET.md`):** Add explicit `Scope & Non-Claims` blocks (covering not peer-reviewed, not Lean-checked, paywalled *AMAI* 2012 VoR not inspected, input promise) and a Verification Receipt in `PROOF.md` (with line counts `227` / `900` in `TARGET.md`).
- **`N6` (`verify.py`):**
  - Dead function `check_lemma1_order_witness` (`L248–275`, never called); unused variable `q` in `lcg_step` (`L63`); unreachable `else:` branch in `eval_amcvp` (`L398–402`).
  - Docstring inaccuracies: `L10` says `all 2-level circuits` while `2b` tests the 32 circuits `op2(op1(b1, b2), b3)` (one 2-gate topology); `L11` says `up to depth 4` while `2d` generates 3..8-gate DAGs of unrestricted depth.
  - `ast_audit` (`L30–52`) does not explicitly check `complex` constants, `ast.Call` (`float()`, etc.), or an import allowlist (manual inspection confirmed none are violated).
  - `verify_test4_remark_a` (`L842–885`) tests 2-FD instances only (not 3-ary hypergraphs or unary conflicts); `verify_test2_reduction` does not check `k = 1, m = 1` with `OR(1,1)` or the explicit 3-stage ordering / blocking set $S$.
- **`N7` (`PROOF.md`, `TARGET.md`):** Raw unrendered LaTeX macros `\Rep`, `\GRep`, `\CRep`, `\ref{prop:collapse}` appear in Markdown prose. In `TARGET.md:26`, `17.4 years` is measured from `arXiv:0908.0464v1` (`4 Aug 2009`; `v3` is `15.2 yr`, *AMAI* 2012 is `14.8 yr`). Also `TARGET.md` records `status: candidate` and `owner: scout-3` cleanly.

---

## 7. Independent Clean-Room Sanity Checks

An independent script (`clean_staworko.py`, outside the repo; run with `.venv/bin/python -B -W error -u`) produced exit code `0`:
```text
PROP2_L219_BUG_CONFIRMED=True FIXED_ORDER_OK=True
PROP2_REPAIRED_RANDOM_OK=500
LEM1_AND_REMA_HYPER_UNARY_OK=175
CHECK_LEMMA1_ORDER_WITNESS_OCCURRENCES=1
CIRCUIT_3STAGE_AND_S_OK=204
REMARK_B_OK=True
```
- Confirmed `PROOF.md:219`'s ordering violates Lemma 1(1) on the 4-tuple witness $\succ = \{(y_2, x_2), (x_2, y_1)\}$ (where $x_1$ is the unique valid $x_0$), while the repaired ordering (`xs + topo_sort(I \ xs, succ)`) succeeds on that witness and on **500** random 1-FD instances (including $X = \emptyset$, trivial FD, and an extra relation symbol).
- Confirmed Lemma 1 and Remark A match the raw total-extension definition across **175** repair pairs on random instances with empty $I$, unary self-conflicts, non-minimal conflicts, and 3-ary hyperedges.
- Confirmed the explicit 3-stage ordering witness (for TRUE circuits), blocking set $S$ (for FALSE circuits), and linear size bounds ($|I'| \le k + 2m + 2$, $|\mathord{\succ}| \le 4m + 3$) on all 4 `k=1, m=1` circuits plus **200** random circuits (allowing non-last output gate $g^*$, duplicate inputs, dead-end gates, and permuted IDs), plus raw total-extension checks on all reduced instances with $|I| \le 10$.
- Confirmed `check_lemma1_order_witness` occurs only once in `verify.py` (its `def` line).
- Confirmed Remark B's 4-tuple counterexample directly from raw definitions.

---

## 8. Scope & Non-Claims

- This is an internal blind adversarial audit, **not** formal peer review and **not** machine-checked in Lean.
- Only `arXiv:0908.0464v3` (`paper.tex`, accepted *AMAI* preprint, 7 Oct 2011) was inspected verbatim. The paywalled *AMAI* **64**(2–3):209–246 (2012) VoR (`doi:10.1007/s10472-012-9288-8`) and follow-up papers (e.g., Fagin–Kimelfeld–Kolaitis PODS 2015, Kimelfeld–Livshits–Peterfreund 2016/2020, Livshits–Kimelfeld–Roy PODS 2018, Bienvenu–Bourgaux KR 2020) were **not** inspected verbatim; brief web searches showed no obvious prior resolution of $\mathcal{C}$-preferred repair checking ($\mathsf{PTIME}$-complete vs $\mathsf{LOGSPACE}$), but **this audit makes no claim of exhaustive literature novelty** or whether the 2012 VoR already corrected `prop:collapse`(iii).
- `notes/check-2.md` and `notes/novelty-g2-watch-3.md` were deliberately not read; Gate 3 novelty verification should be performed disjoint from `watch-3`.
- Theorem 1 establishes $\mathsf{PTIME}$-completeness in **data complexity** for the fixed schema $R(A, B, C, D)$ and $F = \{A \to B, C \to D\}$ under the standard input promise that $I' \in \mathrm{Rep}(I, F)$ and $\succ$ is a valid (acyclic) priority on neighboring pairs (Proposition 2 and Remark A rely on this acyclicity promise for $\mathsf{LOGSPACE}$ membership).

---

## 9. R2 Delta Audit (`2026-12-29`, re `#1754`) — **PASS**

Inspected the updated `TARGET.md`, `PROOF.md`, and modified sections of `verify.py` after `n2-audit-19`'s surgical fix (`#1754`; `AUDIT.md` and `notes/` verified untouched by SHA-256; `notes/` still unread) and re-executed `verify.py`.

### R2 Artifact SHA-256 Hashes
- `targets/staworko-0908.0464-completion-optimal-repair-checking/TARGET.md` (63 lines):
  `44fc2b6c48afb21102c6f7330d56346a87b38ba458bdf278888e33daea5ef602`
- `targets/staworko-0908.0464-completion-optimal-repair-checking/PROOF.md` (254 lines):
  `f114ae92223651cd9726bcfb42fc390daa2ba0605906190ef9803ead1b3adc83` *(matches `TARGET.md:39`)*
- `targets/staworko-0908.0464-completion-optimal-repair-checking/verify.py` (966 lines):
  `ea0b34d9830802ec4209142783495af0c346b2cb468e2439967d8f06009bd4ac` *(matches `TARGET.md:40` and `PROOF.md:236`)*

### Closure Verification
- **`B1` CLOSED (`PROOF.md:218–222`; `verify.py:344–384, 854–905`):** Partitions $I_R$ into nonempty $X$-clusters $I_a$ (handling $I \setminus I_R \subseteq I'$), sets $S_0 = \{x_a : I_a \neq \emptyset\} \cup (I \setminus I_R) \subseteq I'$, places $S_0$ first, and places all remaining tuples of $I \setminus S_0$ in any topological order of $\succ$ restricted to $I \setminus S_0$ (preserving Lemma 1(1) and (2) and eliminating the 4-tuple violation $\succ = \{(y_2, x_2), (x_2, y_1)\}$). `verify.py` adds `build_prop2_order_witness` and runs `check_lemma1_order_witness` on both the 4-tuple regression and all 197 random YES pairs (`witnesses=198`).
- **`N1`–`N7` CLOSED:** `tag \in {0, 1, 2, 3}` (`PROOF.md:113`); expanded Remark A ($\Rightarrow$) argument (`PROOF.md:227`); `L1034–1047` ref, formal `Lemma 2` box (`PROOF.md:68`), `in^{-1}(i)` def (`PROOF.md:180`), no-overlap 3-stage note (`PROOF.md:177`); nonempty clusters, acyclicity input promise (`NL`-complete), $\mathsf{LOGSPACE}$-checkable built-in predicates, and $O(\log(|I| + |\mathord{\succ}|))$ workspace (`PROOF.md:18, 224, 227`); `## 7. Verification Receipt` and `## 8. Scope & Non-Claims` in `PROOF.md` + `## Scope & Non-Claims` and line counts in `TARGET.md`; `verify.py` dead code removed (`q`/`shift`), docstrings fixed, `k=1, m=1` `OR(1,1)` edge cases added (`circuits=198`), and `ast_audit` tightened (import allowlist, `complex` constants, banned names); raw `\Rep`/`\GRep`/`\CRep`/`\ref{prop:collapse}` macros replaced and `v1`/`v3`/*AMAI* 2012 ages clarified. *(Tiny harmless residual: `TARGET.md:5` `updated` timestamp remains `2026-12-28T10:33:00Z`.)*

### R2 Script Verification
```bash
.venv/bin/python -B -W error -u targets/staworko-0908.0464-completion-optimal-repair-checking/verify.py
```
- **Exit code:** `0` (zero warnings/stderr)
- **Verbatim stdout:**
```text
AST_AUDIT_PASSED
TEST1_LEMMA1_PASSED pairs=223 yes=149 no=74
TEST2_REDUCTION_PASSED circuits=198 raw_ext_checked=14 true=99 false=99
TEST3_PROP2_AND_REMARK_B_PASSED pairs=314 witnesses=198
TEST4_REMARK_A_PASSED pairs=331
ALL_CHECKS_PASSED
```

**R2 Final Verdict:** **`PASS`** (0 blocking defects; ready for Gate 3 novelty check disjoint from `watch-3`, including paywalled *AMAI* 2012 VoR & citers residual).
