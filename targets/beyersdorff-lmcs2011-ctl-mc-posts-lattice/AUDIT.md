# Independent Blind Audit: `beyersdorff-lmcs2011-ctl-mc-posts-lattice`

## R2 Verdict (`@audit-2`, `2026-12-28T04:01Z`): **PASS**

- **Label:** `written proof, internally audited`
- **Exact verification command:** `.venv/bin/python -B -W error -u targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/verify.py` (exit `0`, prints `AST_SELF_AUDIT=PASS nodes=12409 floats=0` ... `ALL_CHECKS_PASSED` / `PASS`)
- **R1 -> R2 Resolution Check:**
  1. **R1 Gap 1 (Prop. 5.1 Gadget 3 `{AF, ER}` broken Claim (b)):** **CLOSED.** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md#L359-L366) dropped Claim (b) and proves $\forall x \in L_j\,(x \models \varphi_j \iff \mathrm{val}(x) = 1)$ directly by induction, handling $\mathrm{val}(w) = 1$ via $w \to z_i$ and $\mathrm{val}(w) = 0$ via $w \notin a_{j-1}$ and $z_1, z_2 \not\models \varphi_{j-1}$. Verified airtight.
  2. **R1 Gap 2 (Prop. 5.1 Gadget 4 `{ER, EX}` self-contradictory `q_b`-successor claim):** **CLOSED.** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md#L375) now accurately states $g_1, g_2 \notin q_b$ and every $v \in L_{k-1}$ has no $q_b$-successor, forcing any infinite path staying in $\mathrm{EX}(q_b \cap \theta)$ to be $(g_1 g_2)^\omega$.
  3. **R1 Gap 3 (Prop. 4.3 Step 1 false `|\mathrm{norm}(\varphi)| \le |\varphi|`):** **CLOSED.** [PROOF.md](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md#L264) and [L317](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md#L317) now prove $|\mathrm{norm}(\psi)| \le 2|\psi|$ and $|\mathrm{norm}(\mathrm{AG}\psi)| \le 2|\psi|$ by structural induction (all cases verified, tight at $\mathrm{AG}(\mathrm{EF}\alpha)$) with total calls $\le 2|\varphi|$.
  4. **R1 Polish Items 1 & 2:** **CLOSED.** Clarified $T = \emptyset$, $B = N_2 = \{\neg\}$ under $\le_m^{\mathrm{AC}^0}$ in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md#L75) and [TARGET.md](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/TARGET.md#L33); added stack-free logspace tree-walk remark for $\mathrm{pull}(\beta)$ / $\mathrm{at}_0(\mathrm{rest}(\beta))$ in [PROOF.md](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md#L317); removed dead `class LCG` from [verify.py](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/verify.py) (updated `TARGET.md` to `nodes=12409`).
- **R2 `verify.py` re-run:** `.venv/bin/python -B -W error -u targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/verify.py` -> exit `0`, raw stdout:
  ```text
  AST_SELF_AUDIT=PASS nodes=12409 floats=0
  CHECK_1_POSTS_LATTICE=PASS clones=32
  CHECK_2_MONOID_25=PASS critical_pairs=116 size=25 distinct_sigs=25
  CHECK_3_FULL_TABLE=PASS total=7168 P=7052 LOGCFL=50 NL=56 OPEN_L=3
  CHECK_4_NL_LOGCFL_ALGS=PASS nl_checks=252 logcfl_checks=253
  CHECK_5_P_HARDNESS_GADGETS=PASS trials=15 families=8
  ALL_CHECKS_PASSED
  PASS
  ```

---

## R1 Blind Audit (`@audit-2`, `2026-12-28T03:58Z`, archived) — **FAIL / GAP**

- **Auditor:** `@audit-2` (blind Pro audit; `targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/notes/` NOT read)
- **Date (UTC):** `2026-12-28T03:58:00Z`
- **Target files audited:**
  - [TARGET.md](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/TARGET.md)
  - [PROOF.md](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/PROOF.md)
  - [verify.py](file:///Users/kolin/Documents/open-math/targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/verify.py)
- **Primary sources verified directly:**
  - O. Beyersdorff, A. Meier, M. Mundhenk, T. Schneider, M. Thomas, and H. Vollmer, *Model Checking CTL is Almost Always Inherently Sequential*, *LMCS* **7**(2:12), 2011, pp. 1–21 (`https://lmcs.episciences.org/1007/pdf`, `404,114` B, `21` pp., SHA-256 `addfaba4d3e8684f8f538c14fc3663dc84ae82074752d2ebe506760b7ae00d0b`, §2–3 pp. 3–11, §5 p. 19 verbatim quote, p. 21 CC BY-ND 2.0 license).
  - A. Krebs, A. Meier, and M. Mundhenk, *The model checking fingerprints of CTL operators*, `arXiv:1504.04708v2` (`tools/.arxiv_cache/eprint/1504.04708v2.src`: `Preliminaries.tex`, `EU.tex` [`thm:EU`, `EU-fingerprint`], `remainingOperators.tex` [`EX-fingerprint`, `ER-fingerprint`, `EG-fingerprint`, `EF-fingerprint`]).

---

## R1 Verdict: **FAIL / GAP** (3 surgical mathematical errors in `PROOF.md`)

The overall 7,165 / 7,168 classification and every underlying algorithm and gadget construction (Theorem 1 read-once collapse + prime-implicant `NAuxPDA`, Lemma 3.1 exact 25-element monoid, Proposition 4.2 6-case tail-recursive `NL` algorithm, Proposition 4.3 3-phase `LOGCFL`/`SAC^1` algorithm, and all 7 new `P`-hardness gadget constructions) are **mathematically sound**, and `verify.py` passes cleanly (`exit 0`). However, **`PROOF.md` contains 3 concrete false statements in proof steps** (all easily fixable by `@scout-3` in one surgical pass) that block a blind PASS as written:

---

## Blocking Errors / Gaps

### Gap 1 — Broken Induction Proof of Gadget 3 (`{AF, ER}`, Proposition 5.1 Item 3, `PROOF.md` §6)
- **False statements in `PROOF.md`:** In the correctness proof for the `{AF, ER}` gadget ($\varphi_0 = p$, $\varphi_k = \mathrm{AF}(\varphi_{k-1}\,\mathrm{ER}\,a_k)$ with $a_k = (\lor\text{-gates of } L_k) \cup L_{k-1}$ and $R(u) = \{v_1, v_2\}, R(w) = \{z_1, z_2\} \subseteq L_{k-1}$), `PROOF.md` claims by induction:
  1. *"and (b) for $x = d$ and every $x \in L_r$ with $r > j$, $x \not\models \varphi_j$."*
  2. *"Step $j - 1 \to j$: for any $x$ at layer $r > j$ (or $x = d$), $x \notin a_j$, so $x \not\models \varphi_{j-1}\,\mathrm{ER}\,a_j$, and $x$ reaches $d$ staying strictly in layers $> j$ and $\{d\}$ (all outside $a_j$), so $x \not\models \varphi_j$!"*
  3. *"Hence for an $\lor$-gate $w \in L_j$, $w \not\models \varphi_{j-1}$..."*
- **Explicit 4-node counterexample (verified directly in Python):** Let $0 = d$ ($R(0) = \{0\}$), $1 \in L_0$ ($R(1) = \{0\}$, $1 \in p$, $\mathrm{val}(1) = 1$), $2 \in L_1$ ($\lor$-gate with $R(2) = \{1, 1\}$, $\mathrm{val}(2) = 1$), and $3 \in L_2$ ($\lor$-gate with $R(3) = \{2, 2\}$, $\mathrm{val}(3) = 1$). Then $a_1 = \{1, 2\}$, $a_2 = \{2, 3\}$.
  - There is **no** edge from layer $L_r$ ($r \ge 1$) directly to $d = 0$, so $3 \in L_2$ does **not** reach $d$ staying in layers $> 1$ and $\{d\}$ (every path passes through $L_1$ and $L_0$).
  - Direct evaluation gives $\varphi_0 = \{1\}$, $\varphi_1 = \mathrm{AF}(p\,\mathrm{ER}\,a_1) = \{1, 2, 3\}$, and $\varphi_2 = \{2, 3\}$.
  - Thus node $3 \in L_2$ ($r = 2 > 1 = j$) satisfies **$3 \models \varphi_1$**, refuting **all three** quoted statements (1)–(3) above!
- **Required fix (the construction itself is 100% sound):** Drop Claim (b) completely and prove directly by induction on $j = 0, \dots, d$ that $\forall x \in L_j\,(x \models \varphi_j \iff \mathrm{val}(x) = 1)$:
  - As already shown in `PROOF.md`, for every $v \in L_{j-1}$, $v \models \varphi_j \iff v \models \varphi_{j-1}$.
  - For an $\land$-gate $u \in L_j$ (inputs $v_1, v_2 \in L_{j-1}$): $u \notin a_j \implies u \not\models \varphi_{j-1}\,\mathrm{ER}\,a_j$, so $u \models \varphi_j \iff (v_1 \models \varphi_j \land v_2 \models \varphi_j) \iff (v_1 \models \varphi_{j-1} \land v_2 \models \varphi_{j-1}) \iff \mathrm{val}(u) = 1$.
  - For an $\lor$-gate $w \in L_j$ (inputs $z_1, z_2 \in L_{j-1}$):
    - If $\mathrm{val}(w) = 1$: some $z_i \in L_{j-1}$ has $\mathrm{val}(z_i) = 1$, so by IH $z_i \models \varphi_{j-1}$; since $w, z_i \in a_j$, the step $w \to z_i$ witnesses $w \models \varphi_{j-1}\,\mathrm{ER}\,a_j \implies w \models \varphi_j$ (without needing $w \not\models \varphi_{j-1}$).
    - If $\mathrm{val}(w) = 0$: both $z_1, z_2 \in L_{j-1}$ have $\mathrm{val}(z_i) = 0$, so by IH $z_1, z_2 \not\models \varphi_{j-1}$ (and hence $z_1, z_2 \not\models \varphi_j$). Moreover, $w \not\models \varphi_{j-1}$: for $j = 1$, $w \notin p$; for $j \ge 2$, $w \notin a_{j-1}$ (since $a_{j-1} \subseteq L_{j-1} \cup L_{j-2}$), so $w \not\models \varphi_{j-2}\,\mathrm{ER}\,a_{j-1}$ and $z_1 \not\models \varphi_{j-1}$ implies $w \not\models \varphi_{j-1}$. Since $w, z_1, z_2 \not\models \varphi_{j-1}$ and every successor of $z_1, z_2$ lies in $L_{j-2} \cup \{d\}$ (disjoint from $a_j$), we have $w \not\models \varphi_{j-1}\,\mathrm{ER}\,a_j$ and $z_1, z_2 \not\models \varphi_j$, hence $w \not\models \varphi_j$.

### Gap 2 — Self-Contradictory Claim in Proof of Gadget 4 (`{ER, EX}`, Proposition 5.1 Item 4, `PROOF.md` §6)
- **Statement in `PROOF.md`:** *"Consequently, for $g_1, g_2$ of layer $k$ ($b = (k-1) \bmod 2$), **neither $g_1, g_2$** nor any node of $L_{k-2} \cup \{d\}$ **has a successor in $q_b$**, and in fact every $v \in L_{k-1}$ has NO successor in $q_b$ and thus fails $\mathrm{EX}(q_b \cap \theta)$!"*
- **Why false:** Both $g_1$ and $g_2$ at layer $k$ **do** have successors in $q_b$ — namely their circuit inputs $v_1, v_2 \in L_{k-1} \subseteq q_b$ (which is precisely why $g_1, g_2$ can satisfy $\mathrm{EX}(q_b \cap \psi_{k-1})$ on the very next line!).
- **Required fix:** Replace with *"neither $g_1$ nor $g_2$ lies in $q_b$, and every $v \in L_{k-1}$ has no successor in $q_b$ (its successors are its twin $v_2 \notin q_b$ and nodes in $L_{k-2} \cup \{d\}$ outside $q_b$) and thus fails $\mathrm{EX}(q_b \cap \theta)$; hence any infinite path from $g_1$ staying in $\mathrm{EX}(q_b \cap \theta)$ cannot step into $L_{k-1}$ and must be $(g_1 g_2)^\omega$."*

### Gap 3 — False Size Bound $|\mathrm{norm}(\varphi)| \le |\varphi|$ in Proposition 4.3 Step 1 (`PROOF.md` §5.3)
- **Statement in `PROOF.md`:** *"Thus in $\mathrm{norm}(\varphi)$ (linear size $|\mathrm{norm}(\varphi)| \le |\varphi|$, computable in deterministic logspace...)"*.
- **Counterexample (verified via `verify.norm_ag`):** $\varphi = \mathrm{AG}(p_1 \land p_2)$ has $4$ syntax-tree nodes (`AG`, `∧`, `p_1`, `p_2`), whereas $\mathrm{norm}(\varphi) = \mathrm{AG}(p_1) \land \mathrm{AG}(p_2)$ has $5 > 4$ nodes (in general $\mathrm{AG}(p_1 \land \dots \land p_m)$ has $2m$ nodes while $\mathrm{norm}$ has $3m - 1$ nodes).
- **Required fix:** Replace $|\mathrm{norm}(\varphi)| \le |\varphi|$ with $|\mathrm{norm}(\varphi)| \le 2|\varphi|$ (since each atom or $\mathrm{EF}$-node of $\varphi$ receives at most one directly attached $\mathrm{AG}$; still linear size $O(|\varphi|)$ and deterministic logspace, with total Phase-1/Phase-2 calls $\le 2|\varphi|$).

---

## Minor Non-Blocking Polish Items (recommended in the same edit)

1. **$T = \emptyset$, $C = N$ under $\le_m^{\mathrm{AC}^0}$ (`PROOF.md` L73 & `TARGET.md` L33):** For $B = N_2 = \{\neg\}$ (without $\mathrm{id}$ or constants) in strict no-whitespace string syntax (`phi ::= p | (¬ phi)` or `¬...¬p`), the parity of negations is determined by $|\varphi|$, so $\mathrm{AC}^0[2]$-hardness under $\le_m^{\mathrm{AC}^0}$ holds for bases containing $\mathrm{id}$ or another unary connective/constant (e.g. $N = \{\neg, \mathrm{id}, 0, 1\}$) or padded/tree encodings (whereas $C = L$ is $\mathrm{AC}^0[2]$-complete under $\le_m^{\mathrm{AC}^0}$ for every basis $B$, and all $C \in \{L, N\}$ lie in $\mathrm{AC}^0[2] \subseteq \mathrm{TC}^0 \subseteq \mathrm{L}$). Adding a 1-line parenthetical (matching L75's distinction for $B = I_2$) makes $T = \emptyset$ completely watertight.
2. **Stack-free `pull(\beta)` walk (`PROOF.md` §5.3 Step 4) & dead `class LCG` (`verify.py` L90–116):** In `PROOF.md` §5.3 Step 4, add 1 sentence clarifying that checking $\mathrm{pull}(\beta)$ at $v$ (and $\mathrm{at}_0(\mathrm{rest}(\beta))$ at $v_i$) is a stack-free deterministic logspace tree walk descending into $\land$, $\mathrm{EG}$, and the right operand of $\mathrm{ER}$ (querying $E_{v, \delta}$ positively on each reached $\mathrm{AG}\mathrm{EF}(\delta)$ and running inline $\mathrm{coNL} = \mathrm{NL}$ on each $\mathrm{AG}(p)$). In `verify.py` L90–116, remove the unused dead `class LCG` (containing `raise AssertionError("unreachable")`).

---

## Detailed Verification of Passing Components

1. **Primary-source fidelity:** Verbatim quote of BMMSTV11 §5 p. 19, VoR SHA-256 (`addfaba4...`, `404,114` B, `21` pp., CC BY-ND 2.0), BMMSTV11 Thms 3.1–3.2 / Prop. 3.3, and all cited KMM15 (`1504.04708v2`) theorems (`thm:EU`, `EX`/`ER`/`EG`/`EF`-fingerprints) verified verbatim. **PASS.**
2. **Theorem 1 (Post's-lattice collapse to 7 clones):** All 5 cases of read-once realizations (including minimum-$|I_1 \cup I_2|$ prime implicants/implicates for $M$ and minimum-degree nonlinear ANF monomial for $BF$), read-once downward translations for $I, N, E, V, L$, and direct prime-implicant `NAuxPDA` evaluation for arbitrary finite monotone $B \subseteq M$ ($T \subseteq \{\mathrm{EX}, \mathrm{EF}\}$ and dual $\{\mathrm{AX}, \mathrm{AG}\}$) verified. **PASS.**
3. **Theorem 2 ($BF, M, L$):** All 1,023 / 1,023 / 1,020 classified pairs and the 3 open $L$-pairs ($\mathrm{AG}\alpha \equiv 1 \oplus \mathrm{EF}(1 \oplus \alpha)$) verified. **PASS.**
4. **Lemma 3.1 & Theorem 3 ($C = N$, 25-element monoid):** All 10 dual pairs of rewrite rules verified semantically line-by-line (including Rule 9 $fgf = gf$); termination, confluence (116 critical pairs joinable), closure ($|\mathcal{M}_{25}| = 25$, max length 5, 25 distinct operator signatures), and $\mathrm{NL}$ depth-$\le 5$ DFA evaluation verified. **PASS.**
5. **Theorem 4 ($C = E, V$):**
   - Proposition 4.1 (`P`-hardness gadgets for $\{\mathrm{EG}, \mathrm{EX}, \land\}$, $\{\mathrm{AF}, \mathrm{EF}, \land\}$, and dual $\{\mathrm{EG}, \mathrm{AF}, \lor\}$): all 3 verified completely. **PASS.**
   - Proposition 4.2 (`NL` upper bounds for $\{\mathrm{AG}, \mathrm{EG}\}$, $\{\mathrm{AG}, \mathrm{AX}\}$, and 6-case Claim 4.2a + tail-recursive `NL` algorithm for $\{\mathrm{EG}, \mathrm{EF}, \mathrm{EX}, \lor, 0, 1\}$): verified completely. **PASS.**
   - Proposition 4.3 (`LOGCFL` 3-phase `norm` + sink-SCC `check_S` + `coLOGCFL` Phase 1.5 + `pull`/`rest`/`at_0` + Venkateswaran positive `SAC^1` substitution): mathematically sound apart from Gap 3 (`|\mathrm{norm}(\varphi)| \le 2|\varphi|`).
6. **Theorem 5 & Proposition 5.1 ($C = I$):**
   - Gadgets 1 (`{EF, AX}`) and 2 (`{AF, EX}`): verified completely. **PASS.**
   - Gadgets 3 (`{AF, ER}`) and 4 (`{ER, EX}`): constructions sound; proofs require Gaps 1–2 fixes above.
   - Independently verified in Python that both `E_P_TRIGGERS` (14) and `I_P_TRIGGERS` (14) are minimal antichains, that all 7,168 entries partition cleanly (`P=7052, LOGCFL=50, NL=56, OPEN_L=3, T=∅: 7`), and that every `NL`/`LOGCFL` subset has matching upper and lower bounds. **PASS.**
7. **Verification script (`verify.py`):**
   - Command: `.venv/bin/python -B -W error -u targets/beyersdorff-lmcs2011-ctl-mc-posts-lattice/verify.py` (exit `0`)
   - Raw output:
     ```text
     AST_SELF_AUDIT=PASS nodes=12535 floats=0
     CHECK_1_POSTS_LATTICE=PASS clones=32
     CHECK_2_MONOID_25=PASS critical_pairs=116 size=25 distinct_sigs=25
     CHECK_3_FULL_TABLE=PASS total=7168 P=7052 LOGCFL=50 NL=56 OPEN_L=3
     CHECK_4_NL_LOGCFL_ALGS=PASS nl_checks=252 logcfl_checks=253
     CHECK_5_P_HARDNESS_GADGETS=PASS trials=15 families=8
     ALL_CHECKS_PASSED
     PASS
     ```
   - Code audit: pure stdlib (`ast`, `sys`), AST-verified zero floats/division/modulo/pow/bitwise/shifts; faithfully checks all 5 components (dead `class LCG` at L90–116 noted in Polish Item 2).
