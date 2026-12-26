# Blind Adversarial Audit (Pass 1): `das-strassburger-lmcs12_4_9-conj7_8`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next, strictly blind — read ONLY `TARGET.md`, `PROOF.md`, `verify.py`, and the downloaded *LMCS* VoR PDF/landing page; did NOT read `notes/` or prior gate receipts)
- **Target:** `targets/das-strassburger-lmcs12_4_9-conj7_8/`
- **Audit Window (UTC):** `2026-12-26T05:43:43Z` – `2026-12-26T05:48:02Z`
- **Verdict:** **`PASS`**

---

## 1. Primary Source Verification (*LMCS* 12(4:9) 2016 VoR)

Downloaded and visually inspected the compiled *Logical Methods in Computer Science* Version of Record PDF (`https://lmcs.episciences.org/2621/pdf`, `doi:10.2168/LMCS-12(4:9)2016`) and Episciences landing page (`https://lmcs.episciences.org/2621`):

- **VoR file integrity:** `530,691` bytes, `27` pages, SHA-256 `fb24617969eea0bebc0f1f04c04f0935ba222a8410e78afe83b1a036148b6762` (exact match with `TARGET.md:9`).
- **Publication date & license metadata (discrepancy noted transparently):**
  - PDF header (p. 1): *Logical Methods in Computer Science*, Vol. **12**(4:9)2016, pp. 1–27; `Submitted May 5, 2016`, `Published Dec. 28, 2016`; PDF p. 27 footer: `Creative Commons Attribution-NoDerivs License` (`http://creativecommons.org/licenses/by-nd/2.0/`, `CC BY-ND 2.0`), matching `TARGET.md:10`.
  - Episciences landing page (`https://lmcs.episciences.org/2621`): `Submitted on: May 5, 2016`, `Accepted on: December 28, 2016`, `Published on: April 27, 2017`, `Source: arXiv.org:1610.08772v4`, `Licence: arXiv.org - Non-exclusive license to distribute`.
- **Exact verbatim Conjecture 7.8 (`TARGET.md:19` vs PDF p. 19, §7):**
  - Verbatim match: *"Conjecture 7.8. If $s \to t$ is sound, nontrivial, satisfies $(*)$ and $\#_\wedge(s) \le \#_\wedge(t)$, then $s \xrightarrow{*}_\mathsf{s} t$."*
- **Exact definitions verified (PDF pp. 4–19 vs `TARGET.md` and `PROOF.md`):**
  - Constant-free, negation-free linear terms, AC equivalence $=_{\mathrm{AC}}$, relation webs $\mathcal{W}(u)$ (Section 2 pp. 4–5; Section 3 pp. 6–7, Def. 3.1, Prop. 3.5; Section 7 p. 17): exact match.
  - Soundness $s \le t$ and minterm/maxterm characterization (Def. 4.2, Prop. 4.4–4.5, Def. 5.1, pp. 7–10): exact match.
  - Nontriviality (Def. 5.4, Prop. 5.7(3), pp. 10–11): $s \to t$ is nontrivial iff $\forall x \in X,\, \exists T^x \in \mathrm{MAX}(t)$ such that no $M \in \mathrm{MAX}(s)$ satisfies $M \subseteq T^x \setminus \{x\}$. Exact match.
  - Reduction of constant-free linear inferences (without dual variable pairs on the same side) to negation-free linear inferences via Propositions 6.5–6.6 (p. 16): exact match, accurately scoped in `TARGET.md:52` and `PROOF.md:22, 324–325`.
  - Property $(*)$ ($\vee$-edges preserved left-to-right, §7 p. 17), $\#_\wedge(u)$ (binary $\wedge$ count, §7 p. 19), switch rule $\mathsf{s} : x \wedge (y \vee z) \to (x \wedge y) \vee z$ modulo AC (Def. 6.2 p. 15, Def. 2.3 p. 5, §7 p. 17): exact match. Note that $n = 1$ ($x \to x$) is sound, nontrivial, has $\#_\wedge = 0$, and $x \xrightarrow{*}_\mathsf{s} x$ in $0$ steps under reflexive-transitive closure $\xrightarrow{*}_\mathsf{s}$.

