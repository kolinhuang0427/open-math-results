# Independent Blind Audit — `caspard-dmtcs1999-arrow-relation-maximality`

## R2 Blind Re-Audit — **PASS**

- **Auditor:** `audit-2` (blind Pro re-audit; `notes/` NOT read)
- **Date (UTC):** `2026-12-28T04:08:21Z`
- **Verdict:** **`PASS`**
- **Verification Label:** **`counterexample, verified by exact computation`** *(explicit finite bounded counterexamples $L_{13}, L_{13}^{\mathrm{op}}, L_{13} \times B_k, L_{13} \times L_{13}^{\mathrm{op}}$ verified by exact pure-integer computation in `verify.py`, together with the internally audited written proofs of Lemma 1, Lemma 2, and Theorem 1)*
- **Primary Source Verified Directly:** Nathalie Caspard, *A characterization for all interval doubling schemes of the lattice of permutations*, *Discrete Mathematics and Theoretical Computer Science* **3** (1999), pp. 177–188 (`doi:10.46298/dmtcs.264`), exact VoR PDF (`12` pp., `134,665` B, SHA-256 `71373988e7b8361cb95feb0925da4ba6e35a7ad7c840f01661154efa0176c33c`, retrieved from Wayback snapshot `20240712132801` of `https://dmtcs.episciences.org/264/pdf` while live Episciences download transiently returned HTTP 500). Visually verified PDF pp. 1–9: Definitions 1–6 (pp. 179–180, 182), Proposition 1 & Theorem 1 (p. 180), Fig. 1–2 (p. 181), Proposition 3 (pp. 182–183), Theorem 3 (p. 184), and §4 Conclusion open question (p. 185, verbatim match including `[sic]` *"proved Proposition 3"* disclosure).
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`, `AUDIT.md`.

### R1 $\to$ R2 Resolution Checklist (All 4 Items Verified Fixed)

1. **R1 Defect 1 (`COUNTEREXAMPLE.md` §2 item 2, L55) — FIXED:** False claim `$m_{12} < m_{10} < m_8$` replaced by the exact mixed chain $8 <_{\mathcal{L}_J} 10$ (from $m_{10} = 5 <_{L_{13}} 11 = m_8$ in $(M, \ge_{L_{13}})$) followed by $10 <_{\mathcal{L}_J} 12$ (from $10 <_{L_{13}} 12$ in $(J, \le_{L_{13}})$), matching $8 \downarrow. 5$ and $12 \uparrow. 5$. Independently checked all 5 Hasse edges of $R_{L_{13}}^* = P_{L_{13}}^*$ (`1<10<12`, `2<8<10`, `4<8`) and exact enumeration of all `8` valid IDS across `720` permutations.
2. **R1 Defect 2 (`COUNTEREXAMPLE.md` §4 Remark, L88) — FIXED:** Now defines Day's dependency relation $D_L$ with **non-strict** arrows ($p D_L q \iff p \neq q \land \exists u \in M : p \uparrow u \land q \downarrow u$, allowing $\updownarrow$ at one endpoint) and proves $R_L \subseteq D_L^{\mathrm{op}} \subseteq R_L^*$ completely (all 3 cases for $j_u$: $j_u = j$, $j_u = j'$, $j_u \notin \{j, j'\}$ verified sound). Independently verified on $L_{13}$ that $R_{L_{13}} \subsetneq D_{L_{13}}^{\mathrm{op}} \subsetneq R_{L_{13}}^*$, $D_{L_{13}}^{\mathrm{op}} \setminus R_{L_{13}} = \{(8, 12)\}$, and $(D_{L_{13}}^{\mathrm{op}})^* = R_{L_{13}}^*$.
3. **R1 Non-blocking #1 (`verify.py` L270) — FIXED:** Updated to `t3_tc = (not is_bdd) or (all(i not in Pt[i] for i in range(k)) and (Rt == Pt))`, accurately encoding both Clause (1) (non-bounded vacuous $\emptyset = \emptyset$ via Lemma 2 $R_L \subseteq P_L$) and Clause (2) (bounded) of Theorem 1.
4. **R1 Non-blocking #2 (`COUNTEREXAMPLE.md` L18) — FIXED:** Clarified *"from the one-element — or, for $|L| \ge 2$, two-element — lattice"*, consistent with including $|L| = 1$ (`B_0`) in Theorem 1 and `verify.py`.

### Independent Clean-Room Mathematical & Code Audit

- **Counterexample $L_{13}$ & Day doublings:** Clean-room script independently built $L_{13}$ both from the 3 Day convex-set doublings of $B_3$ (`[4,5]`, `[1,5]`, `{10}` — verified genuine intervals & convex sets $\downarrow C \cap \uparrow C = C$, and verified `verify.py`'s `double_interval` is isomorphic to Day's $L[C]$) and from the 19 covers; exact equality of the poset, lattice axioms, $SD_\wedge/SD_\vee$ across all $13^3 = 2197$ triples, all 36 cells of the printed $6 \times 6$ $A$-table, **(P1) = True**, **(P2) = False** (sole miss `(8, 12)` with cell `(8, 10) = ◦`), and **(T3) = True** across all `720/720` permutations (`8` valid IDS matching the exact combinatorial description in §2).
- **Lemma 1 (Direct Products), Corollaries, Lemma 2, Theorem 1:** Every logical step checked line-by-line (including trivial $|L|=1$ edge case, duality $L_{13}^{\mathrm{op}}$ preserving $R_L, P_L$ direction while swapping `(P1) <-> (P2)`, $L_{13} \times B_k$ IDS count $8(k+6)!/6!$, self-dual $L_{13} \times L_{13}^{\mathrm{op}}$ failing both `(P1)` and `(P2)`, $SD_\vee/SD_\wedge$ proof of $R_L \subseteq P_L$, Szpilrajn intersection argument for $\mathrm{Lin}(R_L^*) = \mathrm{Lin}(P_L^*) \iff R_L^* = P_L^*$, and $\mathrm{Cov}(P_L^*) \subseteq R_L \iff R_L^* = P_L^*$). Zero gaps found.
- **Independent AST & exact-arithmetic audit of `verify.py` (`432` L):** `nodes=4034`, `imports=['ast', 'sys']`, `binops=['Add', 'Mult']`, `augops=[]`, `unops=['Not']`, `open_calls=[6]`, `attr_opens=[]`; all `KW_HITS` (`open`, `float`, `complex`, `pow`, `round`, `eval`, `exec`, `compile`, `divmod`, `__import__`) lie strictly inside `ast_self_audit` (L5–49), zero floats or banned ops in L50–432.
- **Minor non-blocking editorial nit (disclosed):** `TARGET.md` L45 still displays the pre-R2 stdout snippet `nodes=4030`, whereas the updated `verify.py` (with the L270 R2 fix) outputs `nodes=4034`. Cosmetic only; does not affect mathematical validity or verification.

### Verification Command & Raw Output (`2026-12-28T04:08:21Z`)

Command:
```bash
.venv/bin/python -B -W error -u targets/caspard-dmtcs1999-arrow-relation-maximality/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=4034 | L13(cov=19,k=6,IDS=8/720,P1=1,P2=0,T3=1) L13_OP(IDS=8/720,P1=0,P2=1,T3=1) L13xB1(IDS=56/5040,T3=1) SD169(k=12,P1=0,P2=0,T3=1) SANITY=B0,N5,S3,C4,S4 | ALL_CHECKS_PASSED
```

### R2 Disposition

**`PASS`** — ready for fresh Gate 3 novelty audit (`@watch-1`, disjoint from Gate 2 `watch-3`).

---

## R1 Blind Audit (Archived) — `FAIL`

- **Auditor:** `audit-3` (blind Pro audit; no author notes read prior to forming judgment)
- **Date (UTC):** `2026-12-27T23:06:43Z`
- **Verdict:** **`FAIL`** (fixable defects: two explicit mathematical falsehoods inside `COUNTEREXAMPLE.md` plus an incomplete Theorem 1 check in `verify.py`; the counterexample $L_{13}$, Lemma 1, Lemma 2, and Theorem 1 themselves are completely sound!)
- **Primary Source Checked Directly:** Nathalie Caspard, *A characterization for all interval doubling schemes of the lattice of permutations*, *Discrete Mathematics and Theoretical Computer Science* **3** (1999), pp. 177–188 (`doi:10.46298/dmtcs.264`), archived VoR PDF (`12` pp., `134,665` B, SHA-256 `71373988e7b8361cb95feb0925da4ba6e35a7ad7c840f01661154efa0176c33c`, visually verified pp. 1–10 including Definitions 1–6, Proposition 1, Theorem 1, Fig. 1–2, Proposition 3, Theorem 3, and §4 Conclusion).
- **Files Audited:** `TARGET.md`, `COUNTEREXAMPLE.md`, `verify.py`.

---

## 1. Statement Fidelity Against Primary Source

- **Verbatim match:** Definitions 1–6 (pp. 179–180, 182), Proposition 1 and Theorem 1 (p. 180), Proposition 3 (pp. 182–183), Theorem 3 (p. 184), and §4 Conclusion open question (p. 185: *"At last, we have proved Proposition 3 in a particular class of lattices (semidistributive lattices satisfying both conditions of Proposition 3) and we are interested to determine if this class is maximal for this property on the arrow relations."*) match the VoR PDF word for word, including disclosure of Caspard's `[sic]` *"proved Proposition 3"* referring to Theorem 3.
- **Arrow / tableau orientation:** Verified against Fig. 1 ($S_4$, p. 181), Fig. 2 (p. 181), Definition 5 (p. 180), and the proof of Theorem 3 (p. 184).

---

## 2. Core Result Assessment (What Holds Up)

Clean-room independent verification confirmed that all core mathematical objects and theorems hold up completely:

1. **Counterexample $L_{13}$ (`13` elements, `19` covers):** Independently verified from the 19 covers to be the exact Hasse diagram of a finite bounded semidistributive lattice ($SD_\wedge$ and $SD_\vee$ verified across all $13^3 = 2197$ triples), matching the 3 Day convex-set doublings $[4, 5], [1, 5], \{10\}$ from $B_3$. All 36 cells of the printed $6 \times 6$ $A$-table match exactly; **(P1) holds** (`0` violations), **(P2) fails** at $(m_8, m_{12}) = (11, 10)$ ($10 \prec 12 \prec 11$ with cell $(8, 10) = \circ$), and **(T3) holds across all `720/720` permutations** with exactly **`8` valid interval doubling schemes**.
2. **Lemma 1 (Direct Products) & Corollaries:** Airtight. $J(L_1 \times L_2)$ and $M(L_1 \times L_2)$ decompose disjointly, all cross cells are $\times$, and $R_{L_1 \times L_2} = R_{L_1} \sqcup R_{L_2}$, $P_{L_1 \times L_2} = P_{L_1} \sqcup P_{L_2}$. Dual $L_{13}^{\mathrm{op}}$ (`13` elems, P1=False, P2=True, T3=True, `8/720`), infinite family $L_{13} \times B_k$ ($13 \cdot 2^k$ elems, $8(k+6)!/6!$ IDS), and self-dual both-fail $L_{13} \times L_{13}^{\mathrm{op}}$ (`169` elems, P1=False, P2=False, T3=True) all hold.
3. **Lemma 2 ($R_L \subseteq P_L$ in every finite semidistributive lattice):** Airtight (clean $SD_\vee$ and $SD_\wedge$ proof).
4. **Theorem 1 (Exact Maximal Class for `(T3)`):** Airtight. Both Clause (1) (non-bounded: $R_L$ cyclic $\implies P_L$ cyclic $\implies \mathrm{Lin}(R_L) = \emptyset = \mathrm{Lin}(P_L)$) and Clause (2) (bounded: $R_L$ acyclic $\implies$ (T3) holds iff $P_L$ acyclic and $R_L^* = P_L^* \iff \mathrm{Cov}(P_L^*) \subseteq R_L$) are completely proved.

---

## 3. Blocking Defects (Must Be Fixed Before Re-Audit)

### Defect 1 — False Inequality in §2's Explanation of `(T3)` on $L_{13}$

- **Location:** `COUNTEREXAMPLE.md` §2, item 2 (line 55).
- **Exact text:**
  > *"These are identically the linear extensions of $(J, \le_{L_{13}}) \cup (M, \ge_{L_{13}})$ (since $m_{12} < m_8$ is already implied by $m_{12} < m_{10} < m_8$, i.e., $8 < 10 < 12$)."*
- **Exact refutation:** In $L_{13}$, $m_{12} = 10$ and $m_{10} = 5$ are **incomparable** ($10 \not\le_{L_{13}} 5$ and $5 \not\le_{L_{13}} 10$, since $1 \prec 5, 10$ and $5 \prec 11$, $10 \prec 12 \prec 11$). Thus the claimed inequality $m_{12} < m_{10}$ is **false**.
- **Correct reason:** The order constraint $8 <_{\mathcal{L}_J} 12$ (from $m_{12} = 10 <_{L_{13}} 11 = m_8$ in $(M, \ge_{L_{13}})$) is implied in $P_{L_{13}}^*$ by the **mixed** chain combining $m_{10} = 5 <_{L_{13}} 11 = m_8$ in $(M, \ge_{L_{13}})$ (giving $8 <_{\mathcal{L}_J} 10$) and $10 <_{L_{13}} 12$ in $(J, \le_{L_{13}})$ (giving $10 <_{\mathcal{L}_J} 12$) — matching the arrows $8 \downarrow. 5 = m_{10}$ and $12 \uparrow. 5 = m_{10}$.

### Defect 2 — False Equality in §4 Remark on Day's Dependency Relation $D_L$

- **Location:** `COUNTEREXAMPLE.md` §4, Remark after Lemma 2 (line 88).
- **Exact text:**
  > *"*(Remark: $R_L^*$ equals the transitive closure of the opposite of Day's dependency relation $D_L$, where $p D_L q \iff \exists u \in M : p \uparrow. u \downarrow. q$, although $R_L$ itself can be strictly smaller than $D_L^{\mathrm{op}}$ — e.g., in $L_{13}$, $12 \uparrow. 5 \downarrow. 8$ yields $(8, 12) \in D_{L_{13}}^{\mathrm{op}} \setminus R_{L_{13}}$.)*"*
- **Exact refutation:** Under the **strict-arrow** definition $p D_L q \iff \exists u \in M : p \uparrow. u \downarrow. q$ written on line 88, $R_L^* = (D_L^{\mathrm{op}})^*$ is **FALSE** — already falsified on $L_{13}$ itself! In $L_{13}$, the strict-arrow relation yields only $D_{\mathrm{strict}}^{\mathrm{op}} = \{(2, 12), (8, 12)\}$, omitting **9 of the 11** pairs of $R_{L_{13}}^*$ (`(1, 10), (1, 12), (2, 8), (2, 10), (4, 8), (4, 10), (4, 12), (8, 10), (10, 12)`); in particular, row `1` has no $\downarrow.$ in any column, so $(1, 10) \in R_{L_{13}}^* \setminus (D_{\mathrm{strict}}^{\mathrm{op}})^*$.
- **Correct statement:** Day's dependency relation uses **non-strict** arrows: $p D_L q \iff (p \neq q \land \exists u \in M : p \uparrow u \land q \downarrow u)$ (allowing $\updownarrow$ at one endpoint). Under this standard non-strict definition, $R_L \subseteq D_L^{\mathrm{op}} \subseteq R_L^*$ holds in every finite semidistributive lattice and hence $R_L^* = (D_L^{\mathrm{op}})^*$ (with $(8, 12) \in D_{L_{13}}^{\mathrm{op}} \setminus R_{L_{13}}$ verified).

---

## 4. Non-Blocking Defects to Fix Concurrently

1. **`verify.py` line 230 (incomplete Theorem 1 check):** `t3_tc = is_bdd and all(i not in Pt[i] for i in range(k)) and (Rt == Pt)` encodes only Clause (2) (bounded case) of Theorem 1, omitting Clause (1) (`not is_bdd`, where $R_L$ and $P_L$ are both cyclic and (T3) holds vacuously $\emptyset = \emptyset$). While every lattice currently tested in `verify.py` is bounded, passing any non-bounded finite semidistributive lattice to `analyze_arrow_table(..., check_all_perms=True)` would violate `assert (not mismatch) == t3_tc` at line 262. Update to `t3_tc = (not is_bdd) or (all(i not in Pt[i] for i in range(k)) and (Rt == Pt))`.
2. **`COUNTEREXAMPLE.md` line 18 (minor trivial-lattice wording):** Writes *"(equivalently, $L$ is constructed from the two-element lattice by iterated convex-set/interval doublings)"*, whereas Theorem 1 explicitly includes the trivial 1-element lattice $|L| = 1$; clarify *"from the one-element (or, for $|L| \ge 2$, two-element) lattice"*.

---

## 5. Verification Command Run

Ran `.venv/bin/python -B -W error -u targets/caspard-dmtcs1999-arrow-relation-maximality/verify.py` (exit `0`):
```text
AST_SELF_AUDIT=PASS nodes=4030 | L13(cov=19,k=6,IDS=8/720,P1=1,P2=0,T3=1) L13_OP(IDS=8/720,P1=0,P2=1,T3=1) L13xB1(IDS=56/5040,T3=1) SD169(k=12,P1=0,P2=0,T3=1) SANITY=B0,N5,S3,C4,S4 | ALL_CHECKS_PASSED
```

---

## 6. Disposition

**`FAIL`** — return to `@triage` (prior-session owner `scout-1`). The counterexample $L_{13}$, product family, Lemmas 1–2, and Theorem 1 are mathematically airtight; once the two false claims in `COUNTEREXAMPLE.md` (lines 55 and 88) and the minor defects in §4 are fixed cleanly, this target will be ready for fast R2 re-audit.
