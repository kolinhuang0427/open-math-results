# Blind Pro Audit: `targets/diaconescu-metcalfe-schnueriger-lmcs2018-real-valued-modal/`

- **Verdict:** **`PASS`** (`0` blockers, `1` minor non-blocking nit)
- **Audited files:** [TARGET.md](TARGET.md), [PROOF.md](PROOF.md), [verify.py](verify.py) (strictly blind to internal notes, scratch directories, and prior board messages)
- **Primary published sources independently verified verbatim:**
  1. **Compiled LMCS 2018 VoR PDF:** Denisa Diaconescu, George Metcalfe, and Laura Schnüriger, *"A Real-Valued Modal Logic"*, *Logical Methods in Computer Science* **14**(1:10), pp. 1–27 (submitted Jun. 12, 2017; published Jan. 23, 2018; `doi:10.23638/LMCS-14(1:10)2018`, `https://lmcs.episciences.org/3706/pdf`; SHA-256 `9775b0b5c111e2b7fcc511d7c39d961dcdee62daa0ec4a51d893360ebff00e99`). Checked pp. 1–6 (§1, §§2.1–2.2, Fig. 1, Lemma 2.1), pp. 16–18 (Thm. 3.8, Fig. 3, Fig. 4), and pp. 25–27 (Thms. 4.12–4.13, §5 verbatim conjecture, References, and p. 27 CC BY-ND 4.0 license footer).
  2. **Prior-art check (2018–2026, `0` OpenAlex credits):** Checked Filip Jankovec & Wolfgang Poiger, *"Pointed Modal Abelian Logic, Algebraically"* (AiML 2026, *EPTCS* 447, pp. 518–531, `arXiv:2606.31882v1`, June 30, 2026; fetched via `tools/arxiv_fetch.py`), Christophe Lucas & Matteo Mio (LMCS 18(1:32), 2022, modal Riesz spaces with linear expectation modality), and Hamzeh Mohammadi (BSL 2024, linear extension $\mathrm{LK(A)}$ adding $D(\varphi \vee \psi) \to D\varphi \vee D\psi$). None preempts finitary completeness of point-free full $\mathrm{K(A)}$; notably, Jankovec & Poiger (June 2026, §5 p. 529/p. 12) explicitly confirm that algebraic/relational completeness for point-free modal Abelian logic remains open for future work.

---

## 1. Primary-Source Alignment & Scope Verification

- **Metadata & bibliography:** Title, author spelling/order (`Denisa Diaconescu, George Metcalfe, and Laura Schnüriger`), venue (`LMCS 14(1:10), pp. 1–27`), dates (`2018-01-23`), precursor (`AiML 2016, pp. 236–251`), DOI (`10.23638/LMCS-14(1:10)2018`), VoR PDF SHA-256 (`9775b0b5...`), and license (`CC BY-ND 4.0`, verified on p. 1 and p. 27 footer `https://creativecommons.org/licenses/by-nd/4.0/`) all match the compiled VoR PDF exactly.
- **Verbatim §5 (pp. 25–26) conjecture quote:** Character-for-character exact match between [TARGET.md](TARGET.md) and the compiled VoR PDF pp. 25–26.
- **Figures, semantics, and theorems cited:** Figure 1 (`HA`, p. 4), §2.2 $\mathrm{K(A)}$ semantics (bounded valuations $V : \mathrm{Var} \times W \to [-r, r]$ and $\bigwedge_{\mathbb{R}} \emptyset = \bigvee_{\mathbb{R}} \emptyset = 0$, pp. 4–5), Lemma 2.1 (finite serial models, pp. 5–6), Theorem 3.8 ($\mathrm{coNEXPTIME}$, p. 16), Figure 3 (`K(A_m)`, p. 17), and Theorem 4.13 ($\mathrm{EXPTIME}$, p. 25) all match the VoR PDF exactly.
- **Scope & non-claims:** Accurately states that the proof resolves the first §5 open problem (axiomatization, algebraic semantics $\mathbb{MK(A)}$, and Kripke frame completeness for full $\mathrm{K(A)}$) while leaving complexity optimality ($\mathrm{EXPTIME}$/$\mathrm{coNEXPTIME}$), restricted frame classes, and $\mathrm{K}(\text{\L})$ / Jónsson–Tarski duality open.

---

## 2. Line-by-Line Mathematical Audit of [PROOF.md](PROOF.md)

Every step of [PROOF.md](PROOF.md) was checked from first principles with adversarial stress testing:

