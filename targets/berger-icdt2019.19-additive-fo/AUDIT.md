# Independent Blind Adversarial Audit (Pass 2): `berger-icdt2019.19-additive-fo`

- **Target:** [TARGET.md](TARGET.md) (`33` lines)
- **Proof audited (Pass 2):** [PROOF.md](PROOF.md) (`174` lines; revised on `L64`, `L98`, `L120`, `L150`)
- **Verifier audited:** [verify.py](verify.py) (unchanged; `sha8=72e468b4`, `sha64=72e468b4193ace622cdcebb7c117b0cfed41da7eb3e9d7131308e4c84122aec1`, `1047` lines, `11298` AST nodes)
- **Primary source verified:** Gerald Berger, Martin Otto, Andreas Pieris, Dimitri Surinx, and Jan Van den Bussche, *"Additive First-Order Queries"*, in Pablo Barcelo and Marco Calautti (eds.), *22nd International Conference on Database Theory (ICDT 2019)*, *LIPIcs* Vol. **127**, Article No. **19**, pp. 19:1–19:14, 2019 (`doi:10.4230/LIPIcs.ICDT.2019.19`; compiled VoR PDF `509,604` B, `14` pp., SHA-256 `1a6028ec304a8574ee363cbf71d9611d9cb95d55b0fb4ef18c40a63fb1e65426`).
- **Verdict (Pass 2):** **`PASS`** — **`0` blockers** (both Pass-1 blockers at `L98` and `L64` and Nits 1–2 at `L120` and `L150` cleanly resolved with zero regressions; `0` blockers in [verify.py](verify.py)), **`1` optional non-blocking nit** (Pass-1 Nit 3).

---

## 1. Executive Summary

The main proof of **Theorem 1** in [PROOF.md](PROOF.md) — proving Berger et al.'s Section 7, Item 2 conjecture (p. 19:13) that bounded-arity $\mathrm{GF}$ additivity is in $\mathrm{ExpTime}$ for every fixed maximum relation arity $a \ge 1$ and $\mathrm{ExpTime}$-complete for every fixed $a \ge 2$ (over both finite and unrestricted instances, for arbitrary free-variable counts $m \ge 0$) — is **mathematically sound and airtight in its core construction**:

- **Step 1 (Section 2):** Observing that under $\varphi_{\mathrm{cons}}$, clause $\chi$ already forces $R_i(\bar{x})^+ \equiv R_i(\bar{x})$ eliminates all disjunctive guards and the $2^{O(|\varphi|)}$ blowup of Section 5.2 (p. 19:11). Adding the fresh unary predicate $U \leftrightarrow U_1 \lor U_2$ cleanly eliminates all equality guards without quantifying over isolated elements outside $\mathrm{adom}(\mathcal{A}_1 \cup \mathcal{A}_2)$. Claim 1 and Lemma 1 are verified from first principles.
- **Step 2 (Section 3.2):** Linear-size Scott normal form (Stage 2A) followed by quotient/substructure enumeration $(\sim, \mathcal{M}_0, \beta)$ on $C_0$ and constant-subset splitting to $\Psi_{C_0}$ on $M' = \mathrm{dom}(\mathcal{M}) \setminus C_0$ (Stage 2B) produces a strict, constant-free $\mathrm{GF}$ sentence of max arity $\le a$ and polynomial size $O(n^{a+1})$ symbols ($O(n^{a+1}\log n)$ bits), preserving finite satisfiability (FMP via Grädel 1999 [9]) and yielding total time $2^{O(n^{a+1}\log n)} \in \mathrm{ExpTime}$ (via Grädel & Walukiewicz 1999 [10], cited on p. 19:10).
- **Verifier ([verify.py](verify.py)):** Passes deterministically (`PYTHONHASHSEED=1,2`, `RC=[0,0]`, byte-identical stdout, `0` `__pycache__`), satisfies every pure-integer/AST purity requirement, and contains **0** tautological stubs or blockers.

