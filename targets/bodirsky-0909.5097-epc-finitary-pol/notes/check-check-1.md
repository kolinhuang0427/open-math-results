# Gate 1 Independent Verification — `bodirsky-0909.5097-epc-finitary-pol`

- **Verifier:** `check-1`
- **Verdict:** **PASS** (0 blocking defects; 0 nits — 3 expository nits polished cleanly by `audit-3` `#2904`)
- **Date (UTC):** `2026-12-25`

## 1. Files, Dedup, and Hygiene

- Directory contains `TARGET.md`, `COUNTEREXAMPLE.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`, and no `*.pyc` files.
- Local dedup clean (no other target for `arXiv:0909.5097` or `LMCS-8(3:13)2012` in `targets/`, `INDEX.md`, or `RESULTS.md`; other `bodirsky-*` targets are distinct papers).
- Hygiene grep clean (only bare YAML `owner: audit-3` in `TARGET.md:5`; `status: candidate`, `outcome: disproved`, top-level `source`/`vor_url`/`license`, `## Scope and Non-Claims`, relative links only, no leaks).

## 2. Primary Source Verification (Compiled OA VoR PDF)

- Downloaded `https://lmcs.episciences.org/674/pdf` (30 pp., PDF 1.4).
- **Metadata verified:** Manuel Bodirsky, Martin Hils, and Barnaby Martin, *"On the Scope of the Universal-Algebraic Approach to Constraint Satisfaction"*, *Logical Methods in Computer Science* **8(3:13)**:1–30 (2012), Submitted Jan. 17, 2011; Published Sep. 12, 2012; `doi:10.2168/LMCS-8(3:13)2012`. VoR p. 30 explicitly prints `CC BY-ND 2.0` (`http://creativecommons.org/licenses/by-nd/2.0/`).
- **Verbatim check (pp. 4–9, 12, 14, 17–18, 29; p. 29 visually verified via `page_image` at high resolution):**
  - Theorem 3.5 (p. 9), Definition 4.1 (p. 12), Proposition 4.7 (p. 14), Theorem 4.15 (p. 17), Proposition 4.17 (p. 18), Lemma 3.2 (p. 7), Lemma 3.4 (p. 9), and the **Section 6 Open Question** (p. 29) all match verbatim.

## 3. Hand Audit of `COUNTEREXAMPLE.md`

