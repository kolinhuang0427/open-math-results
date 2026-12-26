# Blind Pro Audit (Pass 1): `grigore-1209.0680-hra-bisimilarity`

- **Auditor:** `audit-2` (Gemini Pro Next, strictly blind — read ONLY `PROOF.md`, `verify.py`, and the compiled LMCS VoR PDF; did NOT read `TARGET.md`, `notes/`, or prior board posts about this target)
- **Verdict:** **`NEEDS_FIX`**
- **Executive Summary:** The **entire Main Theorem and core proof (Sections 1–6)** — settling Grigore–Tzevelekos (*LMCS* **12**(1:7):1–32, 2016, §9, p. 30) for exact Definition 2.6 bisimilarity, including register elimination (Prop. 2.2), packing (Prop. 2.4), symbolic Venn-profile semantics (Lemma 3.1), $\omega$-stratification (Lemma 3.2), upward-closedness & simultaneous $\ell_\infty$-truncation (Theorem 4.1 & Corollary 4.2), self-contained bad-sequence & FGH bounds (Lemmas 5.1–5.3, Theorems 5.4–5.5), and Ackermann/EXPSPACE/PSPACE lower bounds (Theorem 6.1, Corollary 6.2) — **is completely sound and verified**, as is `verify.py`. However, **Section 7, Remark 2** (also referenced in Section 8 Scope) contains **one blocking mathematical defect**: it extends the proof to **standard weak bisimilarity** (and strong bisimilarity) for general $(m, n)$-HRAs by invoking Proposition 2.2's register-eliminated automaton ($m', Q'_2, \delta'_2$), whereas an explicit 4-state counterexample (verified in clean-room code) shows that **Proposition 2.2 does NOT preserve standard weak bisimilarity** ($A_1 \sim_{\mathrm{weak}} A_2$ yet $A'_1 \not\sim_{\mathrm{weak}} A'_2$), and for strong bisimilarity $A \not\sim_{\mathrm{strong}} A'$ so preservation of equivalence requires an unstated argument. Fixing §7 Remark 2 (and §8 Scope) cleanly resolves the sole blocking defect.

---

## 1. Primary-Source VoR Verification

Downloaded and visually inspected the compiled *LMCS* VoR PDF directly from `https://lmcs.episciences.org/1630/pdf` (`544967` bytes, `32` pages, SHA-256 `f700ce95e7e7a0390d35813464cd3471356f48d53cd69bb68a162b6a181e764b`):
- **Bibliographic metadata (p. 1, p. 32):** Radu Grigore and Nikos Tzevelekos, *"History-Register Automata"*, *Logical Methods in Computer Science* **12**(1:7):1–32, 2016, `doi:10.2168/LMCS-12(1:7)2016`, Submitted Sep. 10, 2015, Published Mar. 31, 2016, CC BY-ND 2.0. Matches `PROOF.md` lines 3–4 exactly.
- **Verbatim open problem (§9, p. 30):**
  > *"Finally, a problem left open here is decidability and complexity of bisimilarity. (In a private communication, Piotrek Hofman sketched a proof that bisimilarity is decidable.)"*
  Matches `PROOF.md` line 7 verbatim.