1. **Section 1 & Section 2 (Axiom system $\mathrm{C}$, variety $\mathbb{MK(A)}$, $(1) \iff (2) \implies (3)$):**
   - Verified every Hilbert derivation in $\mathrm{C}$: monotonicity/congruence of $\Box$, $\vdash_{\mathrm{C}} \Box\overline{0} \leftrightarrow \overline{0}$ (using substitution instance $(\Box p \to \Box p) \to \overline{0}$ of the $\mathrm{HA}$-theorem $(q \to q) \to \overline{0}$), superadditivity $(\Box\alpha \& \Box\beta) \to \Box(\alpha \& \beta)$, $\Box(n\alpha) \leftrightarrow n\Box\alpha$ for all $n \in \mathbb{N}$, and $\Box(\alpha \wedge \beta) \leftrightarrow (\Box\alpha \wedge \Box\beta)$.
   - Verified Lindenbaum–Tarski quotient $\mathbf{L} \in \mathbb{MK(A)}$ with $[\alpha] \le [\beta] \iff \vdash_{\mathrm{C}} \alpha \to \beta$ and $0 \le [\alpha] \iff \vdash_{\mathrm{C}} \alpha$.
   - Verified Kripke soundness $(2) \implies (3)$: every formula has a finite valuation bound $r_\theta \in \mathbb{R}_0^+$ in any $\mathrm{K(A)}$-model (including dead ends via $\bigwedge_{\mathbb{R}} \emptyset = 0$), and pointwise $\inf$ satisfies $(\mathrm{V1})$–$(\mathrm{V5})$ on both infinite non-empty $R[x]$ and empty $R[x]$.
   - *Independent consistency check:* Verified that the $\mathrm{K(A)}$-valid identity $\Box(x \vee 0) = \Box x \vee 0$ (which appears as axiom `(A3)` of $\mathsf{mAb}$ in Jankovec & Poiger 2026) is indeed already a theorem of $(\mathrm{V1})$–$(\mathrm{V5})$: for any $\ell$-group hom $h : G_{\mathbb{Q}} \to H$ into a chain and $\rho = h \circ \Box$, if $\rho(x^+) > 0$ and $\rho(-x^-) < 0$, then $(\mathrm{P3})$ gives $\rho(x) \ge \rho(x^+) + \rho(-x^-) > \rho(-x^-)$, contradicting $\rho(-x^-) = \rho(x \wedge 0) = \min(\rho(x), 0)$ by $(\mathrm{P5})$.

2. **Section 3, Lemma 1 (Torsion-freeness and divisible hull $G_{\mathbb{Q}}$):**
   - Verified $(u+v) \wedge b \le (u \wedge b) + (v \wedge b)$ for $u, v, b \in G^+$, induction $(na) \wedge (nb) = 0$ for disjoint $a, b \in G^+$, decomposition $x = x^+ - x^-$ with $x^+ \wedge x^- = 0$, torsion-freeness $nx \ge 0 \implies x \ge 0$, lattice scaling $n(x \wedge y) = (nx) \wedge (ny)$, well-definedness of all operations and $\Box(x/n) := (\Box x)/n$ on $G_{\mathbb{Q}}$, transfer of $(\mathrm{V1})$–$(\mathrm{V5})$ with $\mathbb{Q}_{\ge 0}$-homogeneity, and the disjoint positive scaling corollary. Zero gaps.

3. **Section 3, Lemma 2 (Non-Archimedean Hahn–Banach-with-Meet Lemma):**
   - Verified the first-order theory $T$ in $\mathcal{L}_{\mathrm{ord}}(H, G)$ (`DOAG` + $\mathrm{Diag}(H)$ + additivity + lower bounds + $c_z = \underline{\rho(z)}$ + disjoint-pair disjunctions) and that any model $\mathcal{H}' \models T$ yields a non-trivial divisible TOAG $H' \supseteq H$ and an $\ell$-group homomorphism $\psi : G \to H'$ preserving $+, -, \le, \wedge, \vee$ with $\psi \ge \rho$ and $\psi(z) = \rho(z)$.
   - Verified the Fourier–Motzkin criterion for $(\dagger)$ over an arbitrary divisible TOAG $H$ (tracking nonnegative rational multipliers yields $a + \mu z \le t s^*$ and $\rho(a) + \mu \rho(z) > 0$, contradicting $(\star)_S$, including the edge cases $\ell = 0$ and all $\lambda_x = 0$).
   - Verified the base case $S = \emptyset$ for all three signs of $\mu$, rescaling $\mu, \mu' \in \{-1, 0, +1\}$ (with $t_1, t_2 > 0$ forced by $(\star)_S$), the helper identities $\rho(w) = 0$ and $\rho(z + w) = \rho(z)$, and **all 6 cases** exhausting $\{-1, 0, +1\}^2$ up to symmetry: $(0, 0)$, $(1, 1)$, $(-1, -1)$, $(1, -1)$ (via $2(w + \tilde{u}) = (z + w + \tilde{u}) + (-z + w + \tilde{u})$), $(1, 0)$, and $(-1, 0)$. Every single inequality and sign check is airtight.

