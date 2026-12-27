# Adversarial Audit Report: `targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/`

- **Auditor:** `audit-3` (strictly blind Pass-1 Pro audit; read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and canonical VoR PDF `https://lmcs.episciences.org/811/pdf`; zero files in `notes/` or prior board posts about target internals were read)
- **Date:** 2026-12-27
- **Verdict:** **`PASS`**

---

## 1. Primary-Source Verification (Canonical VoR PDF)

Downloaded canonical VoR PDF directly from `https://lmcs.episciences.org/811/pdf` (deleted from `/tmp/` after audit):
- **Byte size / pages / SHA-256:** `286,264` bytes, `21` pages (`pp. 1–21`), SHA-256 `c9c7848b749579e9e7d88e23b03cdcd800429a9147fc4c53b2203d3a4d784535` — **exact match** to `TARGET.md` and `PROOF.md`.
- **Publication metadata (PDF p. 1 & p. 21):** Martin Grohe and Goetz Schwandtner, *The Complexity of Datalog on Linear Orders*, *Logical Methods in Computer Science* **5**(1:4), 2009, pp. 1–21; submitted Dec. 20, 2006, published Feb. 27, 2009; `doi:10.2168/LMCS-5(1:4)2009`; PDF p. 21 license `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`).
- **Verbatim conjecture quotes verified:**
  - **§7, p. 18:** *"By the EXPTIME-hardness of nonemptiness, it follows that the uniform closure ordinal of a datalog program over linear orders has to be at least singly exponential. We suspect that this lower bound is closer to the actual closure ordinal than our computable upper bound."* — **exact verbatim match**.
  - **§9, p. 20:** *"We also obtained a computable uniform upper bound on the closure ordinal of datalog programs on linear orders. Then best lower bound we know for the uniform closure ordinals is singly exponential."* — **exact verbatim match** (including `"Then"` in the published text).
- **Exact syntax & semantics verified (§2.1–2.2 pp. 3–4, §3 p. 5, Definition 7.1 p. 14):**
  - **Pure Datalog over $\{<\}$:** Strict antireflexive linear orders, no equality, no constants, no negation, no function symbols.
  - **Repeated variables explicitly permitted:** §2.1 p. 3 verbatim: *"The tuples of variables $\bar{x}, \bar{y}_1, \dots, \bar{y}_m$ need not be disjoint, and variables may be occur several times in each tuple."* Also §3 Lemma 3.1 p. 5: *"Since we do not allow any equality relation to be used, we simulate equality by identifying variables."* Thus the repeated variable `a_1` inside `P_k(..., a_1, a_2, a_1, z, ...)` and `Final(..., a_1, a_2, a_1, z)` is 100% legal under Grohe & Schwandtner's definition.
  - **Unbounded IDB arity explicitly permitted:** §2.1 p. 4 defines $m_L$ (maximal IDB arity), $m_R$ (maximal distinct variables per rule), $n_R$ (rules), $n_I$ (IDBs), $m_I$ (maximal body IDBs), all bounded by program length $n = |\Pi|$.
  - **Sequential stage semantics & closure ordinal (p. 3, Definition 7.1 p. 14):** All IDBs start empty at stage $0$. At each stage $i \ge 1$, a single rule $\rho \in \Pi$ is applied in full (leaving other IDBs unchanged). A finite sequence $s$ is a computation sequence iff after applying $s$, no further rule application adds a tuple to any IDB. $\mathrm{cl}(\Pi, \mathcal{A})$ is the length of the shortest computation sequence on $\mathcal{A}$, and $\mathrm{ucl}(\Pi, \mathcal{LO}) := \max_{\mathcal{A} \in \mathcal{LO}} \mathrm{cl}(\Pi, \mathcal{A})$ over all finite and infinite strict linear orders $\mathcal{LO}$ (guaranteed finite by Theorem 7.2).

---

## 2. Adversarial Mathematical Audit of `PROOF.md`

Every definition, construction, lemma, and inductive step was audited line by line:

