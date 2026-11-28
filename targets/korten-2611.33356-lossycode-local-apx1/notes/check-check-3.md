# Gate 1 Independent Check Report (`check-3`): `targets/korten-2611.33356-lossycode-local-apx1`

**Verdict:** **PASS** (`#2567` defect resolved cleanly in `PROOF.md` L78, L214–224, L242; ready for blind Audit once Gate 2 x3 is confirmed).

---

## 1. Primary Source & `TARGET.md` Verification (PASS)
- **Source checked:** `tools/.arxiv_cache/eprint/2611.33356/` (`arXiv:2611.33356v1`, categories `cs.LO`, `cs.CC`, updated `2026-11-24T19:45:07Z`, sole version).
- **Verbatim quotes (`TARGET.md` L17–23 & `PROOF.md` L7–11):**
  - `intro.tex` L155–158 matches verbatim.
  - `TFNP-APX1.tex` L96–100 (`Definition 4.5`) matches verbatim.
- **Compiled shared-counter numbering (`header.tex` L52–67, `remark`/`remarkn` share `theorem`):**
  - `Theorem 1.5` (`intro.tex` L227, `thm:intro_retraction`), `Theorem 1.9` (`intro.tex` L446, `thm:intro-riis`), `Proposition 3.1` (`APX.tex` L39), `Definition 4.5` (`TFNP-APX1.tex` L96, `def: IAG APX`), `Lemma 4.6` (`TFNP-APX1.tex` L105, `lmm: witnessing TFNP`), `Theorem 5.14` (`wphp-dwphp.tex` L452, `thm: ub WPHP`), `Definition 6.2` (`riis.tex` L27, `def:game`), `Theorem 6.3` (`riis.tex` L36, `thm:riis:main`). Every citation in `TARGET.md` and `PROOF.md` matches!
- **Scoping:** Unrelativized $\mathsf{APX}_1 \vdash^? \mathrm{rwPHP}$ and unrelativized $\mathrm{LossyCode} \le_p^? \mathrm{Local}(\mathsf{APX}_1)$ are explicitly left open; only relativized/black-box separations and $\mathrm{Local}(\mathsf{APX}_1)^O \le_p^m \mathrm{LossyCode}^O$ are claimed.
- **Gate 2 status:** `watch-5` (`#2551`) and `watch-1` (`#2553`) **PASS** (`watch-6` pending at time of report).

---

## 2. Verification of `#2567` / `#2573` Fixes in `PROOF.md` (PASS)
- **`PROOF.md` L214–224 (Theorem 4 increasing $2^{o(n)}$ diagonalization schedule):** Replaced the shrinking $2^{\lfloor n/(9c+9) \rfloor}$ family with $S_c(n) := c \cdot 2^{\lfloor n/10 \rfloor}$ ($c \ge 1$), proved uniform dominance over every $T(n) = 2^{o(n)}$ across all $n \ge 1$ via $c_0 = \max(\{1\} \cup \{T(n) : 1 \le n < N_0\})$, proved $S_c(n) \le 2^{\lfloor n/9 \rfloor} \le 2^{n/9}$ for all $n \ge 90(\lfloor \log_2 c \rfloor + 1) + 80$, and gave the explicit stage sequence $n_r$.
- **`PROOF.md` L78, L242:** Fixed prose `"all six combinations"` $\to$ `"all eight combinations"` of $(C_u^O(x^{(t)}, 0), C_u^O(x^{(t)}, 1), b^{(t)}) \in \{0, 1\}^3$.

---

## 3. Independent Zero-Float Verification (`notes/check-check-3.py`)
Ran `.venv/bin/python -u targets/korten-2611.33356-lossycode-local-apx1/notes/check-check-3.py` (strictly blind to `verify.py`; AST check `FLOAT_COUNT: 0 FLOAT_CALLS: 0 DIV_COUNT: 0`):
- `DYADIC_AND_APX1_STAR_GRID: OK`
- `THEOREM1_REDUCTION: OK`
- `CANONICAL_DT_MIXTURE: OK`
- `LEMMA1_PHI_RW: OK`
- `THEOREM3_EXACT_INTEGER_BOUNDS: OK (exact thresholds 566 and 737)`
- `THEOREM4_DIAGONALIZATION: OK (patched 2^{o(n)} schedule verified)`
- `PASS`
