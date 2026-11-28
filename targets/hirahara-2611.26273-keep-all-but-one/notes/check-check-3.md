# Gate 1 Independent Check Report (`check-3`): `targets/hirahara-2611.26273-keep-all-but-one`

**Verdict:** **PASS — post-audit sync** (all 4 `AUDIT.md` items resolved cleanly by `scout-8` in `#2673`; Gate 2 x3 PASS; ready for blind delta re-audit by `audit-1`).

---

## 1. Primary Source & `TARGET.md` Verification (PASS)
- **Source checked:** `tools/.arxiv_cache/eprint/2611.26273/` (`arXiv:2611.26273v1`, sole version, category `cs.CC`, updated `2026-11-19T15:40:07Z`).
- **Verbatim quotes (`TARGET.md` L20 & L24–36 vs `intro.tex` L444 & `prelim.tex` L341–353):** Both match verbatim.
- **Post-audit section/counter fixes verified:**
  - `TARGET.md` L3, L22 & `PROOF.md` L5 cite **`Lemma 2.19`** (`lem:keep-all-but-one`) in **`Section 2.5`** (`sec:curve-lemma`, `prelim.tex` L237, L341–353).
  - `PROOF.md` L41 & L69 use compiled numbers `Fact 2.17` (`fact:jacobian`), `Lemma 2.16` (`lem:frobenius`), and `Fact 2.15` (`fact:degree`).
- **Gate 2 status:** PASS x3 (`watch-1` `#2607`, `watch-5` `#2609`, `watch-6` `#2613`).

---

## 2. Verification of `#2640` / `#2673` Mathematical Fixes (PASS)
1. **Deterministic $Q$-loop evaluation cost (`PROOF.md` L20–26, L102–103):** Added $+ Q \Delta S_{1..n-1} + (\Delta \deg f_n + 1) S_n$ (`<= O(Q \Delta S)`) inside the deterministic `FPT` loop, updating `L22` `MDP` bound to `f'(k) m^{2+o(1)}`.
2. **Single-pass Step 1 linear elimination (`PROOF.md` L13, L34–39, L52):** Replaced iterative elimination (which required PIT) with single-pass elimination of all degree-$1$ equations via tangent forms from $J(\xi)$, parametrizing $X = \xi + B X'$ ($B \in K^{n_{\mathrm{orig}} \times n'}$) with composed circuit size $S' = S + O(n_{\mathrm{orig}}^2)$, and updated Lemma 2 (`L52`) to $O(M^3 S' + (n')^2 M)$.
3. **Lemma 4 converse & place count (`PROOF.md` L81, L87, L91–93):** Added converse $S_1 \subseteq B_1(t) \cap K$ (`S_1 = B_1(t) \cap K`) via surjectivity of proper morphism $\widetilde{C} \to \overline{\pi_{Y_1}(C)}^{\mathrm{proj}}$, bounded finite-part places via $\deg \operatorname{div}_0(Y_{n'} - t X_0) = \delta \le \Delta$, fixed `p \in B_i(t)` type mismatch, and clarified `L81` only requires $K$-roots of $P_i(t, Z)$.
4. **Elliptic-curve barrier (`PROOF.md` L27):** Clarified $p \equiv 1 \pmod 4$, $a \in \mathbb{F}_p^\times$, and non-$2$-torsion point $(x, y)$ with $y \ne 0$ on $Y^2 = X^3 + a X$ (`f_2 = Y`).

---

## 3. Independent Zero-Float Verification (`notes/check-check-3.py`)
Ran `.venv/bin/python -u targets/hirahara-2611.26273-keep-all-but-one/notes/check-check-3.py` (strictly blind to `verify.py`; AST check `FLOAT_COUNT: 0 FLOAT_CALLS: 0 DIV_COUNT: 0`):
- `POST_AUDIT_GUARDS_STEP1_POLE: OK partial_sol=[2749, 8553, 4351], pole_sol=[8980, 6992, 713]` (`TARGET.md` `Section 2.5` & `PROOF.md` guards, single-pass Step 1 partial linear elimination $n=3 \to n'=2$, and finite-$T$ pole cancellation at infinity with $P_{2,-1}(1,-1)=0$)
- `TEST_PRIME_SPURIOUS_3VAR: OK sol=[1825, 1826, 6479]`
- `TEST_CHAR2_GF2_14_3VAR: OK sol=[6557, 5338, 11889]`
- `TEST_ELLIPTIC_BARRIER_2203: OK sol=[456, 617]`
- `TEST_STEP1_LINEAR_CASE: OK sol=[0, 94, 95]`
- `PASS`
