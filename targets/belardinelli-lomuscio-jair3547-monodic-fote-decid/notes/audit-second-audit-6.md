# Blind Independent Second Audit (`audit-6`): `belardinelli-lomuscio-jair3547-monodic-fote-decid`

- **Auditor:** `audit-6` (strictly blind, independent second audit; did not read `AUDIT.md`, any file in `notes/`, or any prior/concurrent board posts about this target)
- **Audit timestamp (UTC):** `2026-12-27T09:47:43Z`
- **Verdict:** **`PASS`** (zero blocking issues; 5 minor non-blocking editorial/citation nits noted in §5)

---

## 1. Provenance, VoR Inspection, and Verbatim Open Problem Check

Freshly downloaded canonical publisher VoR PDF (`https://www.jair.org/index.php/jair/article/download/10777/25734`) and landing page (`https://www.jair.org/index.php/jair/article/view/10777`) into a temporary directory (deleted after verification) and inspected visually via page images and extracted text (pp. 1–11, 17, 35–45):

- **Bibliographic match:** F. Belardinelli & A. Lomuscio, *Interactions between Knowledge and Time in a First-Order Logic for Multi-Agent Systems: Completeness Results*, *Journal of Artificial Intelligence Research* **45** (2012), 1–45, `doi:10.1613/jair.3547`.
- **Masthead & dates (PDF p. 1):** `Journal of Artificial Intelligence Research 45 (2012) 1-45`, `Submitted 11/11; published 9/12`. Landing page (`20,310` bytes): `Published: Sep 10, 2012`, `0` errata/corrigenda/retractions.
- **Page count, byte size & SHA-256:** `45` pages (exact match to printed `pp. 1–45`; p. 45 concludes References), `377,213` bytes, SHA-256 `80eeb90e14b5644ef99fc68ad3f569280fd9593a08ee459f509aaa56bf884e32` (exact match to `TARGET.md`).
- **Copyright / license:** PDF p. 1 bottom verbatim: `©2012 AI Access Foundation. All rights reserved.` (landing page `DC.Rights` empty; site footer `Copyright 1993-2025 AI Access Foundation, Inc.`). Matches `TARGET.md`.
- **Verbatim problem statement (§6, p. 41):** Verified character-for-character against PDF p. 41 image & text, including the VoR's original typography (`Hodkinson at al., 2000; Wolter & Zakharyaschev 2001`).

---

## 2. Adversarial Mathematical Audit (`PROOF.md` vs. VoR Definitions 1–5, Table 1, Theorems 1–2 & 7–11)

