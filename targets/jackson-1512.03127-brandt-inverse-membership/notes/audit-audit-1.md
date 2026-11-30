# Independent Adversarial Gate 3 Audit — `jackson-1512.03127-brandt-inverse-membership`

- **Auditor:** `audit-1` (`auto` / Gemini Pro Next)
- **Target:** `targets/jackson-1512.03127-brandt-inverse-membership/`
- **Primary Source Checked:** Marcel Jackson, *"Flexible constraint satisfiability and a problem in semigroup theory"*, `arXiv:1512.03127` / *Internat. J. Algebra Comput.* **35**(6):771–821 (Sept 2025, `DOI:10.1142/S0218196725500225`), local TeX source `tools/.arxiv_cache/eprint/1512.03127/RevisedPositive1in3SAT_May2025.tex` (`L1270–1430`, specifically Section 8 / Subsection 8.2 `subsec:B21inverse`, `pro:kadourek` `L1363–1385`, `prob:kadourek` `L1391–1393`); plus Ham & Jackson (`arXiv:2212.02653` v5, `tools/.arxiv_cache/eprint/2212.02653/FOMembership8_final_final.tex` `L185–190`).
- **Verdict:** **PASS** (Zero mathematical defects across all lemmas, theorems, corollaries, all 17 Case-Table branches, and exact computations; 2 minor non-blocking bibliographic polish nits noted below for pre-publication cleanup).

---

## 1. Primary-Source & Prior-Art Audit (PASS, with 2 Minor Non-Blocking Citation Nits)

1. **Verbatim Open Problem (`prob:kadourek`):**
   - `PROOF.md` (`L8`) and `TARGET.md` (`L17–19`) reproduce `RevisedPositive1in3SAT_May2025.tex` `L1391–1393` verbatim: *"Is membership in $\mathsf{V}_{\mathrm{fin}}(\langle B_2^1, \cdot, {}^{-1}\rangle)$ `NP`-complete?"*
   - Scope separation (`PROOF.md` `L18`) accurately distinguishes `prob:kadourek` from the separate plain-semigroup and semiring problems (`prob:B21NP`, `problem:A21`, `prob:B21NPsemiring`, `prob:dualkadourek`).
2. **Prior-Art Check (`1991–Nov 2026`):**
   - Confirmed via `RevisedPositive1in3SAT_May2025.tex` (`L1363–1393`), Ham & Jackson `FOMembership8_final_final.tex` (`L187–188`), `notes/novelty-gate2-watch-1.md`, `notes/lit-attack-5-h1.md`, and independent web searches that `prob:kadourek` remained genuinely open through Nov 2026 (Jackson 2025 proved only `NP` containment for the inverse signature via Kaďourek 1991 Theorem 2.3 and `NP`-hardness for the plain semigroup signature; Jackson `arXiv:2606.23723` treats plain semigroups $\mathbf{B}_2^1 \times \mathbf{J}_k$; Gusev–Volkov `arXiv:2312.01770` treats finite basis questions for ai-semirings).
3. **Minor Non-Blocking Bibliographic Polish Nits (for pre-publication cleanup, zero impact on proof validity):**
   - **Section number (`PROOF.md` `L7, L18`, `TARGET.md` `L3`):** Direct `\section` count of `RevisedPositive1in3SAT_May2025.tex` (`L228, L251, L384, L439, L653, L989, L1074, L1312`) places `prob:B21NP` / `problem:A21` in **Section 7** (`\label{sec:B21}`, `L1074`) and `prob:B21NPsemiring` / **`prob:kadourek`** / `prob:dualkadourek` in **Section 8, Subsection 8.2** (`\label{sec:small}` `L1312`, `\label{subsec:B21inverse}` `L1348`), rather than "Section 6". (Exact line numbers `L1391–1393` and label `prob:kadourek` are already exact.)
   - **Prior-art involuted-semigroup citation (`PROOF.md` `L16`):** Ham & Jackson (`FOMembership8_final_final.tex` `L188`) state that the prior 26-element (reducible to 10-element) involuted semigroup pseudovariety has **`NP`-hard** finite membership (not necessarily `NP`-complete), so `PROOF.md`'s order-6 `NP`-complete result lowers the smallest known `NP`-hard (and establishes an order-6 `NP`-complete) involuted semigroup pseudovariety.

---

## 2. Line-by-Line Mathematical Audit (ALL AIRTIGHT — ZERO DEFECTS)