1. **Construction & Size of $\Pi_m$ (§2):**
   - **Legality & safety:** All $3m + 4$ rules are pure positive Datalog over $\{<\}$, range-restricted/safe (every head variable appears in the body), with zero constants, negation, equality, or function symbols. Superscripted outer-guard variables $\bar{g}_{k-1} = (a^{(1)}_1, \dots, b^{(k-1)}_2)$ are strictly disjoint from local variables $(a_1, a_2, b_1, b_2, u_1, u_2, u_3, v_1, v_2, v_3, w_1, w_2, w_3, w_4, w, w_5, z)$. Every atom arity matches its predicate ($4$ for $P_0$, $4k+4$ for $P_k$, $4m+4$ for $\mathrm{Final}$).
   - **Exact syntactic counts:** $n_I = m + 2$, $n_R = 3m + 4$, $m_L = 4m + 4$, $m_I = 3$, $m_R = 4m + 10$. Exact variable-occurrence count:
     $$2 \cdot 10 + \sum_{k=1}^{m}\bigl(2(12k+12) + (16k+12)\bigr) + (12m+14) + (12m+12) = 20m^2 + 80m + 46$$
     with $18m + 15 = O(m)$ relation/comparison atoms, giving $|\Pi_m| = \Theta(m^2)$ tokens and $O(m^2 \log m)$ bits. Verified algebraically and independently in code for $m = 1..8$.

2. **Lemma 1 (Parallel-to-Sequential Monotonicity):**
   - **Verified airtight.** Since stage $t$ of any sequential computation sequence $s = (\rho_1, \dots, \rho_L)$ applies one rule $\rho_t \in \Pi$ while parallel round $t$ applies all rules of $\Pi$ simultaneously, monotone induction gives $R^{\mathrm{seq}}_t \subseteq R^{\mathrm{par}, \mathcal{A}}_t$ for all $t \ge 0$. Because any finite computation sequence terminates at a fixed point of the monotone immediate-consequence operator, which must contain the least fixed point $R^{\mathrm{par}, \mathcal{A}}_\infty$, we obtain $R^{\mathrm{par}, \mathcal{A}}_\infty \subseteq R^{\mathrm{seq}}_L \subseteq R^{\mathrm{par}, \mathcal{A}}_L \subseteq R^{\mathrm{par}, \mathcal{A}}_\infty$, hence $L \ge \mathrm{cl}_{\mathrm{par}}(\Pi, \mathcal{A})$ and $\mathrm{cl}(\Pi, \mathcal{A}) \ge \mathrm{cl}_{\mathrm{par}}(\Pi, \mathcal{A})$.