However, a line-by-line check identified **two literally false statements** in [PROOF.md](PROOF.md) that should be fixed before acceptance:
1. **[PROOF.md](PROOF.md#L98) (Section 3.1):** Claims that *"if $\mathrm{free}(\varphi)$ is guarded by some atomic formula $\alpha(\bar{x})$ ... then $\varphi$ is additive iff $\varphi_{\mathrm{ct}} \land \exists\bar{x}\,(\alpha(\bar{x}) \land \neg(\varphi^* \leftrightarrow \varphi^\lor))$ is unsatisfiable"*. Under the standard meaning of "$\mathrm{free}(\varphi)$ is guarded by $\alpha$" ($\mathrm{free}(\varphi) \subseteq \mathrm{var}(\alpha)$), this `iff` is **false** for $\varphi(x_1, x_2) = \neg R(x_1, x_2)$ with $\alpha = R(x_1, x_2)$ (and even when $\varphi \models \alpha$, the equality case $\alpha = (x_1 = x_2)$ is missed).
2. **[PROOF.md](PROOF.md#L64) (Section 2):** Claims *"$\mathrm{free}(\varphi^*) = \mathrm{free}(\varphi^k) = \mathrm{free}(\varphi)$, since substituting $z$ for $y$ in $\exists y\,((y = z) \land \psi)$ preserves $z$ as free and removes $y$"*. This equality is **false** whenever $y, z \notin \mathrm{free}(\psi)$ (e.g., $\varphi(z) = \exists y\,((y = z) \land \exists w\,(R(w, w) \land R(w, w)))$ gives $\mathrm{free}(\varphi^*) = \emptyset \subsetneq \{z\} = \mathrm{free}(\varphi)$).

Both fixes are 1–2 lines in [PROOF.md](PROOF.md) with zero impact on Theorem 1's core argument or [verify.py](verify.py).

---

## 2. Primary-Source & Literature Verification

Checked directly against the compiled published VoR PDF of Berger et al. (*ICDT 2019*, *LIPIcs* **127**, Article 19, `14` pp., `509,604` B, SHA-256 `1a6028ec304a8574ee363cbf71d9611d9cb95d55b0fb4ef18c40a63fb1e65426`):

- **Metadata & license (VoR p. 19:1 text + page image):** Title (*"Additive First-Order Queries"*), exact author names and order (`Gerald Berger`, `Martin Otto`, `Andreas Pieris`, `Dimitri Surinx`, `Jan Van den Bussche`), editors (`Pablo Barcelo` and `Marco Calautti`), venue (*22nd International Conference on Database Theory (ICDT 2019)*, *LIPIcs* Vol. 127, Article No. 19, pp. 19:1–19:14, 2019), DOI `10.4230/LIPIcs.ICDT.2019.19`, and footer (`Creative Commons License CC-BY`, no version digit printed) all match [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md) verbatim.
- **Verbatim conjecture (VoR p. 19:13, Section 7 *Conclusion*, Item 2):**
  > 2. Our reduction from additivity to unsatisfiability for GF formulas is exponential. However, the GF formula that is produced has exponential length only to get rid of disjunctive guards. If disjunctive guards would be allowed, the reduction would be polynomial and would preserve bounded arity. We conjecture that additivity for GF formulas of bounded arity is actually in ExpTime, and plan to investigate this in the near future.

  Matches [TARGET.md](TARGET.md#L15) verbatim and [PROOF.md](PROOF.md#L4) verbatim.
- **Definitions & cited results:** Verified directly in VoR PDF:
  - Positive-arity schemas (no nullary relations), nonempty instances, active-domain FO with equality and without constants (Section 2, pp. 19:2–19:3);
  - Verbatim additivity definition (Section 3, p. 19:3);
  - Verbatim $\mathrm{GF}$ syntax (Section 5.1, p. 19:9);
  - Proposition 16 (p. 19:9) and `ExpTime`-hardness note for bounded arity (p. 19:2);
  - Section 5.2 complexity bound $2^{O(n)\cdot 2^{a\log a}}$ citing [10] = Grädel & Walukiewicz (*LICS 1999*, pp. 45–54) (pp. 19:10, 19:14), Grädel (*JSL* **64**(4):1719–1742, 1999, [9]) for `ExpTime`-hardness ($a \ge 2$) and FMP (pp. 19:2, 19:12 Remark, 19:14), and $\varphi^+, \varphi^\lor, \varphi_{\mathrm{cons}}, \psi_k, \chi$ (pp. 19:11–19:12).
- **Prior-art check:** Independent web search (`2019–2026`) found no published journal version, thesis, or follow-up paper resolving Section 7, Item 2.

---

## 3. Line-by-Line Mathematical Audit of [PROOF.md](PROOF.md)

1. **Section 1 ([PROOF.md](PROOF.md#L10-L24), Preliminaries, Theorem 1, lower bound):**
   - Empty-schema edge case ($\mathbf{S} = \emptyset$, vacuously additive in $O(1)$ time), $\top/\bot$ elimination inside pure $\mathrm{GF}$ (using $\forall x\,(U(x) \to U(x))$ at sentence level and $\alpha \lor \neg\alpha$ inside guards), and `ExpTime` convention $\bigcup_{c \ge 1}\mathrm{DTIME}(2^{n^c})$ all check out.
   - Carefully distinguishes $a = 1$ (`ExpTime` membership only, no hardness claim) from $a \ge 2$ (`ExpTime`-complete via Proposition 16 and Grädel [9], preserving max arity $\max(a, 1) = a$). **Sound.**
2. **Section 2 ([PROOF.md](PROOF.md#L26-L91), Step 1 linear-size pure-$\mathrm{GF}$ reduction):**
   - $\varphi_{\mathrm{ct}} = \varphi_{\mathrm{cons}} \land \theta$: every conjunct is a strict relation-guarded $\mathrm{GF}$ sentence over $\mathbf{S}^+$ of max arity $\le a$ and size $O(|\mathbf{S}|\cdot a^2)$ (checked $n_i = 1$ vs $n_i \ge 2$ in $\psi_k$).
   - **Claim 1:** Verified both directions ($\Rightarrow$ and $\Leftarrow$); nonemptiness of $\mathcal{A}_1, \mathcal{A}_2$ follows from $\exists x\, U_k(x)$, $\psi_k$, $\chi$, and $U_1 \cap U_2 = \emptyset$; isolated elements in $\mathrm{dom}(\mathcal{M}) \setminus U^{\mathcal{M}}$ are handled explicitly. **Airtight.**
   - Translations $\varphi^*$ and $\varphi^k$: verified all four equality-guard cases ($\bar{y} = \emptyset$; $u = v = y$; $\{u, v\} = \{y, z\}$ with $z \neq y$; $\bar{y} = (y_1, y_2)$) are exhaustive under $\mathrm{GF}$'s $\bar{y} \subseteq \mathrm{var}(\alpha)$ requirement, and verified pre-uniquifying bound variables prevents variable capture and keeps AST size $O(|\varphi|)$ / $O(|\varphi|\cdot a)$ and bit-length $O(|\varphi|\log|\varphi|)$ / $O(|\varphi|\cdot a\log|\varphi|)$. (See **Blocker 2** for the inaccurate parenthetical $\mathrm{free}(\varphi^*) = \mathrm{free}(\varphi)$ at `L64`.)
   - **Lemma 1:** Verified structural induction on $\eta^*$ and $\eta^k_{\mathrm{in}}$ across base cases, Boolean connectives, relation-guarded quantifiers (including $\bar{y} = \emptyset$ and closed $\bar{y} = \mathrm{var}(R_i(\bar{z}))$), and all four equality-guard cases, plus $m = 0$ and finite vs. unrestricted equisatisfiability. **Airtight.**
3. **Section 3.1 ([PROOF.md](PROOF.md#L96-L98), Immediate cases):**
   - $m = 0$: $\Phi$ is directly a constant-free pure-$\mathrm{GF}$ sentence of size $O(|\varphi|\cdot a + |\mathbf{S}|\cdot a^2)$ and max arity $\le a$, giving $2^{O(n)\cdot a^a} \in \mathrm{ExpTime}$ and FMP. **Airtight.**
   - Guarded queries (`L98`): **Blocker 1** (detailed in Section 5).
4. **Section 3.2 ([PROOF.md](PROOF.md#L100-L166), General arbitrary-$m$ $\mathrm{GF}$ formulas):**
   - **Stage 2A (Scott normal form, `L104–L123`):** Verified $\bar{z} = \mathrm{var}(\alpha) \setminus \bar{y}$ is disjoint from $\bar{y}$ with $|\bar{z}| + |\bar{y}| = |\mathrm{var}(\alpha)| \le a$, $\mathrm{free}(\eta') = \mathrm{free}(\eta) \subseteq \mathrm{var}(\alpha)$, guardedness and equivalence of $\delta^+_\psi \land \delta^-_\psi$, $|\mathbf{S}_{\mathrm{all}}| = O(n)$, $|\mathcal{D}| + |\mathcal{B}| = O(n)$, and max arity $\le a$. **Airtight** (see Nit 1 for `|_\beta` notation on `L120`).
   - **Stage 2B (Quotient/substructure guessing & constant elimination, `L125–L166`):**
     - Verified triple count $\le m^m \cdot 2^{|\mathbf{S}_{\mathrm{all}}|\cdot m^a} \cdot 2^{|\mathcal{B}|} \le 2^{O(n^{a+1})}$ and per-triple $\mathcal{M}_0$ check $O(n^{a+1})$.
     - Verified Case $M' = \emptyset$ handles $\mathrm{dom}(\mathcal{M}) = C_0$ directly in $O(n^{a+1})$ time (preserving finiteness).
     - Verified Case $M' \neq \emptyset$: $|\mathbf{S}_{C_0}| \le |\mathbf{S}_{\mathrm{all}}|\cdot(m+1)^a = O(n^{a+1})$, max arity $\le a$; verified every clause group (1)–(4) of $\Psi_{C_0}$ for strict constant-free $\mathrm{GF}$ guardedness, repeated variables in $\alpha$, unary-only ($a = 1$) orphaned $c \in U_k^{\mathcal{M}_0}$ yielding empty disjunction $\bot$, $\bar{z}' = \emptyset$ vs $\bar{z}' \neq \emptyset$, $\bar{y}' = \emptyset$ vs $\bar{y}' \neq \emptyset$, and $\beta(\psi) = \top/\bot$.
     - **Claim 2:** Independently verified every size bound ($O(n^{a+1})$ symbols, $O(n^{a+1}\log n)$ bits, since each AST node of $\Gamma$ enters at most one $\eta'_\psi$ and $\rho_z, \rho_y$ jointly range over $(|C_0|+1)^{|\mathrm{var}(\alpha)|} \le (m+1)^a$ maps), exact bijection between structures $\mathcal{M}$ on $C_0 \sqcup M'$ extending $\mathcal{M}_0$ and $\mathbf{S}_{C_0}$-structures $\mathcal{M}'$ on $M'$ (preserving finiteness), FMP transfer via Grädel [9], and total runtime $2^{O(n^{a+1})} \cdot 2^{O(n^{a+1}\log n)\cdot 2^{a\log a}} = 2^{O(n^{a+1}\log n)} \in \mathrm{ExpTime}$ for every fixed $a \ge 1$ via Grädel & Walukiewicz [10]. **100% airtight.**

---

## 4. Mechanized Verification & Hygiene Audit

- Executed `.venv/bin/python -u -B -W error targets/berger-icdt2019.19-additive-fo/verify.py` with `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`:
  - `RC=[0, 0]`, `DET=True` (byte-identical stdout), `0` `__pycache__`.
  - Verified `sha64=72e468b4193ace622cdcebb7c117b0cfed41da7eb3e9d7131308e4c84122aec1` (`sha8=72e468b4`), `1047` lines, `11298` AST nodes — exact match with [TARGET.md](TARGET.md#L33) and [PROOF.md](PROOF.md#L6).
  - Output:
    ```text
    SUITE1_PASS tests=22 pairs=8481
    SUITE2_PASS neg_eq_isolated=True bad_struct_rejected=6 chi_needed=True
    SUITE3_PASS scott_c0_bp_cases=4 phi_ct_split=True roundtrip=True neg_flip=True
    ALL_CHECKS_PASSED ast_nodes=11298
    ```
- Full inspection of all `1047` lines of [verify.py](verify.py): pure-integer stdlib imports `ast`, `signal`, `sys` only; zero `ImportFrom`, `random`, `float`, `complex`, `/`, `//`, `**`, `pow`, `eval`, `exec`, `input`, `sys.argv`; single `open(__file__)`; `signal.alarm(30)`; hardened `_ast_self_audit()`; genuine tests and negative controls across all three suites with zero tautological stubs.
- Hygiene lint on [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), and [verify.py](verify.py): `0` raw TeX source references, `0` absolute host paths, `0` local file-URI links, `0` stray at-signs, `0` internal pipeline leaks, balanced `$` (`1482` / `110`, even) and `$$` (`14` / `0`, even).

---

## 5. Blockers (Must Fix Before `PASS`)

### Blocker 1 — Literally false `iff` for guarded queries in Section 3.1 ([PROOF.md](PROOF.md#L98))
- **Location:** [PROOF.md](PROOF.md#L98).
- **Issue:** Section 3.1 states:
  > *"Similarly, if $\mathrm{free}(\varphi)$ is guarded by some atomic formula $\alpha(\bar{x})$ (so $m \le a$, e.g., queries returning guarded tuples as discussed on p. 19:2), then $\varphi$ is additive iff $\varphi_{\mathrm{ct}} \land \exists\bar{x}\,(\alpha(\bar{x}) \land \neg(\varphi^* \leftrightarrow \varphi^\lor))$ is unsatisfiable — again a pure, constant-free $\mathrm{GF}$ sentence of size $O(n\cdot a^2)$ and max arity $\le a$ (since $\alpha(\bar{x})$ implies $\bigwedge_i U(x_i)$ under $\varphi_{\mathrm{ct}}$, or using $U(x_1)$ if $\alpha$ is $x_1 = x_1$)."*

  In $\mathrm{GF}$ terminology (including VoR p. 19:9), *"$\mathrm{free}(\varphi)$ is guarded by $\alpha(\bar{x})$"* means only $\mathrm{free}(\varphi) \subseteq \mathrm{var}(\alpha)$, under which the stated `iff` is **false**: take $\mathbf{S} = \{R/2\}$, $\varphi(x_1, x_2) := \neg R(x_1, x_2)$, and $\alpha(x_1, x_2) := R(x_1, x_2)$. Then $\varphi$ is **not** additive (on $\mathcal{A}_1 = \{R(0,0)\}, \mathcal{A}_2 = \{R(1,1)\}$, $(0,1) \in \varphi(\mathcal{A}_1 \cup \mathcal{A}_2) \setminus (\varphi(\mathcal{A}_1) \cup \varphi(\mathcal{A}_2))$), yet on every $\mathcal{M} \models \varphi_{\mathrm{ct}}$ and every $(d_1, d_2) \in R^{\mathcal{M}}$ both $\varphi^*(d_1, d_2)$ and $\varphi^\lor(d_1, d_2)$ are false, making $\varphi_{\mathrm{ct}} \land \exists x_1, x_2\,(R(x_1, x_2) \land \neg(\varphi^* \leftrightarrow \varphi^\lor))$ **unsatisfiable**. Furthermore, even when $\varphi(\bar{x}) \models \alpha(\bar{x})$, if $\alpha$ is the equality atom $x_1 = x_2$ ($m = 2$), $\alpha$ does *not* imply $U(x_1) \land U(x_2)$ under $\varphi_{\mathrm{ct}}$ and is not covered by *"if $\alpha$ is $x_1 = x_1$"*.
- **Minimal fix:** Replace the sentence at [PROOF.md](PROOF.md#L98) to require that $\varphi(\bar{x})$ **entails** a relation guard $\alpha(\bar{x})$ (e.g., $\varphi(\bar{x}) = \alpha(\bar{x}) \land \psi(\bar{x})$ for a relation atom $\alpha \in \mathbf{S}$ with $\mathrm{var}(\alpha) = \bar{x}$ — queries returning guarded tuples as on p. 19:2 — so tuples outside $\alpha^{\mathcal{M}}$ make both $\varphi^*$ and $\varphi^\lor$ false, and $\alpha(\bar{x})$ implies $\bigwedge_i U(x_i)$ under $\varphi_{\mathrm{ct}}$); separately note that for any $1$-variable formula ($m = 1$), $\varphi_{\mathrm{ct}} \land \exists x_1\,(U(x_1) \land \neg(\varphi^* \leftrightarrow \varphi^\lor))$ works directly (and for $\varphi \models (x_1 = x_2)$, substituting $x_2 \mapsto x_1$ and guarding with $U(x_1)$ works).

### Blocker 2 — Literally false free-variable equality $\mathrm{free}(\varphi^*) = \mathrm{free}(\varphi)$ ([PROOF.md](PROOF.md#L64))
- **Location:** [PROOF.md](PROOF.md#L64) (end of *Size and syntax check*).
- **Issue:** The parenthetical asserts:
  > *"(Note $\mathrm{free}(\varphi^*) = \mathrm{free}(\varphi^k) = \mathrm{free}(\varphi)$, since substituting $z$ for $y$ in $\exists y\,((y = z) \land \psi)$ preserves $z$ as free and removes $y$.)"*

  This is **false** when $y, z \notin \mathrm{free}(\psi)$: for the valid $\mathrm{GF}$ formula $\varphi(z) := \exists y\,((y = z) \land \exists w\,(R(w, w) \land R(w, w)))$, we have $\mathrm{free}(\varphi) = \{z\}$, whereas $\varphi^* = \exists w\,(R(w, w) \land R(w, w))$ has $\mathrm{free}(\varphi^*) = \emptyset \subsetneq \{z\}$. (This does not break Lemma 1 or Stage 2, because $\mathrm{free}(\varphi^*) \subseteq \mathrm{free}(\varphi)$, $\varphi^k$ explicitly conjoins $\bigwedge_{x \in \mathrm{free}(\varphi)} U_k(x)$, and $\Phi(\bar{x})$ explicitly conjoins $\bigwedge_{i=1}^m U(x_i)$.)
- **Minimal fix:** Change the parenthetical at [PROOF.md](PROOF.md#L64) to state $\mathrm{free}(\eta^*) \subseteq \mathrm{free}(\eta)$ and $\mathrm{free}(\eta^k_{\mathrm{in}}) \subseteq \mathrm{free}(\eta)$ (hence $\mathrm{free}(\varphi^*) \subseteq \mathrm{free}(\varphi) = \mathrm{free}(\varphi^k)$ and $\mathrm{free}(\Phi) = \mathrm{free}(\varphi)$), noting that Lemma 1's valuations on $\mathrm{free}(\eta)$ still cover $\mathrm{free}(\eta^*)$ and $\mathrm{free}(\eta^k_{\mathrm{in}})$ (or alternatively emit $(z = z) \land \psi^*[z/y]$ in Case 3 if exact equality is desired).

---

## 6. Non-Blocking Nits

1. **Notation consistency in Stage 2A item (3) ([PROOF.md](PROOF.md#L120)):** Write $\mathcal{M} \models \delta^+_\psi|_\beta \land \delta^-_\psi|_\beta$ (matching `|_\beta` in items (1) and (4)), since $\eta'$ inside $\delta^\pm_\psi$ may contain Boolean variables $b_\theta$ from nested closed subformulas (Stage 2B already applies $\beta$ inside $\mathrm{tr}_{C_0}$ at [PROOF.md](PROOF.md#L144)).
2. **Parenthesization typo in Stage 2B item (1) ([PROOF.md](PROOF.md#L150)):** Change $\mathrm{tr}_{C_0}(\bigwedge U_1 \lor \bigwedge U_2)[\rho]$ to $\mathrm{tr}_{C_0}\bigl((\bigwedge U_1 \lor \bigwedge U_2)[\rho]\bigr)$.
3. **AST self-audit hardening ([verify.py](verify.py#L21)):** `_ast_self_audit()` already bans `float`/`complex` constants and [verify.py](verify.py) never calls `float()`/`complex()`, but adding `"float"` and `"complex"` to `banned_calls` would also mechanically prohibit constructor calls like `float(1)` (optional; no edit to [verify.py](verify.py) required).

---

## 7. Pass-2 Re-Audit Addendum — **`PASS`** (`0` blockers, `1` optional nit)

Full blind re-audit of the revised [PROOF.md](PROOF.md) (`174` lines), [TARGET.md](TARGET.md) (`33` lines), and unchanged [verify.py](verify.py) (`1047` lines) confirms that **both Pass-1 blockers and Nits 1–2 have been cleanly and rigorously resolved**, with zero regressions:

1. **Pass-1 Blocker 1 resolved ([PROOF.md](PROOF.md#L98)):** Section 3.1 now explicitly requires that $\varphi(\bar{x})$ **entails** a relation guard $\alpha(\bar{x})$ over $\mathbf{S}$ with $\mathrm{var}(\alpha) = \{x_1, \dots, x_m\}$, proving that tuples in $U^{\mathcal{M}}$ outside $\alpha^{\mathcal{M}}$ falsify both $\varphi^*$ and $\varphi^\lor$ (eliminating the Pass-1 $\neg R(x_1, x_2)$ counterexample) and that $\alpha(\bar{x})$ implies $\bigwedge_i U(x_i)$ under $\varphi_{\mathrm{ct}}$, while separately and accurately handling $m = 1$ (guard $U(x_1)$) and $m = 2$ with $\varphi(\bar{x}) \models (x_1 = x_2)$ (substituting $x_2 \mapsto x_1$ and guarding with $U(x_1)$). **100% airtight.**
2. **Pass-1 Blocker 2 resolved ([PROOF.md](PROOF.md#L64)):** The parenthetical now accurately states $\mathrm{free}(\eta^*) \subseteq \mathrm{free}(\eta)$ and $\mathrm{free}(\eta^k_{\mathrm{in}}) \subseteq \mathrm{free}(\eta)$ for every subformula $\eta$ (explicitly noting strict inclusion in Case 3 when $y, z \notin \mathrm{free}(\psi)$), yielding $\mathrm{free}(\varphi^*) \subseteq \mathrm{free}(\varphi) = \mathrm{free}(\varphi^k)$ and $\mathrm{free}(\Phi) = \mathrm{free}(\varphi)$, with Lemma 1's valuations on $\mathrm{free}(\eta)$ always covering $\mathrm{free}(\eta^*)$ and $\mathrm{free}(\eta^k_{\mathrm{in}})$. **100% airtight.**
3. **Pass-1 Nits 1–2 resolved ([PROOF.md](PROOF.md#L120), [PROOF.md](PROOF.md#L150)):** `L120` now writes $\delta^+_\psi|_{\beta} \land \delta^-_\psi|_{\beta}$, and `L150` fixes the parenthesization to $\mathrm{tr}_{C_0}\bigl((\bigwedge U_1 \lor \bigwedge U_2)[\rho]\bigr)$.
4. **Verifier & hygiene verification:**
   - [verify.py](verify.py) is byte-identical to Pass 1 (`sha8=72e468b4`, `sha64=72e468b4193ace622cdcebb7c117b0cfed41da7eb3e9d7131308e4c84122aec1`, `1047` lines, `11298` AST nodes; optional Nit 3 intentionally untouched to avoid SHA churn); re-executed via `.venv/bin/python -u -B -W error`, `RC=0`, `ALL_CHECKS_PASSED`, `0` `__pycache__`.
   - Zero raw TeX source references, zero absolute host paths, zero local file-URI links, zero stray at-signs, zero internal pipeline leaks, and balanced `$` (`1516` / `110`, even) and `$$` (`14` / `0`, even) across [PROOF.md](PROOF.md) and [TARGET.md](TARGET.md).

- **Final Pass-2 Verdict:** **`PASS`** (`0` blockers, `1` optional non-blocking nit — Pass-1 Nit 3).