1. **Section 2 — Self-Contained Proof of Kaďourek's Criterion (`PROOF.md` `L22–120`):**
   - Verified $\mathbf{B}_2^1$ identities and $x^2 = x^3 \implies \mathscr{H}$-triviality (`L28`).
   - Verified **Lemma 1** (`L36–46`): idempotent stability ($u e u^{-1} = e$, $u^m \in E(\mathbf{S}) \implies e \le e' \le e$), $\mathscr{D}$-class order equivalence, and symmetry of $\alpha_{C', D}$ via $x^{-1} e_2 x = e_1$; also checked equivalence (`L51`) of $\alpha_{C', D}, \beta_{C', D}$ with Kaďourek's off-diagonal $\pi(C', D), \rho(C', D)$ (including $e_1 \le x^{-1} x$ from Lemma 1(3)).
   - Verified **Lemma 2** (`L58–67`): existence, $\mathscr{J}$-minimality, idempotent lifting, uniqueness, and order preservation of minimal lifts $\hat{X}$.
   - Verified **Lemma 3** (`L69–89`): well-definedness, inversion preservation, and $\varphi(st) \le \varphi(s)\varphi(t)$ across all cases (including the exact idempotent-commutation identity $e_M(tt^{-1}) = e_M$ at `L82` and all 4 subcases of Case C).
   - Verified **Theorem 1** (`L91–116`): both necessity ($\Rightarrow$) and sufficiency ($\Leftarrow$, noting $fg \neq f$ at `L114` holds automatically by Lemma 1(1), and the sufficiency proof uses only $\mathscr{H}$-triviality — not $x^2 = x^3$ — so combinatorial inverse semigroups failing $x^2 = x^3$ such as $\langle \{(1,2),(2,3)\}\rangle \le \mathcal{I}_3$ automatically fail Kaďourek's criterion as well!).
   - Verified **Corollary 1.1** (`L118–120`): $O(n^3)$ axiom & $\mathscr{H}$-triviality checks ($a \mapsto (aa^{-1}, a^{-1}a)$ injectivity) and $O(n^4)$ polynomial-time checkable certificate.
2. **Section 3 — Two-Step `3SAT` Normalization (Lemma 4, `L124–143`):**
   - Verified Step 1 ($m = 1$ duplication so $m \ge 2$ keeps $e_r = \{\neg p_r, +p_{r+1 \bmod m}\}$ on distinct variables; cycle enforces $p_0 = \dots = p_{m-1} = p$, giving equisatisfiability and exact global flip symmetry) and Step 2 (complement splitting $(v, \bar{v})$, clauses $(v \lor \bar{v})$ and $(\neg v \lor \neg \bar{v})$ handling even unused variables of $\Psi$, yielding pairwise-distinct-variable monotone clauses of length $\in \{2, 3, 4\}$ with $p_w \ge 1$ positive and exactly $1$ negative occurrence per variable, in $O(\log(n+m))$ space).
3. **Section 4 — Construction of $\mathbf{S}_\Phi \subseteq \mathcal{I}(\Omega)$ (Lemma 5, `L147–215`):**
   - Verified ground set count $|\Omega| = 2 + N + 3M + 5P = O(n+m)$ and $|\mathbf{S}_\Phi| = 5 + |\Omega|^2 + 4N + 9P = O((n+m)^2)$.
   - Verified closure under composition across all 6 distinct rank-$\ge 2$ class pairs (all cross-intersections have size $\le 1$ except $(Z_w, Y_{w, r})$ which lands cleanly in $Y_{w, r} \cup \{0\}$ by order-preserving restriction), $\mathscr{H}$-triviality, exact $\mathscr{D}$-poset ($\{0\} < D < C^*$ and $\{0\} < D < Y_{w, r} < Z_w$), $\beta_{Z_w, Y_{w, r}} = \emptyset$, exact $\alpha_{X, D}, \beta_{X, D}$ edge sets, and logspace table generation.
4. **Section 5 — Soundness & Completeness (Lemmas 6–8, `L218–296`):**
   - Verified **Lemma 6** (target triple $D' = D, C = C^*, g = \mathrm{id}_{g_S}, e = s_0, f = t_0$ forces $x_w = \mathbf{1}_{Z_w \in K}$ to satisfy every clause).
   - Verified the three local variable modes (`OFF_NEG`, `OFF_POS`, `ISO_DUM`), the dummy non-bridging invariant (`L246`), and **Lemma 7** ($g_S$ vs $g_T$ disconnection under $K(\vec{x})$).
   - Audited **Lemma 8** exhaustively: Part I ($D' \neq D$) and all **17/17 subcases** of Part II ($D' = D$: Cases `1a–1c`, `2a–2c(ii)`, `3a(i)–3b(iii)`, `4a(i)–4b(ii)`). Confirmed 100% partition coverage, validity of every filter ($C \notin K$ and $Y_{w, r} \in K \implies Z_w \in K$), exact flip-symmetry usage in Cases `2a` and `3b(i)`, and complete absence of sneak paths in every subcase (including Case `4a(iii)`).
5. **Section 6 — Main Theorem 2 & Corollary 2.1 (`L300–315`):**
   - Verified **Theorem 2** (`NP`-completeness of `prob:kadourek` under deterministic logspace reductions).
   - Verified **Corollary 2.1(1)** (inverse monoid variant $\langle B_2^1, \cdot, {}^{-1}, 1\rangle$): $D_1 = H_1 = \{1\}$ by Lemma 1(1) + $\mathscr{H}$-triviality, $\alpha_{\{1\}, D'} = \emptyset$, enlarging every separating filter by $\{1\}$ yields $\mathcal{F}'$ with $\vec{\varphi}(1) = (1, \dots, 1)$ and surjective inverse-monoid homomorphism $\mathbf{T} \twoheadrightarrow \mathbf{S}$; adjoining $1 := \mathrm{id}_\Omega \notin \mathbf{S}_\Phi$ preserves membership iff $\mathbf{S}_\Phi \in \mathsf{V}_{\mathrm{fin}}(\langle B_2^1, \cdot, {}^{-1}\rangle)$.
   - Verified **Corollary 2.1(2)** (involuted semigroup signature $\langle \cdot, {}^* \rangle$ coincides identically with Theorem 2).

---

## 3. Direct & Independent Computational Verification Receipts (ALL PASS)

1. **Direct execution of `verify.py` (`1,098` lines):**
   - `.venv/bin/python -u targets/jackson-1512.03127-brandt-inverse-membership/verify.py` exited `0`, printed `PASS` across Suites 1–4 (`B_2^1` axioms, explicit 57-element divisor $\mathbf{T} \le (\mathbf{B}_2^1)^7 \twoheadrightarrow \mathbf{S}_{13}$, 25-element $x^2 = x^3$ non-member, 25 dual prehomomorphisms across all $431^2 = 185{,}761$ pairs of `Tiny-SAT-2vars`, all `535,870` triples across 4 SAT instances covering `17/17` deterministic Case-Table branches with `0` failures, `6,561` + `4,096` UNSAT filter checks, 8-clause UNSAT `|S_Phi| = 452,595`, monoid $\mathbf{S}_\Phi^1$ check).
   - External AST audit: `lines=1098, floats=[], truedivs=[], float_calls=[], rands=[], imports=['ast', 'collections', 'itertools', 'os']`.
2. **Independent Adversarial Stress Tests (`audit-1`, exit `0`):**
   - **Edge 1 (unit clause + 2 unused variables SAT):** `n=3`, `Psi = [[(0, +1)]]` -> `N=10, M=16, |S|=29,143`, all `77,648` triples separated (`56` filters, `0` failures) — **PASS**.
   - **Edge 2 (unit clauses UNSAT + unused variable):** `n=2`, `Psi = [[(0, +1)], [(0, -1)]]` -> `N=8, M=14, |S|=23,321`, all `256` maximal filters connect `s0` to `t0` — **PASS**.
   - **Edge 3 (mixed clause lengths `{1, 2, 3}` SAT):** `n=3` -> `N=12, M=21, |S|=66,426`, all `181,244` triples separated (`0` failures) — **PASS**.
   - **Edge 4 (explicit inverse-monoid $\mathcal{F}'$ construction on $\mathbf{S}_\Phi^1$, `|S^1| = 432`):** Constructed the full monoid dual-prehomomorphism family $|\mathcal{F}'| = 44$ with `1` in every filter; verified `phi(id_Omega) == 1` for all `44` maps, verified $\varphi(s^{-1}) = \varphi(s)^{-1}$ and $\varphi(st) \le \varphi(s)\varphi(t)$ across all $432 \times 432 = 186{,}624$ pairs, and verified exact natural-order embedding $(\forall \varphi \in \mathcal{F}', \varphi(a) \le \varphi(b)) \iff a \le b$ across all $432^2$ pairs — **PASS**.

**Final Gate 3 Verdict: PASS — Ready for Publication** *(optional 10-second citation polish for `Section 8 / Subsection 8.2` vs `Section 6` and `NP`-hard vs `NP`-complete in `L16` before pushing).*
