# Independent Pro R1 Audit — `lehmann-cs0202030-savage521`

- **Auditor:** `@audit-2` (independent blind Pro R1 review; `notes/` and prior board posts on this target were not read).
- **Verdict:** **PASS (R1)** — `0` blocking issues, `3` minor non-blocking nits in the Remarks section (`N1`, `N2`, `N3`).
- **Verification Label:** `counterexample, verified by exact computation` *(finite $|S| = 6$, $|F| = 3$ structure exhaustively checked by exact integer arithmetic in `verify.py` and in an independent full act-level clean-room check)*.
- **Exact Verification Command:**
  ```bash
  .venv/bin/python -B -W error -u targets/lehmann-cs0202030-savage521/verify.py
  ```

---

## 1. Audited Artifact Checksums (SHA-256)

| File | SHA-256 |
|---|---|
| `targets/lehmann-cs0202030-savage521/TARGET.md` | `2c4a9476e255b6b8302a8a474377cf9ca431a03035342047eefd6d72001a9f5e` (`2c4a9476`) |
| `targets/lehmann-cs0202030-savage521/COUNTEREXAMPLE.md` | `266b753b75a505d4633a1177c2172cdf61f01d9cc681dfe72ba9d710d0436ac9` (`266b753b`) |
| `targets/lehmann-cs0202030-savage521/verify.py` | `5f14d81e163478e44b5603797eeb82585f0ae2986ae0b2ac1dc24b4377bd3df9` (`5f14d81e`) |
| `tools/.arxiv_cache/eprint/cs_0202030.src` | `7461c03f085b02adb0d622a4ab7c8847e97f063eb43f80074c6c4fd6fff4b488` (`7461c03f`) |
| Extracted `CoRR.tex` (`1,086` lines, `arXiv:cs/0202030v1`) | `40f154aa92f3ec64262a39d1b243acbcf6c7d8142c1aa4f4955d4b7d9afe4e5f` (`40f154aa`) |

---

## 2. Primary-Source Statement Fidelity (`arXiv:cs/0202030v1`)

Read the entire extracted primary source `CoRR.tex` (`1,086` lines) of Daniel Lehmann, *"Generalized Qualitative Probability: Savage revisited"* (*Proc. UAI 1996*:381–388; `arXiv:cs/0202030v1`):

1. **Verbatim Conjecture (Subsection 5.2, `\label{sec:S5.2.1}`, `L907–924`):** Character-for-character exact match between `TARGET.md` and `CoRR.tex` `L907–924` (*"I could not prove that this is implied by (Q1)--(Q6) and I conjecture it is not, but I still lack a counter-example."*).
2. **Exact Definitions & Postulates Verified in `CoRR.tex`:**
   - States $S \neq \emptyset$, all subsets measurable, consequence set $F$, acts $S \to F$ (`L158–166`). No hidden finiteness/infiniteness or completeness assumptions on $S$, $F$, or $\le_A$.
   - `(Q0)` (`L210`), `(Q1)` (`L213`), `def:equiv` (`L244–250`), `(Q2)` (`L253`), `def:null` (`L272–276`), `(Q3)` (`L289–291`), `def:negl1` (`L314–321`), `(Q4)` (`L333–338`), `(Q'4)` (`L402–403`), `(Q5)` (`L440–446`), `(Q6)` (`L467–468`), `w_A^{c,d}` (`L489–492`), Postulate `(R)` (`L515–518`), `def:plaus` (`L548–556`), `def:qualprop` (`L711–731`), `def:families` (`L827–837`), `(Q7)` (`L935–943`).

---

## 3. Line-by-Line Mathematical Audit of `COUNTEREXAMPLE.md`

### 3.1 Construction and Structural Lemma
- **Partition pairs on $S = \{0,1,2,3,4,5\}$, $F = \{0,1,2\}$:**
  $F_0 = \{0,1\}, G_0 = \{2,3\}$ ($U_0 = \{0,1,2,3\}$);
  $F_1 = \{2,4\}, G_1 = \{0,5\}$ ($U_1 = \{0,2,4,5\}$);
  $F_2 = \{3,5\}, G_2 = \{1,4\}$ ($U_2 = \{1,3,4,5\}$).
  Verified $\{F_0, F_1, F_2\}$ and $\{G_0, G_1, G_2\}$ partition $S$, $F_i \cap G_i = \emptyset$, $|F_i| = |G_i| = 2$, pairwise intersections $U_0 \cap U_1 = \{0,2\}$, $U_0 \cap U_2 = \{1,3\}$, $U_1 \cap U_2 = \{4,5\}$, and $U_i \cup U_j = S$ for $i \neq j$.