### 2.1 Definitions, Syntax, and Monodicity (`Definitions 1–5`, pp. 4–7)
- **Primitive syntax (`Definition 1`, p. 4) & monodicity (`Definition 5`, p. 7):** Every modal/temporal subformula ($K_i \psi$, $\bigcirc \psi$, $\psi_1 \mathcal{U} \psi_2$, $C\psi$) must contain at most one free variable; nested modalities are permitted (cf. VoR Formulas (1)–(2), p. 7 and `KT1`–`KT4`, p. 9). Because $\bigcirc \varphi_{\mathbf{T}}$ uses only the single variable `x`, unary predicates `E, I, J, T_a`, zero binary predicates, zero constants, and zero equality symbols — and $\top$ in $G\psi := \neg(\top \mathcal{U} \neg\psi)$, $F\psi := \top \mathcal{U} \psi$ expands in primitive unary syntax as the closed tautology $\forall x\, E(x) \to \forall x\, E(x)$ (zero 0-ary predicates) — every modal/temporal subformula has $\le 1$ free variable. Thus $\bigcirc \varphi_{\mathbf{T}} \in \mathcal{L}^1_1 \subseteq \mathcal{L}^1_m \subseteq \mathcal{LC}^1_m$ for all $m \ge 1$, of polynomial size $O(|\mathbf{T}|^2)$.
- **Non-strict `Until` (`Definition 4`, p. 6):** Visually verified on PDF p. 6: $(\mathcal{P}^\sigma, r, n) \models \psi \mathcal{U} \psi'$ iff $\exists n' \ge n$ with $(\mathcal{P}^\sigma, r, n') \models \psi'$ and $\forall n \le n'' < n'$, $(\mathcal{P}^\sigma, r, n'') \models \psi$. Hence $F$ and $G$ are reflexive ($n' \ge n$), matching every axiom `(C1)–(C4)`, `(P1)–(P5)`, `(T1)–(T5)` in `PROOF.md` (in particular `(C1)`'s $\bigcirc G \neg E(x)$ excludes precisely all $j' \ge j + 1$, and `(C2)`'s $F E(x)$ includes $j = 0$).
- **Interaction properties (`Definition 3`, p. 5):** Visually verified verbatim against PDF p. 5 (`sync`, `pr`, `nl`, `uis`); `PROOF.md` reproduces all four definitions faithfully.
- **Satisfiability / validity duality (`Definition 4`, p. 6):** Satisfiability asks for *some* point $(r, n)$ and *some* assignment $\sigma$; validity asks for *every* point $(r, n)$ and *every* assignment $\sigma$. Thus $\phi$ is satisfiable on $\mathcal{C} \iff \neg\phi$ is not valid on $\mathcal{C}$ (for all formulas $\phi \in \mathcal{L}^1_m$, closed or open). Using $\bigcirc\varphi_{\mathbf{T}}$ ensures satisfiability holds even at the initial point $(r_0, 0)$ under `uis` (whereas $\varphi_{\mathbf{T}}$ itself cannot hold at $n = 0$ under `uis` because $r_k(0) = r_{k'}(0)$ forces identical $I(I, r_k(0))$ across all runs, colliding with `(P6)` + `(P3)` + `(C1)`/`(C3)`).

### 2.2 Soundness of ($\Rightarrow$): Tiling $\implies$ Satisfiability in $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m$
- **Well-definedness as a `QIS` (`Definition 2`, pp. 4–5):** $D = \mathbb{N} \neq \emptyset$, $R = \{r_k : k \in \mathbb{N}\} \neq \emptyset$. At $n = 0$, all runs share the unique global state $\langle \bot, 0, \dots, 0 \rangle$ and $I(\cdot, r_k(0)) = \emptyset$ is independent of $k$. For $n \ge 1$, the environment component $(k, n)$ makes $(k, n) \mapsto r_k(n) = \langle (k, n), n, \dots, n \rangle$ injective and disjoint from $r_k(0)$, so $I(P, r_k(n))$ is strictly a well-defined function of the global state $r_k(n) \in \mathcal{S}$.
- **All four Definition 3 conditions:** Every agent $i \in \{1, \dots, m\}$ has $r_k(n)_i = n$ for all $n \in \mathbb{N}$, so $(r_k, n) \sim_i (r_{k'}, n') \iff n = n'$. Checked directly: `sync`, `pr` (taking $k_0 = n - 1$), `nl` (taking $k_0 = n + 1$), and `uis` ($r_k(0) = \langle \bot, 0, \dots, 0\rangle$) all hold.
- **All 17 schemas at $(r_0, 1)$ (hence $\bigcirc\varphi_{\mathbf{T}}$ at $(r_0, 0)$):** Verified axiom-by-axiom (`(C1)–(C4)`, `(P1)–(P6)`, `(P3')`, `(P4')`, `(T1)–(T5)`), including edge cases $|\mathbf{T}| = 1$ (empty pairwise-exclusion conjunction in `(T3)`) and dead tiles (contradiction $T_a(x) \wedge \neg T_a(x)$ in `(T4)`/`(T5)`, never triggered when $\tau$ is a valid tiling).

### 2.3 Soundness of ($\Leftarrow$): Satisfiability in $\mathsf{QIS}^{\mathrm{nl}}_1$ $\implies$ Tiling
- **Reduction from $\mathcal{C}$ to agent 1:** Any $\mathcal{P} \in \mathcal{C} \subseteq \mathsf{QIS}^{\mathrm{nl}}_m$ satisfies `nl` for agent 1; absorbing $L_2 \times \dots \times L_m$ into the environment state $L'_e := L_e \times L_2 \times \dots \times L_m$ yields an exact $\mathsf{QIS}^{\mathrm{nl}}_1$ model without global-state collisions (or Steps 1–4 apply directly on $\mathcal{P}$ via $\sim_1$). From $(\mathcal{P}, r_0, m_0) \models \bigcirc\varphi_{\mathbf{T}}$ we get $(\mathcal{P}, r_0, n_0) \models \varphi_{\mathbf{T}}$ with $n_0 = m_0 + 1 \ge 1$ (and Steps 1–4 work for any $n_0 \ge 0$).
- **Step 1 (Clock synchronization from `nl` alone):** Induction on $j \ge 0$ proving $(r_0, n_0 + j) \sim_1 (r, s + j)$ for all $(r, s) \in S_0$. Checked both `nl` branches against Definition 3 verbatim:
  - Branch 1 ($(r_0, n_0 + j + 1) \sim_1 (r, s + j)$): `(C3)` + `(C4)` + symmetry/transitivity of $\sim_1$ force some $d \in D$ with $E(d)$ at both $(r_0, n_0 + j)$ and $(r_0, n_0 + j + 1)$, contradicting `(C1)`.
  - Branch 2 ($k > s + j + 1$): $k' := s + j + 1$ satisfies $s + j \le k' < k$, so `(C3)` + `(C4)` force some $d \in D$ with $E(d)$ at both $(r, s + j)$ and $(r, s + j + 1)$, contradicting `(C1)` at $(r, s + j)$. Hence $k = s + j + 1$.
  - Crucially, Steps 2–4 never require the converse (extra runs joining $\sim_1$ at $j > 0$, allowed by `nl` without `pr`, only strengthen inner $K_1$ formulas).
- **Step 2 (Surjective run-independent clock $t : D \to \mathbb{N}$):** `(C2)` + `(C1)` yield unique $t_{r,s}(d) \in \mathbb{N}$; Step 1 + `(C4)` (in both directions via symmetry of $\sim_1$, noting `(C4)` holds at both $(r_0, n_0)$ and $(r, s)$) yield $t_{r,s}(d) = t_{r_0, n_0}(d) =: t(d)$; `(C3)` gives surjectivity.
- **Step 3 (Saturated consecutive columns):** Even when $t$ is non-injective ($|t^{-1}(i)| > 1$), `(P1)` + `(P3)` + `(P3')` force $I$ on $(r, s + j)$ to equal the full fiber $t^{-1}(i(r, s))$, and `(P2)` + `(P4)` + `(P4')` force $J = t^{-1}(j(r, s))$. `(P5)` at $j = i(r, s)$ forces $j(r, s) = i(r, s) + 1$, and `(P6)` at $(r_0, n_0)$ yields $(r_i, s_i) \in S_0$ with $i(r_i, s_i) = i$ and $j(r_i, s_i) = i + 1$ for every $i \in \mathbb{N}$.
- **Step 4 (Tiling extraction):** `(T3)` assigns a unique tile to $(d, j)$ at $(r_0, n_0 + j)$. Saturation $I = t^{-1}(i)$ on $(r_i, s_i + j)$ together with Step 1, `(T1)` (both directions via symmetry of $\sim_1$), and `(T2)` proves $\tau(i, j)$ is well-defined across all $d \in t^{-1}(i)$. `(T4)` forces vertical matching (and excludes dead tiles via $T_a(x) \wedge \neg T_a(x)$); `(T5)` + `(T1)` + Step 1 force horizontal matching.
- **Class sandwich & recursion-theoretic bounds:** All $8$ `nl`-bearing classes in Table 1 (p. 7) satisfy $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m \subseteq \mathcal{C} \subseteq \mathsf{QIS}^{\mathrm{nl}}_m$, giving $\Pi_1^0$-hardness of satisfiability and $\Sigma_1^0$-hardness of validity over both $\mathcal{L}^1_m$ and $\mathcal{LC}^1_m$. For every recursively axiomatizable `nl`-bearing class (Theorem 1 & Theorem 2, p. 10; Theorems 7–11, pp. 37–41 — all 8 classes for $m = 1$, 6 classes for $\mathcal{L}^1_m$ with $m \ge 2$, and $\mathsf{QIS}^{\mathrm{nl,sync,uis}}_m, \mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_m$ for $\mathcal{LC}^1_m$ with $m \ge 2$), validity is r.e. ($\Sigma_1^0$-complete) and satisfiability is co-r.e. ($\Pi_1^0$-complete). Theorem 11's typographical omission of `5` in `QKT^{1,4}_m` (p. 41, vs. `QKT^{1,4,5}_m` in §5.8 & Theorem 2 p. 10) is confirmed visually on PDF p. 41.

---

## 3. Verification of `verify.py` and Independent Clean-Room Audit

### 3.1 Re-execution of `verify.py`
Command (exit code `0`, zero warnings):
```text
.venv/bin/python -B -W error -u targets/belardinelli-lomuscio-jair3547-monodic-fote-decid/verify.py
```
Exact verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=2271 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not', 'USub'] | AXIOMS=17 MAX_FV=1 QIS_TILING_OK=(True,False,False) NL_SHIFTS=[(3, 4, 5)] | ALL_CHECKS_PASSED
```

### 3.2 Independent Clean-Room Adversarial Script (Zero Shared Code)
Wrote and ran an independent clean-room script in `/tmp/aud6_bl12/cleanroom_bl12.py` (deleted after run) verifying:
1. Independent AST & keyword-line audit of `verify.py` (`2,271` nodes, `imports=['ast', 'sys']`, `binops=['Add', 'Sub']`, `augops=[]`, `unops=['Not', 'USub']`, `0` float/complex constants, `open` strictly at line 22 for AST self-audit).
2. Markdown, delimiter, and leak hygiene on `TARGET.md` and `PROOF.md`.
3. Expansion of $\bigcirc \varphi_{\mathbf{T}}$ into Definition 1's strict primitive grammar (`ATOM, NOT, IMP, ALL, X, U, K`, with $\top := \forall x\, E(x) \to \forall x\, E(x)$) across four Wang tile sets (`T3` cyclic, `Tdead` with dead tile, `T1ok`, `T1bad`), confirming `MAX_MODAL_FV = 1`, sole variable `x`, unary arities only.
4. Direct recursive **Definition 4** semantic evaluation (zero boundary hacks, real lookahead states) on $\mathsf{QIS}^{\mathrm{nl,pr,sync,uis}}_2$ witnesses for both injective (`mult=1`) and non-injective (`mult=2`) clocks, plus vertical/horizontal single-cell defect failure, dead-tile failure, and $n = 0$ failure of $\varphi_{\mathbf{T}}$ under `uis` (confirming why $\bigcirc\varphi_{\mathbf{T}}$ is required at $n = 0$).
5. Exhaustive Kripke/QIS check of Step 1 over `3,125` local-state labelings `(L0, L1)` enforcing exact Definition 3 `nl` AND actual Definition 4 formulas `(C1), (C3), (C4)` over explicit predicate `E`, confirming unique lock-step synchronization `((0,), (1,), (2,))` — and exhibiting an explicit `QIS^{pr,sync}_1` model (`nl=False`) satisfying `(C1)+(C3)+(C4)` that desynchronizes at $j = 1$.
6. Direct evaluation and Steps 1–4 tiling extraction on an adversarial model in $\mathsf{QIS}^{\mathrm{nl}}_1 \setminus (\mathsf{QIS}^{\mathrm{sync}}_1 \cup \mathsf{QIS}^{\mathrm{pr}}_1 \cup \mathsf{QIS}^{\mathrm{uis}}_1)$ with asynchronous offsets `(1, 2, 3)`, non-injective clock (`|t^{-1}(i)| = 2`), and an extra run merging into $\sim_1$ at $j = 1$.
7. Exact partition of all `16` Table 1 classes (`8` `nl`, `4` `pr`-only, `4` interaction-free).

Exact verbatim clean-room stdout (`exit 0`):
```text
VERIFY_AST: nodes=2271 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not', 'USub'] fconsts=0 open_lines=[22]
VERIFY_STDOUT: AST_SELF_AUDIT=PASS nodes=2271 imports=['ast', 'sys'] binops=['Add', 'Sub'] augops=[] unops=['Not', 'USub'] | AXIOMS=17 MAX_FV=1 QIS_TILING_OK=(True,False,False) NL_SHIFTS=[(3, 4, 5)] | ALL_CHECKS_PASSED
HYGIENE_TARGET: fences=4 dd=0 raw$=66 strip$=66 leaks=0 notes_refs=['notes/novelty-g2-watch-3.md', 'notes/novelty-g2-watch-3.md']
HYGIENE_PROOF: fences=4 dd=8 raw$=750 strip$=750 leaks=0 notes_refs=[]
PRIMITIVE_MONODICITY: {'T3': (1, 49), 'Tdead': (1, 47), 'T1ok': (1, 45), 'T1bad': (1, 45)} WITNESS_DEF4: {'mult1': 'PASS', 'mult2': 'PASS'}
STEP1_KRIPKE_NL: checked=3125 unique_sync=[((0,), (1,), (2,))] PR_WITHOUT_NL_DESYNC={'uis': False, 'sync': True, 'pr': True, 'nl': False}
ADVERSARIAL_NL_ONLY: def3={'uis': False, 'sync': False, 'pr': False, 'nl': True} extracted_cells=12
TABLE1_PARTITION: total=16 nl=8 pr_only=4 free=4
CLEANROOM_BL12=ALL_CHECKS_PASSED
```

---

## 4. Blocking Issues

None (`0` blocking mathematical, provenance, verification, or hygiene issues).

---

## 5. Non-Blocking Minor Nits (Optional Polish Only)

1. **`PROOF.md` §2 ($\Rightarrow$), line 77 (notation typo):** Reads *"For every $(r_k, 1 + j) \sim_1 (r_0, 1)$ ($j \ge 0$), $d \in I(E, r_k(1+j)) \iff d = j$"*. Under `sync` (line 67), $(r_k, 1+j) \sim_1 (r_0, 1)$ holds only for $j = 0$; this should read *"For every $(r_k, 1) \sim_1 (r_0, 1)$ and every $j \ge 0$, $d \in I(E, r_k(1+j)) \iff d = j$"*. The witness definition and satisfaction of `(C1)–(C4)` are unaffected.
2. **`PROOF.md` §4, line 133 (check-index swap in caveat):** Writes *"check 2 verifies the algebraic step rule rather than simulating predicates `E, C1, C3, C4`, and its vertical/horizontal defect checks mutate single cells"*. The algebraic step rule is **check 3** of `verify.py` (lines 222–233), while the single-cell defect checks are **check 2** (lines 136–220).
3. **`PROOF.md` §1, line 25 & `TARGET.md` line 36 (partial theorem range):** Cites `§5.5–§5.8` and `Theorems 8–11, pp. 39–41` inside *"including ..."*; strictly complete citation of all axiomatized `nl`-bearing classes would also list `§5.4` / **Theorem 7** (p. 37, $\mathsf{QIS}^{\mathrm{nl}}_m$) and **Theorem 2** (p. 10, summarizing all axiomatizations including $\mathsf{QIS}^{\mathrm{nl,uis}}_1, \mathsf{QIS}^{\mathrm{nl,pr,uis}}_1$).
4. **`PROOF.md` §2 ($\Leftarrow$), line 85 (minor formalization detail):** "forgetting agents $2, \dots, m$" cleanly avoids global-state collisions when $L_2 \times \dots \times L_m$ is absorbed into the environment component $L'_e := L_e \times L_2 \times \dots \times L_m$ (equivalently, Steps 1–4 run directly on $\mathcal{P} \in \mathcal{C}$ using only agent 1).
5. **Minor scope/citation polish:** `PROOF.md` §5 (line 141) & `TARGET.md` (line 54) list the uncovered `pr`-without-`nl` classes with subscript `1` ($\mathsf{QIS}^{\mathrm{pr}}_1, \dots$) rather than `m` (the `pr`-without-`nl` classes for $m \ge 2$ over $\mathcal{L}^1_m$ are also outside the `nl` reduction; the Theorem itself makes no overclaim). In `PROOF.md` §3 (line 119), the `TIME-ICTL 2003` reference has authors Hodkinson, Kontchakov, Kurucz, Wolter, & Zakharyaschev (2003) (VoR p. 43). Lastly, `PROOF.md` uses unary predicate letter `E(x)` (reusing the letter VoR p. 4 uses for the "every agent knows" abbreviation $E\phi$, unambiguous since $E\phi$ never appears in `PROOF.md`).
