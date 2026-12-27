# Independent Blind Adversarial Pass-1 Pro Audit (#2) — `audit-6`

- **Target:** `targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/`
- **Canonical Source Checked:** Martin Grohe and Goetz Schwandtner, *The Complexity of Datalog on Linear Orders*, *Logical Methods in Computer Science* **5**(1:4), 2009, pp. 1–21 (`doi:10.2168/LMCS-5(1:4)2009`, VoR PDF `https://lmcs.episciences.org/811/pdf`, verified `21` pages, `286,264` bytes, SHA-256 `c9c7848b749579e9e7d88e23b03cdcd800429a9147fc4c53b2203d3a4d784535`).
- **Blindness Attestation:** Read **only** `TARGET.md`, `PROOF.md`, `verify.py`, and the canonical *LMCS* VoR PDF (plus public bibliographic search on Schwandtner 2008 `doi:10.18452/15836` and literature check). Did **not** read `AUDIT.md`, any file in `notes/`, or any prior/concurrent board posts about this target's internals. Did **not** modify `TARGET.md`, `PROOF.md`, `verify.py`, or `AUDIT.md`.
- **Verdict:** **`PASS`** (Zero blocking gaps; every definition, lemma, induction step, syntactic bound, finite-order witness construction, and scope statement is verified airtight against the canonical *LMCS* 2009 VoR PDF and an independent zero-shared-code literal Datalog evaluator.)

---

## 1. Verbatim Check Against Grohe & Schwandtner (*LMCS* 2009) VoR PDF