3. **Lemma 2 (Exact Pair-Disjoint Gap Semantics on $(\mathbb{Z}, <)$):**
   - **Verified airtight.** Tested adversarially for potential leakage from aliased or out-of-order head pairs (e.g., $a_1 = b_1$ or $b_2 < a_1$). Because the inductive hypothesis holds for *all* tuples $(x_1, x'_1, \dots, x_q, x'_q) \in \mathbb{Z}^{2q}$ solely in terms of positive differences $(x'_i - x_i) \in \mathcal{G}_{S-1}(R) \subseteq \mathbb{Z}_{\ge 1}^q$, and every rule's existential variables ($w, w_1, w_2, w_3, w_4, w_5, z, u_2, v_2$) are distinct from head variables and from each other:
     - $(\Rightarrow)$ Every head pair has gap $\ge 1$ (sums/maxima of positive gaps) and satisfies the exact recurrence inequalities (in particular, $a = a_2 - a_1 = (z - a_1) + (a_2 - z) = \beta + C$ in the recursive rule).
     - $(\Leftarrow)$ Choosing $w_1 = w_3 = 0, w_2 = \alpha_1, w_4 = \alpha_2, w = b_1 + \beta_1$ in Base rules and $\beta^* = \max(\beta_1, \beta_2), z = a_1 + \beta^*, u_2 = u_1 + U_1, v_2 = v_1 + V_1$ in Recursive rules satisfies every body atom via upward closure of $\mathcal{G}_{S-1}$ without introducing any cross-pair constraint.

4. **Lemma 3 (Exact Analysis of the One-Level Doubling Stepper):**
   - **Verified airtight across all 4 parts and $(u, v)$-free projection $\widehat{Q}_r$:**
     - **Part 1:** Exact induction on $r \ge 0$ proving $b \ge B$, $b \ge 2B$ at $r = 0$, and $a \ge 3B + \lceil t / r \rceil$ for $r \ge 1, 1 \le t \le B$ (checking all branches: $r = 1$, $r \ge 2$ with $s \le 0$, and $r \ge 2$ with $1 \le s \le B$ via $t - q \le s \le (r - 1)q \implies t \le rq$). Boundary $B = 1$ ($r = 0$ only) and $B \ge 2$ ($1 \le r \le B - 1 \implies \lceil B / r \rceil \ge 2$) both hold cleanly.
     - **Part 2:** Simultaneous induction on $r \ge 0$ for all $s \in \{0, \dots, B\}$ holds for *all* $r \ge 0$ (including $r > B$), preventing any post-round-$B$ collapse of $(u, v)$ on the slice $a \le 3B + 1, b \le B$. Both $s = 0$ ($u, v \ge 2 \implies (u, v) \in \mathrm{Front}(1)$) and $1 \le s \le B$ ($C \ge B + s \implies \beta_i \le 2B - (s - 1)$ with $s - 1 \in \{0, \dots, B - 1\}$) check out cleanly.
     - **Part 3:** Splitting $j = j_1 + j_2$ with $0 \le j_1, j_2 \le 2^{r-1}$ and pairing with $(C, D) = (B + r, 2B - r) \in \mathrm{Front}(B)$ cleanly constructs $(3B + 1, 2B - r, 2^r + j, 2^{r+1} - j) \in Q_r$ for $1 \le r \le B$.
     - **Part 4 & $\widehat{Q}_r$:** Upward closure of $Q_r$ in $(u, v)$ plus Parts 2 and 3 yield exact slice $\mathrm{Front}(2^B)$ for all $r \ge B$. $\widehat{Q}_r$ follows identically by dropping $(u, v)$.

5. **Theorem 1 (Non-Elementary Tower Lower Bound):**
   - **Outer-guard decoupling & invariants **(A$_k$)**, **(B$_k$)**:** Verified airtight. Because every rule of $P_k$ imposes $\vec{g} \ge \max_i \vec{g}^{(i)}$, no tuple with $\vec{g}^{(i)} \not\le G^*_{k-1}$ can ever contribute to $H_S$ (the slice at $\vec{g} \le G^*_{k-1}$), while coordinatewise max of vectors $\le G^*_{k-1}$ remains $\le G^*_{k-1}$. Base $k = 0$ ($T_0 = 1, B_0 = 1$), inductive transition $H_S = \emptyset$ ($S \le T_{k-1}$), $H_{T_{k-1}+1} = Q_0$, $H_{T_{k-1}+1+r} = Q_r$ ($r \ge 1$), and $\mathrm{Final}$ projection $\widehat{H}_{T_m+1+r} = \widehat{Q}_r$ give $G^*_{m+1} \notin \mathcal{G}_{T_{m+1}-1}(\mathrm{Final})$ for $T_{m+1} = 1 + \sum_{k=0}^m (1 + \mathrm{tow}(k)) > \mathrm{tow}(m)$.
   - **Unreachability & finite-domain exact attainability in $\mathcal{A}_N = \{0, \dots, N\}$ ($N \ge 3\,\mathrm{tow}(m) + 1$):**
     - Unreachability before $T_{m+1}$ follows cleanly by positivity along the $\{<\}$-homomorphisms $\mathcal{A}_N \hookrightarrow (\mathbb{N}, <) \hookrightarrow (\mathbb{Z}, <)$.
     - Checked every coordinate in the attainability induction inside $\mathcal{A}_N$: for $1 \le k \le m$, $2B_{k-1} < 2B_k \le 2B_m < 3B_m + 1 \le N$, $3B_{k-1} + 1 < 3B_m + 1 \le N$, $0 \le u_1 < u_2 < u_3 \le N$, $0 \le v_1 < v_2 < v_3 \le N$, $0 < z = 2B_{k-1} - (r - 1) < 3B_{k-1} + 1 < N$; and at the $\mathrm{Final}$ level, $b_2 = 2B_m - r \ge B_m > 0$, $z = 2B_m - (r - 1) \le 2B_m < 3B_m + 1 \le N$. Zero off-by-one or boundary overflow errors.
     - Asymptotic inversion: $|\Pi_m| = \Theta(m^2)$ tokens / $O(m^2 \log m)$ bits $\implies \sup_{|\Pi| \le n} \mathrm{ucl}(\Pi, \mathcal{LO}) \ge \mathrm{tow}(\Omega(\sqrt{n}))$ (tokens) and $\mathrm{tow}(\Omega(\sqrt{n / \log n}))$ (bits), strictly exceeding $\exp_k(\mathrm{poly}(n))$ for every fixed $k \ge 1$.

6. **Section 4 Remark & Scope / Non-Claims:**
   - The resettable $2$-counter transition operator ($b_2 + (2B+1) \le 3B+1 \iff b_2 \le B \iff r_2 = B$, closing in $(B+1)^2 - 1$ rounds) is algebraically sound and properly scoped as an operator-level remark independent of Theorem 1.
   - Scope & Non-Claims are accurate and candid (unbounded arity $4m+4$, fixed-arity open, Tower $F_3$ vs Ackermannian $F_\omega$ gap open, Theorem 7.11 on $\mathcal{DLO}$ unaffected, not Lean-formalized / not externally peer-reviewed).

7. **Minor non-blocking cosmetic notes (zero mathematical impact):**
   - In `PROOF.md` §3 Theorem 1 part 2 (line 172), the inner induction writes *"we have $(\bar{g}^*_k, u_1, u_3, v_1, v_3) \in P_k^{\mathrm{par}, \mathcal{A}_N}_{T_{k-1}+1+r}$ with $(a_1, a_2, b_1, b_2)$ set to $(0, 3B_{k-1} + 1, 0, 2B_{k-1} - r)$"*. Writing $(\bar{g}^*_{k-1}, 0, 3B_{k-1} + 1, 0, 2B_{k-1} - r, u_1, u_3, v_1, v_3)$ directly would avoid overloading $\bar{g}^*_k$ (whose last component is $B_{k-1}$), though the immediate qualifying clause leaves zero mathematical ambiguity.
   - In `verify.py` line 305, `uv_init = list(P0)` reuses `P0` for the `(u, v)` `<`-gadgets of Base rules 1 and 2 of `P_1`; this is exact for all rounds $S \ge 2$ (and vacuous at $S = 1$ since `P0` is empty at round $1$), confirmed tuple-for-tuple against our independent clean-room evaluators below.

---

## 3. Target `verify.py` Execution (Verbatim Output)

Command:
```sh
.venv/bin/python -B -W error -u targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/verify.py
```
Exit code: `0`. Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=5039 imports=['ast', 'sys'] bad=[]
SYNTAX_AND_INDEPENDENCE_OK summary=[(1, 7, 8, 14, 146), (2, 10, 12, 18, 286), (3, 13, 16, 22, 466), (4, 16, 20, 26, 686), (5, 19, 24, 30, 946)]
STEPPER_CLOSED_FORM_OK checked=[(1, 1), (2, 2), (4, 4), (8, 8), (16, 16), (32, 32), (64, 64)]
LITERAL_GROUND_PI1_OK N=7 witness_first=6 closure=6 |P0|=735 |P1|=456330 |Fin|=407274
FULL_SIMULTANEOUS_PARETO_OK results=[(1, 2, 6, 6, 4), (2, 4, 11, 11, 12), (3, 16, 28, 28, 50)]
RESETTABLE_2COUNTER_OK checked=[(1, 3), (2, 8), (3, 15), (4, 24), (5, 35)]
ALL_CHECKS_PASSED
```

---

## 4. Independent Zero-Shared-Code Clean-Room Adversarial Checks (Verbatim Output)

Two standalone zero-shared-code scripts were written in `/tmp/` directly from `PROOF.md` and Grohe & Schwandtner (2009), executed under `.venv/bin/python -B -W error -u`, and deleted afterwards. They independently verified:
1. **External AST audit of `verify.py`:** confirmed imports `['ast', 'sys']`, binary ops `['Add', 'Mult', 'Sub']`, augassign ops `[]`, zero float/complex constants.
2. **Independent syntactic audit of $\Pi_m$ ($m = 1..8$):** verified safety, arities, variable disjointness, $3m+4$ rules, $4m+10$ max rule vars, and exact $20m^2+80m+46$ variable occurrences.
3. **Full 4D Lemma 3 check ($Q_r$, $B = 1..6$) & 2D $\widehat{Q}_r$ ($B = 1..12$):** directly checked ALL 4 parts of Lemma 3 (not just the 1D $f_r(t)$ projection) at every round $r = 0..B+2$, including the doubling invariant $\mathrm{Front}(2^s)$ for all $0 \le s \le B$ and persistence of the terminal slice $\mathrm{Front}(2^B)$ past round $B$.
4. **Trivial $m = 0$ ground check ($\Pi_0$ on $\mathcal{A}_3, \mathcal{A}_4, \mathcal{A}_5$) + exact BFS sequential closure $\mathrm{cl}(\Pi_0, \mathcal{A}_N)$:** verified Lemma 1 ($\mathrm{cl} > \mathrm{cl}_{\mathrm{par}}$) and sharpness of $N = 3B_0 + 1 = 4$.
5. **Literal ground $\Pi_1$ on $\mathcal{A}_6, \mathcal{A}_7, \mathcal{A}_8$ + aliased-tuple adversarial check:** confirmed sharpness of $N = 3B_1 + 1 = 7$ ($\mathcal{A}_6$ closes at round `4` without witness; $\mathcal{A}_7$ and $\mathcal{A}_8$ first reach `(0, 4, 0, 1, 0, 7, 0, 2)` at round `6` and close at round `6`), verified every one of the `1,965,475` aliased ground `Final` tuples on $\mathcal{A}_7$ across all rounds against Lemma 2's $(\mathbb{Z}, <)$-gap bound with zero shortcuts, and matched `verify.py`'s exact relation cardinalities on $\mathcal{A}_7$.
6. **Generic syntax-driven backtracking Datalog evaluator (zero domain knowledge):** evaluated the raw syntactic rules of $\Pi_1$ on $\mathcal{A}_4$ directly from Grohe & Schwandtner §2.1 and matched the indexed ground evaluator tuple-for-tuple (`cl=4, |P0|=84, |P1|=5100, |Fin|=3880`).
7. **Per-level Theorem 1 invariants **(A$_k$)** and **(B$_k$)** on $(\mathbb{Z}, <)$ for $m = 1, 2, 3$:** verified both invariants at every level $k = 0..m$ and every round $S$ through total closure (`6`, `11`, `28`).

Verbatim stdout (Script 1):
```text
EXT_AST_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] floats=[]
INDEP_SYNTAX_OK m=1..8 rows=[(1, 7, 14, 146), (2, 10, 18, 286), (3, 13, 22, 466), (4, 16, 26, 686), (5, 19, 30, 946), (6, 22, 34, 1246), (7, 25, 38, 1586), (8, 28, 42, 1966)]
LEMMA3_FULL_4D_OK checked_4d=[(1, 5), (2, 13), (3, 30), (4, 50), (5, 100), (6, 168)]
LEMMA3_2D_QHAT_OK checked_2d=[(1, 1), (2, 2), (3, 3), (4, 4), (5, 5), (6, 6), (7, 7), (8, 8), (9, 9), (10, 10), (11, 11), (12, 12)]
PI0_GROUND N=3 par_cl=2 seq_cl=3 wit_first=None |P0|=27 |Fin|=18
PI0_GROUND N=4 par_cl=3 seq_cl=4 wit_first=3 |P0|=84 |Fin|=64
PI0_GROUND N=5 par_cl=3 seq_cl=4 wit_first=3 |P0|=200 |Fin|=165
PI1_GROUND N=6 cl=4 wit_first=None |P0|=405 |P1|=133335 |Fin|=115101 aliased_fin_checks=329427
PI1_GROUND N=7 cl=6 wit_first=6 |P0|=735 |P1|=456330 |Fin|=407274 aliased_fin_checks=1965475
THM1_AK_BK_INVARIANTS_OK summary=[(1, [1, 3, 6], 6), (2, [1, 3, 6, 11], 11), (3, [1, 3, 6, 11, 28], 28)]
CLEANROOM_AUDIT3_ALL_PASS
```

Verbatim stdout (Script 2 — generic AST evaluator & $\mathcal{A}_8$):
```text
GENERIC_AST_EVAL_PI1 N=4 cl=4 |P0|=84 |P1|=5100 |Fin|=3880
GENERIC_VS_INDEXED_N4_EXACT_MATCH=OK cl=4
PI1_GROUND N=8 cl=6 wit_first=6 |P0|=1232 |P1|=1319976 |Fin|=1206504
SUPP_CLEANROOM_ALL_PASS
```

---

## 5. Final Verdict

**`PASS`** — The construction $\Pi_m$, Lemmas 1–3, Theorem 1, `TARGET.md`, and `verify.py` are mathematically airtight, 100% faithful to Grohe & Schwandtner (*LMCS* **5**(1:4), 2009), and cleanly refute the singly-exponential uniform closure ordinal conjecture for general Datalog over $\mathcal{LO}$ via a strictly non-elementary tower lower bound.