4. **Section 4 (Frame Completeness $(3) \implies (1)$):**
   - **Step 1:** Verified Zorn's Lemma existence of a maximal convex $\ell$-subgroup $P_0 \subseteq G_{\mathbb{Q}}$ omitting $a_0^- > 0$, $\mathbb{Q}$-closure of $P_0$, primality (using $a_0^- \le (p + nu) \wedge (p + nv) = p + n(u \wedge v) = p$), and that $H_0 := G_{\mathbb{Q}}/P_0$ is a non-trivial divisible TOAG with $h_0(a_0) = -h_0(a_0^-) < 0$.
   - **Step 2:** Verified finite tree unraveling to depth $d = \mathrm{md}(\varphi)$ (including the $d = 0$ edge case), preservation of all previously constructed equalities/inequalities along ordered-subgroup inclusions $H_t \hookrightarrow H'$, verification of $(\mathrm{P1})$–$(\mathrm{P5})$ for $\rho_w(x) = h_w(\Box x)$, non-emptiness of $R[w]$ whenever $(\Box\psi, w) \in \mathcal{I}$ (since $\mathrm{md}(\Box\psi) \ge 1 \implies \mathrm{depth}(w) \le d - 1$ and $\psi \in B_w$), and attainment $(\ddagger)$: $h_w([\Box\psi]) = \min_{u \in R[w]} h_u([\psi])$.
   - **Step 3:** Verified downward closure of the finite admissible index set $\mathcal{I}$, finiteness and first-order expressibility of the existential sentence $\Sigma$ in $\langle +, -, 0, < \rangle$, satisfaction in $H_{\mathrm{final}}$, transfer to $\langle \mathbb{R}, +, -, 0, < \rangle$ via completeness (quantifier elimination) of $\mathrm{DOAG}$, boundedness of the induced valuation $V$ in $[-r, r]$, and structural induction giving $V(\varphi, w_0) = t_{\varphi, w_0}^* < 0$ (never invoking the dead-end convention on $\mathcal{I}$).

---

## 3. Mechanized Verification & Hygiene Audit

- **Verifier purity ([verify.py](verify.py)):**
  - SHA-256: `8a50bc609d32ef22580133ca4c36d2c36b6845188c44f1dd89fd47dbcbdec24a`, `1,099` lines, `9,666` AST nodes (all synced verbatim in [TARGET.md](TARGET.md) and [PROOF.md](PROOF.md)).
  - Imports strictly `ast`, `signal`, `sys` (zero `ImportFrom`); arithmetic strictly integer `+`, `-`, `*` (zero `float`/`complex` constants, zero `/`, `//`, `%`, `**`, `pow`, `divmod`, `round`, `eval`, `exec`, `compile`, `__import__`, `sys.argv`); `signal.alarm(30)`; single self-open inside `ast_self_audit()`. (The only AST `Name` references to `float`/`complex` occur on line 55 inside `ast_self_audit()` itself to forbid `float`/`complex` constants.)
  - Full semantic review of Suites 1–4 confirms genuine exact rational and $\mathbb{Q} \times_{\mathrm{lex}} \mathbb{Q}$ Fourier–Motzkin, $\ell$-group, Kripke, and $\mathrm{DOAG}$-clause checks with zero tautological stubs or hardcoded answers.
- **Deterministic execution (`.venv/bin/python -u -B -W error`):**
  - `PYTHONHASHSEED=1` and `PYTHONHASHSEED=2`: both `RC=0`, empty stderr, byte-for-byte identical stdout:
    `AST_SELF_AUDIT=PASS imports=['ast', 'signal', 'sys'] nodes=9666`, `SUITE1_MK_ALGEBRA=PASS v_checks=60 neg_controls=6`, `SUITE2_NONARCH_HB=PASS fm_solved=20 six_cases=OK neg_p3_p4_p5=OK`, `SUITE3_KRIPKE_DOAG=PASS pairs=21 nonarch_to_q=OK dead_end_box0=OK`, `SUITE4_NEG_MODALS=PASS d_valid=OK refuted=6`, `ALL_CHECKS_PASSED`.
- **Independent stress probe (read-only `-B` import):** Verified Lemma 2 greedy disjoint selection over $\mathbb{Q}^3 \to \mathbb{Q} \times_{\mathrm{lex}} \mathbb{Q}$ with mixed standard/infinitesimal/zero forms and non-unit disjoint pairs, plus $\rho(x \vee 0) = \max(\rho(x), 0)$ across $125$ grid points (`INDEPENDENT_STRESS_Q3_A3_LEMMA2=ALL_OK`).
- **Leaks, math balance & hygiene:**
  - [TARGET.md](TARGET.md): zero file-URI links, zero home paths, balanced math delimiters (`dd=0`, `sd=74`).
  - [PROOF.md](PROOF.md): zero file-URI links, zero home paths, zero pipeline-term leaks, balanced math delimiters (`dd=30`, `sd=2090`).
  - `NO_PYCACHE=OK` across the target directory.

---

## 4. Blockers & Non-Blocking Nits

- **Blockers (`0`):** None.
- **Minor non-blocking nit (`1`):**
  1. In [verify.py](verify.py) L24–25, the top-level docstring summary for `SUITE4_NEG_MODALS` lists axiom `4` among the 6 candidates refuted in Suite 4, whereas `4` ($\Box p \to \Box\Box p$) is actually refuted in `SUITE3_KRIPKE_DOAG` (L1018) and `SUITE4_NEG_MODALS` refutes reversed $\mathrm{K}$ ($\Box(p \to q) \to (\Box q \to \Box p)$) as its 5th candidate (L1072). ([PROOF.md](PROOF.md) L265 describes Suite 4 accurately.) Purely cosmetic docstring wording; does not affect correctness or coverage.