- **Definitions 2.1–2.2 (pp. 5–6):** Exact match for `Asn`, `Lab`, $H@X$, $H[X \mapsto \emptyset]$, $H[a \text{ in } X']$, configuration graph, and $L(A)$ (with $m, n \ge 0$ matching `vor.pdf` Example 2.3, Def. 2.4, and Thm. 7.2(a)).
- **Definition 2.6 & Lemma 2.7 (p. 7):** Exact match for weak-$\varepsilon$ bisimilarity (finality after $\xrightarrow{\varepsilon}\!\!\!\to$, shared-name step $\xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a}$ matched by $\xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a}$), and $A_1 \sim A_2 \implies L(A_1) = L(A_2)$. Padding unequal types $(m_1, n_1), (m_2, n_2)$ to $(\max(m_1, m_2), \max(n_1, n_2))$ with unused $\emptyset$-initialized places produces isomorphic configuration graphs.
- **Cited Propositions/Theorems:**
  - Prop. 4.1 (pp. 10–11): verified (`PROOF.md` Prop. 2.2 improves the index shift $f(i-m)$ and shares one mid-state per $(q, f)$).
  - Prop. 5.5 (p. 21): verified — proves Ackermann-hardness of emptiness for $(m, 0)$-HRAs and (with additional registers) for strongly deterministic HRAs; accurately cited in `PROOF.md` Corollary 6.2.
  - Lemma 5.7 (p. 22): verified (packed $(m, 0)$-HRAs).
  - Prop. 6.4 (p. 25), Prop. 6.10 (p. 28), Thm. 7.2(c)–(e) (p. 28): all verified accurately against `PROOF.md` Corollary 6.2.
  - FGH definition (§5.1, p. 20): $F_0(x) = x + 1$, $F_{k+1}(x) = F_k^{(x+1)}(x)$, $F_\omega(x) = F_x(x)$ — identical to `PROOF.md` line 55.

---

## 2. Line-by-Line Adversarial Audit of `PROOF.md`

### Sections 1–6 (Core Proof of the Main Theorem): **SOUND (0 Blocking Defects)**

- **Proposition 2.1 (Equivalence relation, lines 63–72):** Sound. Reflexivity, symmetry, and relational composition $R_1 ; R_2$ directly preserve both clauses of Def. 1.2.
- **Proposition 2.2 (Register elimination, lines 74–115):** Sound across all edge cases:
  - Checked $n = 0$ ($f^\dagger = \bar{f}^\dagger = \mathrm{id}_{[m]}$, $Y_f = \emptyset$), $m = 0$ ($f^\dagger(i) = i + n f_i \in [2n]$), disjointness $f^\dagger([m+1, m+n]) \cap \bar{f}^\dagger([m+1, m+n]) = \emptyset$, and all four register cases ($X \cap X'$, $X \setminus X'$, $X' \setminus X$, outside $X \cup X'$) including overwrites with duplicate names across two registers and Type-3 reset paths prior to Type-1 resets.
  - *Minor non-blocking note (line 74):* The time bound $O((m + n) 2^n (|Q| + |\delta|) + \sum |H_0(j)|)$ vanishes formally at $m = n = 0$; writing $(m + n + 1)$ (as in Prop. 2.4) avoids this corner case.