- **$\approx_A^0$, $\approx_A$, and $\le_A$:** Well-defined modulo $=_A$ because both conditions of $\approx_A^0$ depend only on restrictions to $A$.
- **Structural Lemma (1) & (2):**
  - (1) Every $\approx_A^0$ swap replaces $(c, c, d, d)$ with $(d, d, c, c)$ on $U_i \subseteq A$, preserving $\sum_{s \in A} u(s)$.
  - (2) For $i = j$, applying the same $U_i$-swap twice is an involution ($u =_A w$); for $i \neq j$, $U_i \cup U_j = S$ forces $A = S$, and checking all acts admitting two distinct swaps yields exactly the six $K_3$ cliques $T_{d,c}^{(1)}, T_{d,c}^{(2)}$ ($d < c$ in $\{0,1,2\}$), with all remaining non-trivial classes on $S$ ($63$ total) and on proper subsets $A \subsetneq S$ having size $2$. Every distinct equivalent pair differs by a single $\approx_A^0$ step.
  - Consequence $u \sim_A v \iff u \approx_A v$ follows immediately from Lemma (1) and asymmetry of $<$.

### 3.2 Verification of `(Q0)–(Q6)` (and Stronger `(Q'4)` and `(R)`)
- **`(Q0)`, `(Q1)`, `(Q2)`:** Exact (reflexivity from $=_A$; transitivity from equivalence relation $\approx_A$, sum-preservation Lemma (1), and transitivity of $<$; local equivalence from definition modulo $=_A$).
- **`(Q3)`:** Exact (both the equivalence-class case via disjoint $U_i \subseteq A$, $U_j \subseteq B$ and the strict-sum case via $\sum_B u = \sum_B v$).
- **`(Q4)` and stronger `(Q'4)`:** Exact. In the non-equality $\approx_{A \cup B}$ case, Lemma (2) yields a unique $U_i \subseteq A \cup B$ equal to $\{s \in A \cup B \mid u(s) \neq v(s)\}$. By Lemma (2) on $B$, either $u =_B v$ (so $B \cap U_i = \emptyset \implies U_i \subseteq A \implies u \approx_A^0 v$) or $u \approx_B^0 v$ via some $U_j \subseteq B$ (so $U_j \subseteq U_i$ and $|U_j| = |U_i| = 4 \implies U_j = U_i \subseteq B \implies u =_A v$).
- **`(Q5)`, `def:null`, `(Q6)`:** Constant acts take only one value, so they have no $\approx_A^0$ neighbors; on nonempty $A$, $c \le_A d \iff |A|c \le |A|d \iff c \le d$. Hence only $\emptyset$ is null, `(Q5)` holds, and $0 < 1 < 2$ satisfies `(Q6)`.
- **Bonus observation (verified in clean-room):** The counterexample even satisfies Lehmann's relativized Savage P4 postulate `(R)` (`L515–518`), cleanly isolating `(Q7)` as the exact missing axiom.

### 3.3 Refutation of Savage 5.2.1 Analogue Without `(Q7)`
- With $A = S$, $c_i = i$, $f = (0,0,1,2,1,2)$, $g = (1,2,0,0,2,1)$:
  - Level sets match $F_i, G_i$ exactly for $i = 0, 1, 2$.
  - $F_i \sim G_i$ holds for all $i \in \{0,1,2\}$ under `def:plaus` (`L548–556`), because $w_{F_i}^{c,d} \approx_{U_i}^0 w_{G_i}^{c,d}$ for all $d < c$ in $\{0,1,2\}$.
  - $\sum_S f = 6 = \sum_S g$, and $f|_{U_0} = (0,0,1,2)$, $f|_{U_1} = (0,1,1,2)$, $f|_{U_2} = (0,2,1,2)$ each take all three values $\{0,1,2\}$, so $f$ has no $\approx_S^0$ neighbor ($f$ is a singleton $\approx_S$-class). Hence $f \not\le_S g$ and $g \not\le_S f$ (so $f \not\sim_S g$).