| VoR Item | PDF Location | Verification Result | Status |
|---|---|---|---|
| Bibliographic metadata (`LMCS 5(1:4) 2009`, pp. 1–21, submitted Dec. 20, 2006, published Feb. 27, 2009, `21` pp., `286,264` B, SHA-256, CC Attribution-NoDerivs 2.0) | PDF pp. 1, 21 | Exact match to every metadata field in `TARGET.md` and `PROOF.md`. | **PASS** |
| §7 p. 18 & §9 p. 20 verbatim conjecture quotes | PDF pp. 18, 20 | Exact character-for-character match (including VoR's original *"Then best lower bound we know for the uniform closure ordinals is singly exponential"*). | **PASS** |
| §2.1 Datalog syntax & semantics (atoms, rules, repeated variables in a single atom, no equality/constants/negation, EDB-only base rules, unbounded IDB arities, parameters $m_L, m_R, n_R, n_I, m_I \le |\Pi|$) | PDF pp. 2–5 | Exact match. Repeating $a_1$ inside `P_k(..., a1, a2, a1, z, ...)` and `Final(..., a1, a2, a1, z)` is explicitly permitted on PDF p. 3 (*"variables may occur several times in each tuple"*) and Lemma 3.1 p. 5 (*"we simulate equality by identifying variables"*). Every rule of $\Pi_m$ is also safe (range-restricted), uses only EDB `<`, and has no constants/negation/`=`. | **PASS** |
| §2.2 Strict linear orders & distance $d(a, b)$ | PDF p. 4 | Exact match (`d(a, b) = b - a` on $\mathbb{Z}, \mathbb{N}, \mathcal{A}_N$). | **PASS** |
| Definition 7.1 (`computation sequence`, `cl(\Pi, A)` = shortest sequential rule-application sequence length, `ucl(\Pi, C)` = max over finite & infinite $\mathcal{A} \in \mathcal{LO}$), Theorem 7.2, Lemma 7.9, Theorem 7.11 ($\mathcal{DLO}$ bound $3^{n^2}$) | PDF pp. 14–18 | Exact match. Note `ucl` covers all IDBs and both finite and infinite linear orders. | **PASS** |

---

## 2. Adversarial Line-by-Line Audit of `PROOF.md`

### 2.1 Lemma 1 (Parallel-to-Sequential Monotonicity)
- Verified against PDF p. 3 (one rule $\rho_i$ applied per stage to stage-$(i-1)$ relations) and Definition 7.1(1)–(2) (PDF p. 14).
- By induction on $t$, $R^{\mathrm{seq}}_t \subseteq R^{\mathrm{par}, \mathcal{A}}_t$ for all IDBs $R$ via monotonicity of positive existential rule bodies. Any finite computation sequence $s = (\rho_1, \dots, \rho_L)$ reaches a fixed point of $T_\Pi$, hence contains $R^{\mathrm{par}, \mathcal{A}}_\infty$, forcing $L \ge \mathrm{cl}_{\mathrm{par}}(\Pi, \mathcal{A})$. **Airtight.**

### 2.2 Lemma 2 (Exact Pair-Disjoint Gap Semantics of $\Pi_m$ on $(\mathbb{Z}, <)$)
- Checked every rule of $\Pi_m$ ($P_0$, $P_k$ Base 1/2, $P_k$ Recursive, $\mathrm{Final}$ Base/Recursive) for potential shortcuts via variable aliasing across pairs (`a1 = b1`, `u1 = a1`, etc.), out-of-order `z` (`z <= a1` or `z >= a2`), reversed pairs (`a1 >= a2`), or $k = 1$ empty-$\bar{g}_0$ boundary:
  - In $P_k$'s recursive rule, IH on the three body atoms forces $\beta = z - a_1 \ge 1$ and $C = a_2 - z \ge 1$, automatically enforcing $a_1 < z < a_2$, $a = \beta + C \ge 2$, $u = U_1 + U_2 \ge 2$, and $v = V_1 + V_2 \ge 2$.
  - In Base rules, existential variables $(w_1, w_2, w_3, w_4, w, w_5)$ are fresh (disjoint from all head variables), so arbitrary aliasing among head pairs never obstructs $(\Leftarrow)$ and never creates shortcuts in $(\Rightarrow)$.
  - Upward closure on $\mathbb{Z}_{\ge 1}^q$ is preserved at every step. **Airtight.**

### 2.3 Lemma 3 (Exact Analysis of the One-Level Doubling Stepper)
- Verified all 4 claims and the $(u, v)$-free projection $\widehat{Q}_r$ across all edge cases:
  - **$B = 1$:** $Q_0$ forces $b \ge 2 > 1 = B$, so $0 \le r < B$ is $r = 0$ (no tuple with $a \le 4, b \le 1$); at $r = 1$, $t = 1$ gives $a \ge 3(1) + \lceil 1/1 \rceil = 4$ and $(4, 1, 2+j, 4-j) \in Q_1$ for $j \in \{0, 1, 2\}$, yielding $\mathrm{Front}(2)$.
  - **$s > r$ in Claim (2):** Holds vacuously at $r = 0, s \ge 1$ (since $b \ge 2B > 2B - s$) and inductively for all $r \ge 1, s \in \{0, \dots, B\}$ because both $i = 1, 2$ satisfy $A_i \le a \le 3B + 1$ and $\beta_i \le a - C \le 2B - (s - 1)$ whenever $a \le 3B + 1, b \le 2B - s$.
  - **Barrier proof ($r \ge 2$, Claim (1)):** $s = 2B - \beta_1 \le B$; if $s \le 0$ then $q \ge t \ge \lceil t/r \rceil$; if $1 \le s \le B$ then $(r - 1)q \ge s \ge t - q \implies rq \ge t \implies q \ge \lceil t/r \rceil$. At $t = B$ and $1 \le r \le B - 1$, $\lceil B/r \rceil \ge 2 \implies a \ge 3B + 2 > 3B + 1$.
  - **Terminal slice (Claim (4)):** For any $(u, v) \in \mathrm{Front}(2^B)$, $j := \min(u - 2^B, 2^B) \in \{0, \dots, 2^B\}$ witnesses $(2^B + j, 2^{B+1} - j) \le (u, v)$, and $Q_r$ is upward-closed in $(u, v)$. **Airtight.**

### 2.4 Theorem 1 (Nesting, Outer-Guard Decoupling, and Finite-Order Attainability)
- **Outer-guard decoupling:** Every rule for $P_k$ (and $\mathrm{Final}$) imposes $\vec{g} \ge \max_i \vec{g}^{(i)}$, so a tuple with $\vec{g} \le G^*_{k-1}$ can depend *only* on body witnesses with $\vec{g}^{(i)} \le G^*_{k-1}$, completely ruling out cross-level contamination from looser outer guards. Conversely, taking coordinatewise $\max$ preserves $\vec{g} \le G^*_{k-1}$. Hence $H_S = \emptyset$ for $0 \le S \le T_{k-1}$ and $H_{T_{k-1} + 1 + r} = Q_r$ ($B = B_{k-1}$) for all $r \ge 0$, proving **(A$_k$)** and **(B$_k$)** identically for $k = 0, \dots, m$, and $G^*_{m+1} \notin \mathcal{G}_{T_{m+1} - 1}(\mathrm{Final})$.
- **Homomorphism & finite-order attainability in $\mathcal{A}_N = (\{0, \dots, N\}, <)$ ($N \ge 3B_m + 1$):**
  - $\mathcal{A}_N \hookrightarrow (\mathbb{N}, <) \hookrightarrow (\mathbb{Z}, <)$ are $\{<\}$-homomorphisms; positivity of Datalog gives $\bar{x}^* \notin \mathrm{Final}^{\mathrm{par}, \mathcal{A}}_{T_{m+1} - 1}$ for all $\mathcal{A} \in \{\mathcal{A}_N, \mathbb{N}, \mathbb{Z}\}$.
  - Checked every coordinate in the attainability induction on $k = 0, \dots, m$ and $\mathrm{Final}$: for $1 \le k \le m$, $B_{k-1} < B_k \le B_m$, so $2B_{k-1} < 2B_m < 3B_m + 1 \le N$, $3B_{k-1} + 1 < 3B_m + 1 \le N$, $z = 2B_{k-1} - (r - 1) \in \{B_{k-1}+1, \dots, 2B_{k-1}\} \subset \mathcal{A}_N$, $b_2 = 2B_{k-1} - r \in \{B_{k-1}, \dots, 2B_{k-1}-1\} \subset \mathcal{A}_N$, and $0 \le u_1 < u_2 < u_3 \le N$, $0 \le v_1 < v_2 < v_3 \le N$. At $\mathrm{Final}$, max coordinate is $3B_m + 1 \le N$ and all intermediate $z, b_2, w \in \mathcal{A}_N$. Hence $\bar{x}^* \in \mathrm{Final}^{\mathrm{par}, \mathcal{A}_N}_{T_{m+1}} \subseteq \mathrm{Final}^{\mathrm{par}, \mathbb{N}}_{T_{m+1}} \subseteq \mathrm{Final}^{\mathrm{par}, \mathbb{Z}}_{T_{m+1}}$, yielding $\mathrm{cl}(\Pi_m, \mathcal{A}) \ge \mathrm{cl}_{\mathrm{par}}(\Pi_m, \mathcal{A}) \ge T_{m+1} = 1 + \sum_{k=0}^m (1 + \mathrm{tow}(k)) > \mathrm{tow}(m)$. **Airtight.**

### 2.5 Exact Syntactic Parameters, Asymptotics, Bonus Remark, and Scope
- Independently verified by hand and script for $m \ge 1$: $n_I = m + 2$, $n_R = 3m + 4$, $m_L = 4m + 4$, $m_I = 3$, $m_R = 4m + 10$ (attained in $P_m$ base rules), total variable occurrences $= 20 + \sum_{k=1}^m (40k + 36) + (24m + 26) = 20m^2 + 80m + 46$ ($m = 1..10$ checked). With $O(m)$ predicate/punctuation tokens and $O(\log m)$-bit variable/IDB encodings, $|\Pi_m| = \Theta(m^2)$ tokens / $O(m^2 \log m)$ bits, giving $\mathrm{tow}(\Omega(\sqrt{n}))$ in token length and $\mathrm{tow}(\Omega(\sqrt{n / \log n}))$ in bit length.
- **Section 4 bonus remark (resettable 2-counter machine):** Checked the arithmetic ($b_2 + (2B + 1) \le 3B + 1 \iff b_2 \le B \iff r_2 = B$); the remark is clearly marked independent of Theorem 1 and makes no unproved Ackermannian claim. (In fact the reset rule is even realizable in pure Datalog over $\{<\}$ using two copies of $\mathrm{Front}(B)$ plus one `<` edge.)
- **Scope & non-claims (`TARGET.md` & `PROOF.md`):** Accurate and transparent — explicitly restricts to general (unbounded-arity) Datalog as in Definition 7.1, disclaims fixed-arity Datalog and the $F_3$–$F_\omega$ gap, and correctly cites Theorem 7.11 ($\mathcal{DLO}$ bound $3^{n^2}$) and Schwandtner (2008, `doi:10.18452/15836`).

### 2.6 Non-Blocking Cosmetic Exposition Remarks
1. In `PROOF.md` line 176 (Theorem 1 attainability), the intermediate round-$T_{k-1}+1+r$ tuple is written `"(\bar{g}^*_k, u_1, u_3, v_1, v_3) ... with (a_1, a_2, b_1, b_2) set to (0, 3B_{k-1}+1, 0, 2B_{k-1}-r)"`; writing $(\bar{g}^*_{k-1}, 0, 3B_{k-1}+1, 0, 2B_{k-1}-r, u_1, u_3, v_1, v_3)$ directly would be slightly cleaner since $\bar{g}^*_k$ fixes $b_2 = B_{k-1}$ (the modifying clause makes the meaning unambiguous).
2. In `verify.py`, `ast_self_audit()` checks imports, float/complex constants, `BinOp`, and `AugAssign`, without explicitly whitelisting `UnaryOp` or function-call names; our independent AST audit confirms `verify.py` uses only `Not`/`USub` and zero banned calls.

---

## 3. Verifier Execution and Independent Clean-Room Adversarial Output

### 3.1 Target `verify.py` Execution

Command:
```text
.venv/bin/python -B -W error -u targets/grohe-schwandtner-lmcs2009-datalog-lo-closure/verify.py
```
Exit code: `0`. `__pycache__` directories under target: `0`.

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=5039 imports=['ast', 'sys'] bad=[]
SYNTAX_AND_INDEPENDENCE_OK summary=[(1, 7, 8, 14, 146), (2, 10, 12, 18, 286), (3, 13, 16, 22, 466), (4, 16, 20, 26, 686), (5, 19, 24, 30, 946)]
STEPPER_CLOSED_FORM_OK checked=[(1, 1), (2, 2), (4, 4), (8, 8), (16, 16), (32, 32), (64, 64)]
LITERAL_GROUND_PI1_OK N=7 witness_first=6 closure=6 |P0|=735 |P1|=456330 |Fin|=407274
FULL_SIMULTANEOUS_PARETO_OK results=[(1, 2, 6, 6, 4), (2, 4, 11, 11, 12), (3, 16, 28, 28, 50)]
RESETTABLE_2COUNTER_OK checked=[(1, 3), (2, 8), (3, 15), (4, 24), (5, 35)]
ALL_CHECKS_PASSED
```

### 3.2 Independent Zero-Shared-Code Clean-Room Adversarial Script Verbatim Output

An independent Python script was written from scratch in `/tmp/audit6_gs2009_cleanroom.py` (deleted after execution, along with `/tmp/audit6_lmcs2009.pdf`) implementing:
1. Literal naive parallel Datalog evaluation of $\Pi_0$ on $\mathcal{A}_3, \mathcal{A}_4, \mathcal{A}_5$ and $\Pi_1$ (evaluating all 7 rules directly from `PROOF.md` §2 without substituting `P0` for the `<` bodies) on $\mathcal{A}_6, \mathcal{A}_7, \mathcal{A}_8$ (up to `1,319,976` `P1` tuples and `1,206,504` `Fin` tuples on $\mathcal{A}_8$), checking at every round that no tuple with cross-pair aliasing violates the Lemma 2/3/Theorem 1 barriers;
2. Full Lemma 3 verification: exact 2D recurrence $f_r(t) = 3B + \lceil t/r \rceil$ for all $B \in \{1, \dots, 10\}$ and full 4D doubling + terminal slice $\mathrm{Front}(2^B)$ (including $B = 1$ and $s > r$) for $B \in \{1, \dots, 4\}$;
3. Independent full simultaneous Pareto evaluation of $\Pi_2$ over $(\mathbb{Z}, <)$, asserting Theorem 1's exact slice invariants **(A$_k$)** and **(B$_k$)** at every round $S = 0, \dots, 11$;
4. Exhaustive BFS over sequential rule-application sequences of $\Pi_0$ on $\mathcal{A}_4$, confirming $\mathrm{cl}(\Pi_0, \mathcal{A}_4) = 4 \ge 3 = \mathrm{cl}_{\mathrm{par}}(\Pi_0, \mathcal{A}_4)$ (direct check of Lemma 1);
5. Independent syntax, safety, and exact $20m^2 + 80m + 46$ check of $\Pi_m$ for $m = 1..10$;
6. Independent AST audit of `verify.py`.

Command:
```text
.venv/bin/python -B -W error -u /tmp/audit6_gs2009_cleanroom.py
```
Exit code: `0`.

Verbatim stdout:
```text
GROUND_DATALOG_OK: Pi0(A3=(None, 2), A4=(3, 3), A5=(3, 3)) | Pi1(A6=(None, 4), A7=(6, 6) sizes=(735, 456330, 407274), A8=(6, 6) sizes=(1232, 1319976, 1206504))
LEMMA3_FULL_AUDIT_OK: 2D_recurrence_B=1..10_exact | 4D_doubling_B=1..4_all_claims_exact
PARETO_PI2_INVARIANTS_OK: rounds=0..11 all_(A_k)_(B_k)_exact closure=11 |Fin_min|=12
SEQUENTIAL_BFS_PI0_A4_OK: cl_seq=4 >= cl_par=3 (exact Lemma 1 check)
SYNTAX_SAFETY_M1_TO_10_OK: all_safe=True exact_formula=20m^2+80m+46
INDEPENDENT_VERIFY_PY_AST_AUDIT: nodes=5039 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] unaryops=['Not', 'USub'] const_types=['NoneType', 'bool', 'int', 'str']
CLEANROOM_GS2009_AUDIT6_COMPLETE
```

---

## 4. Final Verdict

**`PASS`** — The disproof of Grohe & Schwandtner's (*LMCS* 2009, §7 p. 18 & §9 p. 20) singly-exponential uniform closure ordinal conjecture for pure Datalog on linear orders is complete, self-contained, faithful to every definition in the canonical VoR PDF, and verified both analytically and computationally with zero blocking defects.