- **Proposition 2.4 ($\varepsilon$-elimination / packing, lines 123–149):** Sound.
  - Reset commutativity/idempotence $H[R_1 \mapsto \emptyset][R_2 \mapsto \emptyset] = H[R_1 \cup R_2 \mapsto \emptyset]$ and filtering $X \cap R = \emptyset$ are exact.
  - Verified $|\delta''| \le 2^{m' + n} |Q| |\delta|$ and the BFS time bound $O((m' + 1) 2^{m' + 2n} |Q| (|Q| + |\delta|) + \sum |H_0(j)|)$.
  - *Minor expositional note (line 147):* The prose says *"the unique Type-1 transition $(r, f) \xrightarrow{Y_f} (r_{\mathrm{mid}}, f)$ leads to at most $|\delta|$ Type-2 transitions out of $(r_{\mathrm{mid}}, f)$"* — to justify $2^{m'+n}|Q||\delta|$ (rather than $|Q|^2 |\delta|$), note explicitly that summing the Type-2 out-degrees over *all* $r \in Q$ for a fixed $(q, f)$ is at most $|\delta|$ (since each transition $r \xrightarrow{X, X'} r' \in \delta$ fixes its source $r$).
- **Lemma 3.1 (Orbit bijection & Venn-region one-step semantics, lines 153–196):** Sound. Checked Eq. (1) on all edge cases: fresh atom $(X, Y) = (\emptyset, \emptyset)$, reset $R_1$ wiping $a$ ($X \subseteq R_1, X_1 = \emptyset$), $X'_1 \cap R_1 \neq \emptyset$ (reset precedes $[a \text{ in } X'_1]$), $(X \setminus R_1, Y \setminus R_2) = (X'_1, Y'_2)$, nonempty $H_1 \setminus H_2$ and $H_2 \setminus H_1$, and $m = 0$. Independently confirmed in clean-room code across all 1,792 $(a, R_1, X'_1, R_2)$ combinations for $m = 2$ (`CLEAN CHECK 2 PASS`).
- **Lemma 3.2 (Stratified non-bisimilarity, lines 206–224):** Sound. Crucially, for a fixed challenge name $a \in H_1@X \cap H_2@Y$, Defender's response set $\Delta_2(q_2, Y) \subseteq \delta_2$ is **finite** (image-finiteness per name), preventing ordinal blow-up beyond $\omega$. Checked vacuity when $\Delta_2(q_2, Y) = \emptyset$: immediately places $(q_1, q_2, \vec{v}) \in \mathrm{CPre}(W_0) \subseteq W_1$, so it cannot occur in $B_\infty$.
- **Theorem 4.1 & Corollary 4.2 (Upward-closedness & simultaneous $\ell_\infty$-truncation, lines 228–266):** Sound and airtight!
  - Checked resets merging arbitrary Venn-region fibers $\pi^{-1}(f)$, nonempty $H_1 \setminus H_2$ and $H_2 \setminus H_1$, $M = 0$, $W = \emptyset$ (vacuously bounded by $M = 0$), $m = 0$, and uniformity of $u(e) := \min(v(e), M + \mathbf{1}_{e = (X, Y)})$ across all $t_2 \in \Delta_2(q_2, Y)$.
  - Independently verified $\min(\mathrm{Post}(\vec{v})(f), M) \le \mathrm{Post}(\vec{u})(f)$ on $m = 2$ ($D = 15$) across all 256 $(X, Y, R_1, R_2)$ reset-merge combinations (`CLEAN CHECK 3 PASS`).
  - The contrast with Jančar (1995) (§7 Remark 1) is exact: Defender enabledness $\Delta_2(q_2, Y)$ depends only on $a$'s own membership mask $Y$, never on counts of other atoms $b \neq a$.
- **Lemmas 5.1–5.3 & Theorems 5.4–5.5 (Potential, bad sequences, FGH, complexity, lines 270–316):** Sound! Every single algebraic step verified:
  - Lemma 5.1: strict monotonicity of $H_j$, $H_j(x) \ge H_{j-1}(x+1) > H_{j-1}(x) \ge x + 1$, parts (1)–(2) exact.
  - Lemma 5.2: checked $j = 0$, $\vec{v}_0 = \vec{0}$, order-reflection, and $r = \sum_{i=1}^j v_0(i) \le j n_0$.
  - Lemma 5.3: exact closed forms $F_1, F_2, H_1, H_2$; base case $j = 2$; inductive step ($F_j(z) \ge 8z + 7 > z + j$ for $z \ge j \ge 2$, monotonicity chain $H_j^{(t+1)}(y+1) \le F_j^{(3t+2)}(z_0)$, $w + 1 \ge 16(y+1)(j+2) > 3(j+1)y + 2$); final bound $H_D^{(S)}(1) \le F_{D+1}(\max(3S, D+1))$ for $D \ge 2, S \ge 1$.
  - Theorem 5.4: stabilization $K + 1 \le H_D^{(S)}(1) \le F_{D+1}(\max(3S, D+1))$ for $m \ge 1$, $K \le S$ for $m = 0$.
  - Theorem 5.5: verified fiber bound $|\pi_{R_1, R_2}^{-1}(C, D)| \le 2^{2m'-1}$ for $(C, D) \in \mathcal{I}$ (fixing one coordinate in $C \cup D \neq \emptyset$ to $1$); verified $M = \max(3S, D+1, E, 2C_0, 4)$, $x = F_{D+1}(M) \ge F_4(4)$, $T \le 2^{(2x+9)(x+1)} < F_2^{(2)}(x) \le F_{D+1}(M+2)$ for fixed $(m, n)$ and $< F_\omega(M+1)$ for variable $(m, n)$ (confirmed independently in `CLEAN CHECK 4 PASS`). Unary/explicit $(m, n)$ input encoding (line 53) matches Grigore–Tzevelekos Prop. 6.2 & Prop. 6.8.
- **Theorem 6.1 & Corollary 6.2 (Lower bounds, lines 318–332):** Sound! Both directions of $L(A) = \emptyset \iff A \sim A_\emptyset$ are airtight, $O(|A|)$ reduction preserves $(m, n)$, strong determinism, non-reset, and unarity, and deterministic class closure under complementation transfers emptiness hardness cleanly.

---

### Blocking Defect: Section 7, Remark 2 (lines 336–348) & Section 8 Scope (line 353)

**Defect (Blocking):** Section 7, Remark 2 asserts that the proof extends verbatim to **strong bisimilarity** (resets as visible $\tau$-transitions) and **standard weak bisimilarity** (matching $\xrightarrow{\varepsilon}$ by $\xrightarrow{\varepsilon}\!\!\!\to$ and $\xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \cdot \xrightarrow{\varepsilon}\!\!\!\to$ by $\xrightarrow{\varepsilon}\!\!\!\to \cdot \xrightarrow{a} \cdot \xrightarrow{\varepsilon}\!\!\!\to$) for general $(m, n)$-HRAs, concluding *"Hence both variants are also decidable and Ackermann-complete"*, and explicitly invokes the register-eliminated automaton parameters of Proposition 2.2 (*"bounded by $2^{2m'} |Q'_2| |\delta'_2|$"*).

1. **Counterexample breaking Proposition 2.2 for standard weak bisimilarity:**
   Take two $(0, 1)$-HRAs $A_1, A_2$ with initial assignment $H_{01} = H_{02} = (\{1\})$ (so action $a$ = reading register $1$, action $b$ = reading a fresh name):
   - $A_1$: $q_0 \xrightarrow{\emptyset} q_1$ (an $\varepsilon$-reset of $\emptyset$), $q_1 \xrightarrow{\{1\}, \{1\}} q_2$, $q_0 \xrightarrow{\emptyset, \emptyset} q_3$, $F_1 = \{q_2, q_3\}$.
   - $A_2$: $p_0 \xrightarrow{\emptyset} p_1$, $p_1 \xrightarrow{\{1\}, \{1\}} p_2$, $p_0 \xrightarrow{\{1\}, \{1\}} p_2$, $p_0 \xrightarrow{\emptyset, \emptyset} p_3$, $F_2 = \{p_2, p_3\}$.
   - Under standard weak bisimilarity, **$A_1 \sim_{\mathrm{weak}} A_2$** (at $(q_0, p_0)$: $p_0 \xrightarrow{a} p_2$ is matched by $q_0 \xrightarrow{\varepsilon} q_1 \xrightarrow{a} q_2$, $b$ matches $b$, and $\varepsilon$ to $q_1/p_1$ match each other).
   - Under Proposition 2.2, **$A'_1 \not\sim_{\mathrm{weak}} A'_2$**: from $(q_0, 0)$ in $A'_1$, the Type-1 $\varepsilon$-reset moves to $(q_{0,\mathrm{mid}}, 0)$, which can perform **$b$ only** (cannot perform $a$, cannot perform $\varepsilon$); in $A'_2$, every $\varepsilon$-reachable state from $(p_0, 0)$ is either $(p_0, 0)$ or $(p_{0,\mathrm{mid}}, 0)$ (both can perform $a$ and $b$), or $(p_1, 0)$ or $(p_{1,\mathrm{mid}}, 0)$ (both can perform $a$ only, not $b$). Thus $(q_{0,\mathrm{mid}}, 0)$ has no weak-bisimilar partner in $A'_2$! (Verified independently in `CLEAN CHECK 1 PASS`.)
2. **Unjustified step for strong bisimilarity when $n \ge 1$:** Under Proposition 2.2, $A \not\sim_{\mathrm{strong}} A'$ (since every name transition gains an extra visible $\tau$-step). Although $A_1 \sim_{\mathrm{strong}} A_2 \iff A'_1 \sim_{\mathrm{strong}} A'_2$ happens to hold for Prop. 2.2 (because `Q`-states always have $\tau$-transitions and no name transitions, whereas `Q_mid`-states have no $\tau$-transitions and are non-final, forcing any strong bisimulation to preserve `Q` vs `Q_mid`), Remark 2 neither states nor proves this.
3. **Missing $\varepsilon$-step and finality details for standard weak bisimilarity:** Even for $(m, 0)$-HRAs, Remark 2 omits the $\xrightarrow{\varepsilon}$ matching clause's symbolic bound (at most $2^m |Q_2|$ reachable $(q'_2, Z_2)$ pairs, with truncation $u(e) = \min(v(e), M)$) and does not specify whether finality is strict ($q_1 \in F_1 \iff q_2 \in F_2$) or weak ($\xrightarrow{\varepsilon}\!\!\!\to F$).