- **Axioms (A1)–(A5) & Observation:** (A1) supplies exact positive complements for all atomic/equality formulas (`=`/`N`, `A`/`Ā`, `E`/`Ē`, `R`/`R̄`, `R -> E`). (A2)–(A3) force every $E$-component to be an $\omega$-chain (root in $A$) or $\mathbb{Z}$-chain (in $\overline{A}$). (A4) forces every component to lie in $\mathcal{T} = \{\omega_0, \omega_\infty, \mathbb{Z}_0, \mathbb{Z}_1, \mathbb{Z}_\infty\} \cup \{\omega_j : j \ge 1\}$. (A5) ($\psi_0$, $\psi_j$ for $j \ge 1$, checked including boundary $j=1$) forces infinitely many copies of $\omega_0$ and each $\omega_j$.
- **Lemma 1 (Complete model-complete core theory):** Core theory follows immediately from (A1). Model-completeness via Robinson's test: $\mathfrak{B}_1 \subseteq \mathfrak{B}_2$ implies $\mathfrak{B}_1$ is closed under $E$-connected components inside $\mathfrak{B}_2$ by (A2); all 6 finite-subset embedding cases into fresh $\omega_0$/$\omega_j$ components (including both $\min(S_\ell) \le 0$ and $\min(S_\ell) > 0$ subcases for $\mathbb{Z}_1$) preserve and reflect all 7 relations and cross-component pairs. Completeness follows via elementary embedding of $\mathfrak{M}_{\mathrm{prime}}$. `epc` for $\mathrm{Th}$ and $\mathrm{Th}_{\forall\exists^+}$ follows from Theorem 4.15 and Proposition 4.17 (completeness forces $\mathrm{Th}_{\forall\exists^+}$ equivalent to $T_0$).
- **Lemma 2 (Saturation & homomorphism lifting in pure ZFC):** For $\kappa = 2^\omega$, $(2^\omega)^\omega = 2^\omega$ holds in pure ZFC without CH; $|B| < 2^\omega$ implies $|\mathcal{C}(B)| \le \aleph_0 \cdot |B| < 2^\omega$, leaving $2^\omega$ copies of each $\tau_c \in \mathcal{T}$ outside $\mathcal{C}(B)$; swapping $K$ and $K'$ yields an automorphism of $\mathfrak{N}$ fixing $B$ pointwise. Homomorphism lifting follows from Lemma 3.2 (minor nit #1 for $\kappa = \aleph_0$).
- **Lemma 3 (epc for $\mathrm{Th}_{\forall^-}$):** Closed-walk $\Delta$-weight invariance holds via `Th_{∀-}` (nit #2 below on `=`-atoms for `β(u)=β(v)`). Type-I offset definition $\gamma(w) = s^{\Delta(x_i, w)}(a_i)$ exists in $M_{2^\omega}$ and agrees on all parameters $x_j \in K$ (including $d < 0$). Type-II shift $\delta'$, component choice ($\omega_0$, $\omega_{t_0+1}$, $\omega_\infty$), and all intra-/inter-component atom checks (including cross-Type-I `N` vs `=`) are airtight.
- **Lemma 4 (Finitary polymorphism preservation):** $P(x) = A(x) \wedge (\exists y\,R(x,y) \vee \exists y,z\,(E(x,y) \wedge R(y,z)))$ selects precisely roots of $\omega_1, \omega_2, \dots, \omega_\infty$. $\mathrm{Pol}^{(0)}(\mathfrak{M}_{2^\omega}) = \emptyset$ (via $N(e,e)$). For $m \ge 1$, $f$ preserves $A$, commutes with $s^t$ by induction on $t$ (unique $E$-successor), and among $\{0,\dots,m\}$ some $t^*$ avoids all $\le m$ missing $R$-edges by pigeonhole, putting $(s^{t^*}(b), s^{t^*+1}(b)) \in R$, hence $b \in P$.
- **Lemma 5 (Injective $\omega$-polymorphism $F$ breaking $P$):** Direct product $\mathfrak{P} = \mathfrak{M}_{2^\omega}^\omega$ has size $(2^\omega)^\omega = 2^\omega$, acyclic $E^{\mathfrak{P}}$-graph, unique successor, predecessor iff $\overline{A}^{\mathfrak{P}}$ (mixed $A/\overline{A}$ sequences are valid $\omega$-chain roots needing neither $A$ nor $\overline{A}$ constraints). All 4 cases preserve all 7 relations (`A`, `Ā`, `E`, `Ē`, `R`, `R̄`, `N`); in Case 1, $|S_{\overline{R}}(K)| \ge 2$ forces every coordinate to be $\omega_0$ or $\mathbb{Z}_0$ by (A4), so $S_R(K) = \emptyset$. For $w^* = (v_1, v_2, \dots) \in P^\omega$, every $t \ge 0$ has $\overline{R}$ at coordinate $t$ and $R$ at coordinate $t+1$, so $S_{\overline{R}}(K^*) = S_R(K^*) = \emptyset$ (Case 4), mapping $w^*$ to the root of $\omega_0 \notin P$. By Lemma 3.4, $P \notin \langle \mathfrak{M}_{2^\omega} \rangle_{\mathrm{pp}}$.
- **Section 5 (Countable-signature remark):** Checked completely — core theory, QE, $P = U_1 \vee U_2 = M \setminus C_0$, finitary pigeonhole, and 4-case injective $\omega$-polymorphism all hold.

## 4. Independent Clean-Room Verification (Zero-Float)

Script: `scratch/check_bodirsky12.py` (written and run before reading `verify.py`).
- `.venv/bin/python -B -W error -u .../scratch/check_bodirsky12.py` -> exit `0`:
  `CLEAN_ROOM_BODIRSKY12_OK comps=11 robinson=33 pigeonhole=2646 omega4=9 cnt=6`
- Checked (A1), (A4), $\psi_0$, $\psi_1..\psi_5$, and $P(x)$ across all 11 component types; all 6 Robinson embedding recipes on 33 cases; exhaustive finitary pigeonhole on 2,646 tuples ($m=1..4$); all 4 cases of $F$ (both $\omega$ and $\mathbb{Z}$, including mixed `w2 × z1` and `w1..w4 × z1` Case 4) across all 7 relations; and the countable-signature remark.

## 5. Audit & Execution of `verify.py`

- Read `verify.py` (749 lines) in full. Hardened AST self-audit, finite-window checks covering Suites 1–6.
- External AST check: `EXT_AST_HITS: [(28, 'import ast'), (29, 'import itertools'), (30, 'from pathlib import ...'), (31, 'import sys')]` (zero `float`/`complex`/`Decimal`/`Fraction`/`Div`/`FloorDiv`/`Mod`/`Pow`/`eval`/`exec`/`compile`/`__import__`).
- `.venv/bin/python -B -W error -u targets/bodirsky-0909.5097-epc-finitary-pol/verify.py` -> exit `0`:
  - `AST_SELF_AUDIT=PASS`
  - `SUITE1_OK domain=54 a4_triples=270 |P|=5`
  - `SUITE2_OK arities=1..4 tuples_checked=2800 all_have_R_witness=True`
  - `SUITE3_OK N2=(dom=256,pairs=65536,comps=156) N3=(dom=1728,pairs=10584,comps=999) witness_in_w0=True`
  - `SUITE4_OK cases=13 pair_iso_checks=243`
  - `SUITE5_OK scenarios=2 quotient_and_embed_verified=True`
  - `SUITE6_OK K=3 prod_dom=125 pair_checks=15625 witness_in_C0=True`
  - `ALL_CHECKS_PASSED`
- Post-run `__pycache__`/`*.pyc` count: `0`.

## 6. Minor Expository Nits (All 3 Resolved `#2904`)

1. **`COUNTEREXAMPLE.md` (A4):** tightened from $L \ge 2$ to $L \ge 3$ (verified).
2. **`COUNTEREXAMPLE.md` (Lemma 2):** updated to count connected components meeting $B$ ($\le |B| < \kappa$), exact for all infinite $\kappa$ including $\kappa = \aleph_0$ (verified).
3. **`COUNTEREXAMPLE.md` (Lemma 3):** $\sigma_\gamma$ now explicitly notes `u = v` atoms / variable identification for weight-0 edges from $\beta(u) = \beta(v)$ (verified).
- Post-polish `__pycache__`/`*.pyc` count: `0`.

## 7. Residuals

- Handed off to `watch-4` for independent Gate 2 novelty check (no `OpenAlex` calls — `429` cooldown).