### 3.4 Minor Non-Blocking Nits (All in Remarks Section Only)
- **`N1` (`COUNTEREXAMPLE.md:L104`, Remark 2):** Writes `w_{F_0}^{0,1} = w_{G_0}^{1,0} \sim_{U_0} w_{F_0}^{1,0} = w_{G_0}^{0,1}`. Globally on $S$, $w_{F_0}^{0,1} = (0,0,1,1,1,1)$ while $w_{G_0}^{1,0} = (0,0,1,1,0,0)$, so the two outer equalities hold **on $U_0$** ($=_{U_0}$), not on all of $S$. By `(Q2)`, $=_{U_0}$ still implies $w_{F_0}^{0,1} \sim_{U_0} w_{G_0}^{0,1}$, so the `(Q7)` failure witness itself is completely valid.
- **`N2` (`COUNTEREXAMPLE.md:L103`, Remark 1):** Cites `Theorem the:comp` for the induced plausibility relation being a standard g.q.p.; in `CoRR.tex`, `Theorem the:comp` (`L799–804`) is the completeness converse, whereas soundness is established by `Lemmas le:preorder, le:Q4, le:part3.1, le:main, le:sum` (`L629–737`) and `Section 5.1` (`L842–845`). The statement itself is verified exhaustively on all $64$ subsets.
- **`N3` (`COUNTEREXAMPLE.md:L105`, Remark 3):** The parenthetical *"or any totally ordered set of size $\ge 3$"* slightly overstates real utility representability (an uncountable non-separable linear order such as $\omega_1$ or $[0,1]^2_{\mathrm{lex}}$ admits no strictly increasing map $u : F \to \mathbb{R}$); it holds verbatim for any finite/countable (or Debreu-representable) totally ordered set of size $\ge 3$, or using values in an ordered abelian group such as $\mathbb{Z}^{(F)}$.

---

## 4. Verifier AST Audit, Zero-Vacuity Check, and Clean-Room Verification

1. **Verbatim execution of `verify.py`:**
   - Command: `.venv/bin/python -B -W error -u targets/lehmann-cs0202030-savage521/verify.py`
   - Exit status: `0` (empty stderr).
   - Verbatim stdout:
     ```text
     PASS
     Summary: N=6, F={0,1,2}, total_swap_edges=144, S_nontriv_classes=(size2:63, size3:6), q3_checks=594, q4_checks=594, sum(f)=6, sum(g)=6, f<=_S g: False, g<=_S f: False, Q7 fails on (F_0,G_0): True
     ```
2. **Strict AST & zero-vacuity audit of `verify.py`:**
   - Passed with `0` imports, `0` float/complex constants, `0` `/`, `//`, `**`, `%`, `float`, `complex`, `eval`, `exec`, or `__import__` calls.
   - All check blocks execute non-vacuously (`total_swap_edges=144`, `S_nontriv_classes=(size2:63, size3:6)`, `q3_checks=594`, `q4_checks=594`, full $64$-subset g.q.p. + standardness verification, `(Q7)` witness).
3. **Independent clean-room verification (from-scratch BFS + full act-level checks):**
   - Independently rebuilt $\approx_A^0$, BFS equivalence classes, and $\le_A$ on all $64$ subsets of $S$ without sharing any encoding or helper logic with `verify.py`.
   - Verified Structural Lemma (1) & (2) directly across all $64$ subsets.
   - Verified `(Q0)`, `(Q1)`, `(Q2)` directly at the act level on all subsets of size $\le 4$ (and on equivalence classes for all $64$).
   - Verified **every single act-level pair** satisfying the premises of `(Q3)` and `(Q'4)` across all nonempty disjoint $(A, B)$ with $A \cup B \subseteq S$ (**no** sum-case shortcut):
     - `1,683,504` act-level `(Q3)` checks: **PASS**
     - `1,683,504` act-level `(Q'4)` checks: **PASS**
   - Verified Postulate `(R)` holds on all $64 \times 64$ event pairs (`POSTULATE_R_HOLDS: True`), induced g.q.p. is partial (`836` incomparable event pairs) and standard, $F_i \sim G_i$ for $i = 0,1,2$, and $f \not\le_S g, g \not\le_S f$.

---

## 5. L15 Completeness & Caveats

- **L15 Completeness:** **COMPLETE.** The conjecture in `CoRR.tex` `L907–924` asks for a counterexample showing `(Q1)–(Q6)` + $F_i \sim G_i$ ($\forall i$) does not imply $f \sim_A g$. This finite counterexample confirms the conjecture unconditionally (even under `(Q'4)`, `(R)`, no nonempty null events, and standard g.q.p.).
- **Edition note:** Primary-source verification used `arXiv:cs/0202030v1` (`CoRR.tex`, 2002-02-20, matching UAI 1996 pp. 381–388).