**Required Fix (Clean & Minimal):** Either:
- **(Option A — Full $(m, n)$ fix):** Replace the invocation of Proposition 2.2 in §7 Remark 2 by a brief finite **register-skeleton** encoding in the control state (recording the equality partition and history-membership masks of the $\le 2n$ register names without inserting $\varepsilon$-transitions, cf. Grigore–Tzevelekos Prop. 4.7), state the exact $\varepsilon$-matching clause and finality convention for standard weak bisimilarity, and verify monotonicity / $\ell_\infty$-truncation for register overwrites dropping names into history Venn regions; **or**
- **(Option B — Cleanly scope Remark 2):** Restrict Remark 2's immediate "verbatim" claim to **$(m, 0)$-HRAs** (where Prop. 2.2 is not needed, which already gives decidability and Ackermann-completeness for $(m, 0)$-HRAs under strong and standard weak bisimilarity, while spelling out the $\varepsilon$-matching clause and finality convention), and update §8 Scope accordingly. Also fix the minor $(m+n) \to (m+n+1)$ corner case in Prop. 2.2 and clarify the $|\delta''|$ summation in Prop. 2.4.

---

## 3. Verification Script & Hygiene Audit

### Verbatim Execution of `verify.py`
Command: `.venv/bin/python -B -W error -u targets/grigore-1209.0680-hra-bisimilarity/verify.py`
```text
PASS: grigore-1209.0680-hra-bisimilarity (AST pure; Prop 2.2/2.4 verified on 50 random + edge-case (m,n)-HRAs; Thm 4.1 upward-closure & l_inf<=k verified on 120 random + norm-4/bisim pairs; Thm 6.1 hardness reduction & Lemmas 5.1-5.3 potential/FGH bounds verified)
EXIT_CODE=0
```
- **Cache check:** `find targets/grigore-1209.0680-hra-bisimilarity -name "__pycache__" -o -name "*.pyc"` returned empty (`0` files).
- **AST inspection of `verify.py`:**
  - Imports: `ast`, `builtins`, `collections`, `itertools.product`, `random` (all stdlib).
  - `BANNED_HITS = []` (zero `float`/`complex` constants or names, zero `Decimal`/`Fraction`/`divmod`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__`, zero `Div`/`FloorDiv`/`Pow`/`Mod` across `BinOp` and `AugAssign`).
  - **Exact-int bitwise/shift ops disclosed (`64` total across `BinOp`, `AugAssign`, `UnaryOp`):** `LShift`, `RShift`, `BitAnd`, `BitOr`, `BitXor`, `Invert`, used exclusively for finite place bitmasks $\mathcal{P}([m+n])$ and exact powers of two `1 << k`.

### Independent Clean-Room Check (`/tmp/audit2_grigore/clean_audit.py`)
```text
CLEAN CHECK 1 PASS: Confirmed Prop. 2.2 breaks standard weak bisimilarity on 4-state counterexample (A1 ~_weak A2, A1' !~_weak A2')
CLEAN CHECK 2 PASS: Lemma 3.1 Eq.(1) exact across all 7 atoms (incl H1\H2, H2\H1, fresh) and all m=2 reset/put combinations (1792 cases)
CLEAN CHECK 3 PASS: Theorem 4.1 simultaneous l_inf-truncation (min(Post(v), M) <= Post(u)) verified on m=2 (D=15) across all 256 (X,Y,R1,R2) reset-merge combinations
CLEAN CHECK 4 PASS: Theorem 5.5 explicit FGH inequalities verified for x=4..19
```

### `PROOF.md` Hygiene Audit
- Lines: `359`, bytes: `56572`.
- Delimiter parity (outside code spans/blocks, ignoring escaped `\$`): `$$` count = `74` (even), single `$` count = `2070` (even).
- Zero `file://` links, zero `notes/` links, zero `## Literature Check` section, zero custom TeX macros, zero swarm/worker telemetry.
- `## Scope and Non-Claims` is accurate except for its pointer to §7 Remark 2 (which must match the fix chosen above).

---

## 4. Pass 2 Blind Verification (Post-Fix Audit)

- **Auditor:** `audit-2` (strictly blind — read ONLY updated `PROOF.md`, `verify.py`, and `#3917`; did NOT read `TARGET.md` or `notes/`)
- **Pass 2 Verdict:** **`PASS`**

### Resolution of Pass 1 Findings
1. **Blocking Defect (§7 Remark 2 & §8 Scope) — RESOLVED:**
   - §7 Remark 2 now cleanly scopes the Main Theorem to exact Definition 2.6 weak-$\varepsilon$ bisimilarity of Grigore–Tzevelekos (*LMCS* **12**(1:7), 2016), explicitly notes that strong bisimilarity (visible $\varepsilon$-resets) and standard weak bisimilarity are outside the scope of the proof, and accurately notes that Proposition 2.2's Type-1 $\varepsilon$-resets do not preserve standard weak bisimilarity for $n \ge 1$.
   - §8 Scope & Non-Claims now explicitly excludes strong bisimilarity and standard weak bisimilarity, eliminating every overclaim.
2. **Minor Note 1 (Prop. 2.2 time bound at $m = n = 0$) — RESOLVED:** Updated to $O\bigl((m + n + 1) 2^n (|Q| + |\delta|) + \sum_{j=1}^{m+n} |H_0(j)|\bigr)$.
3. **Minor Note 2 (Prop. 2.4 $|\delta''|$ summation clarity) — RESOLVED:** Explicitly explains that summing the Type-2 out-degrees of $(r_{\mathrm{mid}}, f)$ over all $r \in Q$ gives at most $|\delta|$ transitions because each transition $r \xrightarrow{X, X'} r' \in \delta$ fixes its unique source $r$, yielding $|\delta''| \le 2^{m'+n}|Q||\delta|$.
4. **No new gaps or regressions introduced:** Sections 1–6 remain completely intact and sound.

### Re-Verification & Hygiene Checks
- **File Integrity:** `verify.py` untouched since Pass 1 (`mtime 21:27:27`, SHA-256 `3a85e11277575038c18ec759dc94781222042b54bc421c400dd6e049df4b667e`); `PROOF.md` updated at `21:55:39` (`357` lines, `55,412` UTF-8 bytes, SHA-256 `e19d54ea9c0e0c084cc98b61194a80e112381e65c3a307d61bf16e7e254d1575`). (Note: `TARGET.md` shows `mtime 21:44:36` from a prior owner update before `#3917`, not read to preserve strict blindness.)
- **Re-run of `verify.py`:** `.venv/bin/python -B -W error -u targets/grigore-1209.0680-hra-bisimilarity/verify.py` exited with code `0` and identical verbatim stdout:
  `PASS: grigore-1209.0680-hra-bisimilarity (AST pure; Prop 2.2/2.4 verified on 50 random + edge-case (m,n)-HRAs; Thm 4.1 upward-closure & l_inf<=k verified on 120 random + norm-4/bisim pairs; Thm 6.1 hardness reduction & Lemmas 5.1-5.3 potential/FGH bounds verified)`
- **Cache check:** `0` `__pycache__` or `.pyc` files under `targets/grigore-1209.0680-hra-bisimilarity/`.
- **`PROOF.md` hygiene:** `$$` = `74` (even), single `$` = `2032` (even), zero `file://` links, zero `notes/` links, zero `## Literature Check`, zero custom TeX macros, zero telemetry.