---

## 2. Extra-Skeptical Line-by-Line Audit of `PROOF.md`

Audited every theorem, lemma, case, edge case, and in particular the strictly stronger claim **dropping $(*)$**:

1. **Section 1 (Theorem 1.1 & Corollary 1.2, `PROOF.md:3-22`) — SOUND.**
   - Theorem 1.1 proves that for every sound, nontrivial constant-free negation-free linear inference $s \to t$ on finite nonempty $X$: (1) $\#_\wedge(s) \ge \#_\wedge(t)$, and (2) $\#_\wedge(s) = \#_\wedge(t) \implies s \xrightarrow{*}_\mathsf{s} t$ (modulo AC), whence $(*)$ follows automatically because every switch step preserves $\vee$-edges in relation webs. Corollary 1.2 (Conjecture 7.8) follows immediately.
2. **Section 2 (Binary $\wedge$-Choice Encoding, Lemmas 2.1–2.2, `PROOF.md:26-54`) — SOUND.**
   - Fixing binary syntax trees for $s$ and $t$ ($m = \#_\wedge(t)$), each leaf $x \in X$ occurs once in $t$, so $C_x$ never contains both $c_i$ and $\bar c_i$ (and $C_x = \bot$ when $x$ has no $\wedge$-ancestor in $t$).
   - Lemma 2.1 correctly proves by structural induction on $t$ that $\{T(\mathbf{c}) : \mathbf{c} \in \{0, 1\}^m\} = \mathrm{MAX}(t)$ (surjectivity suffices; injectivity is neither claimed nor needed).
   - Lemma 2.2 correctly establishes $s \le t \iff \Psi_0$ is UNSAT (Prop. 4.4(3)) and nontriviality $\iff \forall x \in X,\, \Psi_0[C_x \leftarrow \top]$ is SAT (linearity ensures unique leaf occurrence $C_x$, so setting $C_x \leftarrow \top$ shifts the zero-set from $T(\mathbf{c})$ to $T(\mathbf{c}) \setminus \{x\}$, matching Prop. 5.7(3)).
3. **Section 3 (Monotone Tseitin Transformation, Lemma 3.1, `PROOF.md:57-101`) — SOUND.**
   - Iteratively eliminating lowest buried $\wedge$-nodes $u_j = \alpha_j \wedge \beta_j$ ($j = 1, \dots, b$) introduces fresh variables $z_j$ with $\Phi_j = \Phi_{j-1}[u_j \leftarrow z_j] \wedge (\bar z_j \vee \alpha_j) \wedge (\bar z_j \vee \beta_j)$. No buried $\wedge$-node ever contains a previously introduced $\bar z_k$, so every $\Phi_{j-1}$ is strictly monotone in the positive subformula occurrence $u_j$.
   - Checked Lemma 3.1(1): each step replaces $1$ buried $\wedge$-node by $z_j$ and adds $2$ top-level $\wedge$'s, giving $\#_\wedge(\Phi^*) = \#_\wedge(s) + b$, $k^* = \#_\wedge(s) + 1 + b$, $m^* = \#_\wedge(t) + b$, and $k^* - m^* = \#_\wedge(s) - \#_\wedge(t) + 1$.
   - Checked Lemma 3.1(2): verified unsatisfiability, the parenthetical monotonicity remark for unfolding any model of $\Phi'[\ell \leftarrow \top]$ (both when $\ell$ lies outside $u$ and when $\ell$ lies inside $\alpha$ or $\beta$), and all leaf-occurrence minimality cases (a), (b), (c), (d), (c'), (d'). Even when $C_x = \bot$, replacing the leaf occurrence $\ell = C_x$ by $\top$ turns its enclosing disjunction $K_r$ into $\top$, matching clause deletion.
   - Checked Lemma 3.1(3)–(4): leaf-occurrence minimality implies every top-level clause $K_r$ is non-tautological, pairwise distinct as a set of literals (after collapsing repeated identical literals $l \vee l \equiv l$), and indispensable ($\mathcal{F}^* \in \mathrm{MU}$); every $c_i$ (from nonempty left/right subtrees of $v_i$) and every $z_j$ (once positive, twice negative) occurs with both polarities, so $\mathrm{Var}(\mathcal{F}^*) = V^*$.
4. **Section 4 (Tarski's Theorem Lemma 4.1 & Proof of Theorem 1.1(1), `PROOF.md:104-126`) — SOUND.**
   - Self-contained Hall's Marriage Theorem proof of $|\mathcal{F}| \ge |\mathrm{Var}(\mathcal{F})| + 1$ for every $\mathcal{F} \in \mathrm{MU}$ (including the degenerate case $\mathcal{F} = \{\emptyset\}, U = \emptyset$). Applying Lemma 4.1 to $\mathcal{F}^*$ immediately cancels $b + 1$ and yields $\#_\wedge(s) \ge \#_\wedge(t)$ without assuming $(*)$.
5. **Section 5 (Tightness Lemma 5.1 & Separating-Variable Theorem 5.2, `PROOF.md:129-194`) — SOUND.**
   - Lemma 5.1 ($|A| \le |N(A)|$ for every $A \subsetneq \mathcal{F} \in \mathrm{MU}(1)$) follows identically via Hall's theorem.
   - Theorem 5.2 (for $m = |\mathrm{Var}(\mathcal{F})| \ge 1$) is completely self-contained and airtight:
     - Step 1 splits on any $x \in U$, chooses inclusion-minimal preimages $B_0, B_1$ of MU subsets $\mathcal{G}_0 \subseteq \mathcal{F}|_{x=0}, \mathcal{G}_1 \subseteq \mathcal{F}|_{x=1}$ (ensuring $|B_\epsilon| = |\mathcal{G}_\epsilon|$), proves $B_0 \cup B_1 = \mathcal{F}$, $U_0 \cup U_1 = U \setminus \{x\}$, and $|D| = |N(D)| = |U_0 \cap U_1|$ where $D = B_0 \cap B_1 \subsetneq \mathcal{F}$. Subcase 1a ($D = \emptyset$) directly gives separating variable $x$.
     - Step 2 (Subcase 1b, $D \neq \emptyset$) picks an inclusion-minimal nonempty proper tight subset $T \subsetneq \mathcal{F}$ with $W = N(T)$, and proves Claims A–D rigorously (checked edge cases: $\mathcal{F}'' = \{\emptyset\}$ in Claim A and unit-clause $|T| = |W| = 1$ in Claim C both go through verbatim without exceptions!).
     - Step 3 proves $\mathcal{F}_1|_{v^*=0}, \mathcal{F}_2|_{v^*=1} \in \mathrm{MU}(1)$ with no two clauses collapsing under literal deletion (since collapse would give a proper subset $B_1 \subsetneq \mathcal{F}_1$ with $B_1 \cup \mathcal{F}_2$ UNSAT), $|\mathcal{F}_1| = |V_1|$, $|\mathcal{F}_2| = |V_2|$, and full variable coverage $V_1 \setminus \{v^*\}, V_2 \setminus \{v^*\}$.
6. **Section 6 (Proof of Theorem 1.1(2): Lemma 6.1, Base Case, Case A, Case B, `PROOF.md:197-311`) — SOUND.**
   - Lemma 6.1 ($A \wedge C[B] \xrightarrow{*}_\mathsf{s} C[A \wedge B]$ modulo AC) is airtight by structural induction on $C[\square]$.
   - Base case $m^* = 0$ forces $\#_\wedge(s) = \#_\wedge(t) = 0 \implies s =_{\mathrm{AC}} t$ ($0$ steps, covering $n = 1$).
   - Inductive step ($m^* \ge 1$, strong induction on $n = |X|$):
     - **Case A ($v^* = c_i$, `PROOF.md:229-255`):** No $\wedge$-ancestor $v_{i'}$ ($i' \neq i$) can sit above $v_i = L \wedge R$ (else $c_{i'} \in V_1 \cap V_2 = \{c_i\}$); all other maximal non-$\vee$-rooted top-level disjuncts of $t$ lie wholly in $X_1$ or wholly in $X_2$, yielding $t =_{\mathrm{AC}} (L \wedge R) \vee D_1 \vee D_2$ and $s =_{\mathrm{AC}} s_1 \wedge s_2$ (as no $z_j \in V_1 \cap V_2$) with $1 \le |X_1|, |X_2| < n$. Checked exact correspondence $\Phi^*(s_1, t_1) = \mathcal{F}_1|_{c_i=0}$, soundness, nontriviality (relying on zero clause collapse from Theorem 5.2), $\#_\wedge(s_1) = \#_\wedge(t_1)$, and the $\le 2$-step switch assembly (handling empty $D_1$ or $D_2$ cleanly).
     - **Case B ($v^* = z_j$, `PROOF.md:258-311`):** Deleting $z_j$ splits the Tseitin forest cleanly into $T_1^{\mathrm{up}}$ plus $I_1$ trees (in $\mathcal{F}_1$) and $T_1^L, T_1^R$ plus $I_2$ trees (in $\mathcal{F}_2$), giving $s =_{\mathrm{AC}} A_2 \wedge C[u_j]$ (or $C[u_j]$ if $A_2$ empty), $s_2 = A_2 \wedge u_j$, $s_1 = C[w]$, and $t =_{\mathrm{AC}} t_1 \vee t_2$ (no $c_i \in V_1 \cap V_2$). Since $u_j$ is buried (has a $\vee$-ancestor in $S_1$), $|X_1| \ge 1$; since $u_j = \alpha_j \wedge \beta_j$ is binary, $|X_2| \ge 2$; hence $|X_2| < n$ and $|X_1 \cup \{w\}| < n$. Checked nested conjunctions inside $u_j$ and $A_2$: clause count $|\mathcal{F}_2| = p_2 + 2 + 2b_2$, conjunction count $\#_\wedge(s_2) = p_2 + 1 + b_2$, $|V_2| = m_2 + b_2 + 1$, giving $\#_\wedge(s_2) = \#_\wedge(t_2)$ exactly; soundness and nontriviality (via reverse-Tseitin / top-to-bottom monotonic unfolding) hold even with arbitrarily nested conjunctions inside $u_j$. Checked $s_1 = C[w] \to t_1 \vee w$: $\Phi^*(s_1, t_1 \vee w) = \mathcal{F}_1|_{z_j = 0}$ literally, nontriviality at $w$ uses $\Phi^* \setminus \{K_{\mathrm{par}}(z_j)\}$ from Lemma 3.1(3) together with zero clause collapse, and $\#_\wedge(s_1) = \#_\wedge(t_1 \vee w)$ in both $A_2 = \emptyset$ and $A_2 \neq \emptyset$ subcases. (Note also that $u_j$ can never be a direct child of another buried $\wedge$-node $u_k$, since $K_{\mathrm{par}}(z_j) = (\bar z_k \vee z_j)$ would restrict to $\{\bar z_k\}$ in $\mathcal{F}_1|_{z_j=0}$ and subsume $(\bar z_k \vee \alpha_k)$, contradicting $\mathcal{F}_1|_{z_j=0} \in \mathrm{MU}(1)$.) Composing Lemma 6.1 (when $A_2 \neq \emptyset$) with IH derivations under positive context $C[\square]$ and substitution $w \mapsto t_2$ yields $s \xrightarrow{*}_\mathsf{s} t$.

---

## 3. Verification Script, AST Audit, Hygiene & Clean-Room Checks

### 3.1 Execution of `targets/das-strassburger-lmcs12_4_9-conj7_8/verify.py`
Command run: `.venv/bin/python -B -W error -u targets/das-strassburger-lmcs12_4_9-conj7_8/verify.py` (exit code `0`, zero `__pycache__` created):

```text
[1/3] Exhaustive check of Theorem 5.2 on ALL MU(1) CNFs for m = 1, 2, 3...
  m=1: verified all 1 MU(1) CNFs.
  m=2: verified all 8 MU(1) CNFs.
  m=3: verified all 242 MU(1) CNFs.
[2/3] Exhaustive check of Theorem 1.1 on ALL linear terms for n = 1..5...
  n=1: terms=1, sound_NT=1, strict_fail=0, eq_cases=1, verified_1step_switches=0
  n=2: terms=2, sound_NT=2, strict_fail=0, eq_cases=2, verified_1step_switches=0
  n=3: terms=8, sound_NT=14, strict_fail=0, eq_cases=14, verified_1step_switches=6
  n=4: terms=52, sound_NT=202, strict_fail=0, eq_cases=196, verified_1step_switches=176
  n=5: terms=472, sound_NT=5332, strict_fail=0, eq_cases=4912, verified_1step_switches=7616
  TOTAL (n=1..5): sound_NT=5551, eq_verified=5125, switches=7798
[3/3] Targeted boundary, non-switch, trivial, and high-n (up to n=12) tests...
  medial (n=4): sound NT, #_and 2 > 1, MU(2) verified.
  Das-Strassburger Eq. (1.7) (n=10): sound NT, #_and 6 > 4, Tseitin deficiency=3 verified.
  supermix (n=4): sound but trivial, #_and 1 < 2 (confirms nontriviality necessary).
  nested-u_j Case B test (n=8, #_and=5): verified 3 switch steps.
  deep alternating test (n=12, #_and=6): verified 5 switch steps.
  no-leaf Case A+B test (n=12, #_and=7): verified 6 switch steps.
ALL VERIFICATIONS PASSED.
```

### 3.2 Independent AST Audit of `verify.py`
Performed via `/tmp/audit_das/cleanroom_audit.py` and `/tmp/audit_das/check_details.py`:
- **Imports:** `['from itertools import combinations,product']`.
- **Banned constructs:** `0` `float`/`complex` constants, `0` `Decimal`/`Fraction`, `0` `Div`/`FloorDiv`/`Mod`/`Pow` across all `BinOp`/`AugAssign`/`UnaryOp` nodes, `0` `divmod`/`pow`/`round`/`eval`/`exec`/`compile`/`__import__`.
- **Disclosed exact-integer bitmask & Python `set` operations (`53` total across `BinOp` + `AugAssign` + `UnaryOp`):**
  - `11` Python `set` `&`/`|` operations (lines `115, 189, 216, 334 [×2], 342, 363, 391, 421, 434, 551`).
  - `42` exact-integer bitmask operations (`23` total `BitAnd` minus `7` `set` = `16` int `&`; `7` total `BitOr` minus `4` `set` = `3` int `|`; `1` `AugAssign` `|=`; `9` `LShift` `<<`; `10` `RShift` `>>`; `3` `UnaryOp` `Invert` `~`; at lines `98, 101, 102, 120, 122, 129, 132, 134, 135, 136, 275, 276, 277, 279, 280, 281, 505, 511, 585, 589, 591, 592, 652`) — all strictly exact integer truth-table/subset bitmasks.

### 3.3 Hygiene of `TARGET.md` and `PROOF.md`
- `tools.gen_index.parse_target_md(Path("targets/das-strassburger-lmcs12_4_9-conj7_8/TARGET.md"))` parses cleanly (`status: 'candidate'`, flat YAML string `source:`, flat list `identifiers: ['doi:10.2168/LMCS-12(4:9)2016', 'lmcs:2621', 'hal:hal-01422611']`).
- `TARGET.md`: `dd=2` (even), `single=158` (even), `esc=0`, zero custom macros, zero `file://`/`notes/`/`## Literature Check`/body-telemetry leaks.
- `PROOF.md`: `dd=40` (even), `single=2448` (even), `esc=0`, zero custom macros, zero `file://`/`notes/`/`## Literature Check`/telemetry leaks; accurate `## Scope and Non-Claims`.

### 3.4 Independent Zero-Shared-Code Clean-Room Checks
- `CLEANROOM_EXAMPLE_5VAR: sound=True triv_vars=[1, 2, 3, 4] (0=a)` — verified `a & (b | c) & (d | e) -> a | (b & e) | (c & d)` is sound with `#_\wedge = 2 = 2` and non-switch-derivable, and is **trivial** at all four variables $b, c, d, e$ (confirming nontriviality is essential).
- `CLEANROOM_EXHAUSTIVE_n=1..4` — independently generated all AC-distinct constant-free negation-free linear terms via cotrees/relation webs and checked full BFS switch-reachability (`n=1: 1`, `n=2: 2`, `n=3: 14`, `n=4: 202` sound nontrivial pairs including `6` non-$(*)$ medial pairs): every non-$(*)$ pair strictly satisfied `#_\wedge(s) > #_\wedge(t)`, and every `#_\wedge(s) = #_\wedge(t)` pair satisfied $(*)$ and was switch-derivable.
- `CLEANROOM_EQ17_MU3: m=4 m*=8 k*=11 is_mu=True` — independently verified that Das–Straßburger Eq. (1.7) ($n = 10$) produces an exact `MU(3)` Tseitin CNF.

---

## 4. Minor Non-Blocking Notes

None of the following affect soundness or the `PASS` verdict:

1. **`PROOF.md:317` (Remark 2, $O(n^3)$ bound precision):** States that $(\#_\wedge, e_\wedge) \in \{0, \dots, n-1\} \times \{0, \dots, \binom{n}{2}\}$ strictly decreases, yielding $\ell \le n \binom{n}{2}$. Strictly speaking the full product has $n(\binom{n}{2} + 1)$ pairs; the stated bound $\ell \le n \binom{n}{2}$ holds cleanly (in fact $\ell \le (n - 1)\binom{n}{2}$) because the only reachable pair with $\#_\wedge = 0$ is $(0, 0)$ while $\#_\wedge \ge 1 \implies e_\wedge \ge 1$, leaving at most $1 + (n - 1)\binom{n}{2}$ reachable pairs.
2. **`verify.py:617–633` (Eq. (1.7) coverage):** Checks `len(cl_17) - ms_17 == 3` without invoking `is_cnf_mu` on `cl_17` (our clean-room check confirmed `is_cnf_mu = True`, `m* = 8, k* = 11`, exact `MU(3)`).
3. **VoR date/license nuance:** Episciences landing page (`https://lmcs.episciences.org/2621`) records `Published on: April 27, 2017` (`Accepted on: December 28, 2016`, `arXiv:1610.08772v4`, arXiv non-exclusive license), whereas the compiled VoR PDF lists `Published Dec. 28, 2016` (p. 1) and `CC BY-ND 2.0` (p. 27).

---

## 5. Final Verdict

**`PASS`** — Theorem 1.1 (the stronger form dropping $(*)$) and Corollary 1.2 (Conjecture 7.8 of Das & Straßburger, *LMCS* **12**(4:9) 2016) are completely proved with zero logical gaps, exact primary-source fidelity, clean pure-integer computational verification (`verify.py` exit `0`, AST clean with disclosed bitmask/set ops), and full independent clean-room confirmation.
