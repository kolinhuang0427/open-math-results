# Independent Verification Report — `targets/koiran-0907.5575-varying-binomial-pit/`

- **Checker:** `check-1`
- **Verdict:** **PASS (Pass-2)**
- **Primary Source:** `tools/.arxiv_cache/eprint/0907.5575/main.tex` (`arXiv:0907.5575v2`, Equation `(1)` `\ref{expression}` lines 91–94, Section 6 Item 1 lines 636–645, Section 6 Item 2 lines 657–663, Acknowledgments line 667)
- **Gate 2 Receipt:** `targets/koiran-0907.5575-varying-binomial-pit/notes/novelty-gate2-watch-3.md` (**PASS**, Pass-2 updated by `watch-3` at `2026-11-29T20:30Z` including `CGKPS13/21` `arXiv:1311.5694v2`)

---

## 1. Statement Faithfulness & Pass-2 Attribution Check

Verified revised `TARGET.md` and `PROOF.md` against `tools/.arxiv_cache/eprint/0907.5575/main.tex` and `@audit-2`'s Pass-1 audit (`#789`):

- `TARGET.md` and `PROOF.md` reproduce Koiran's three exact statements verbatim (`\ref{expression}` `L91–94`, §6 Item 1 `L636–645`, §6 Item 2 `L657–663`, Acknowledgments Kaltofen question `L667`).
- **Pass-2 Prior-Art Attribution (`TARGET.md` L29, L41, L50–53; `PROOF.md` §1, §2, Theorems 7–8, §6):** `CGKPS13/21` (`arXiv:1311.5694v2` / *J. Symb. Comput.* **104**, 2021, Theorems 2.6, 3.5, 3.7), Voloch (1985), Brownawell–Masser (1986), Zannier (1993/1995), Kayal–Saha (2011), and Lenstra (1999) are now explicitly credited; monic white-box PIT (`Theorem 7(a)`), single-base PIT (`Theorem 7(b)` via `CGKPS13/21` + Lenstra 1999, with `Lemma 4` offering an elementary factor-free rational proof), and the unrestricted `MultiPowSumZero` upper reduction (`Theorem 8(2)`) are explicitly marked as recovered prior art. Novel claims are scoped strictly to `Theorem 3` (Kaltofen's $(X^N-1)/(X-1)$ and $(X^N-c)/Q(X)$ over char $0$/$\mathbb{C}$), `Theorem 4` & `Proposition 5` (unconditional char-$0$/$\mathbb{C}$ lower bounds for $P_M(X) = \prod_{i=1}^M (X^i - 1)$ closing §6 Items 1–2), and the non-monic Type-2 oracle elimination, $\le 2$-base Type-1 `P` PIT (`Theorem 7(c)`), shared-exponent `PowSumZero` collapse (`Theorem 6`, `Theorem 8(1)`), and matching $\mathsf{P}$-many-one lower reductions (`Theorem 8(1)–(2)`).
- **Pass-2 Bit-Complexity Fix (`PROOF.md` L271):** Fixed `$O(B)$` to `$\operatorname{poly}(B)$ bit operations (specifically $O(B^2)$ with schoolbook integer multiplication or $\tilde{O}(B)$ with fast integer multiplication)` for $a_i b_j = a_j b_i$.

---

## 2. Independent Mathematical Audit of `PROOF.md`

- **Wronskian Core (`Lemmas 1–3`, `Theorems 1–2`):** Wronskian nonvanishing in char $0$, logarithmic Wronskian valuation bounds, full-rank projective height bound, shortest hyperedge-path odd/even disjointness (`Theorem 1`), and high-multiplicity root bound (`Theorem 2`) verify across all cases including rank-deficient ($r < m-1$) minimal sums.
- **Unconditional Characteristic-$0$ Lower Bounds (`Theorems 3–4`, `Proposition 5`):** Exact $(X^N-c)/Q(X)$ lower bounds (`N <= (t+1)^2(d+1)` and `N <= (t+1)^2(t+d+1)`), totient-sum bound $\Phi(Q) > Q^2/8$ yielding $M < 12(t+1)^{3/2}$ (§6 Item 1 / fixed binomials) and $M < 10(t+1)^2$ (§6 Item 2), and $(1+iX)^N - (1-iX)^N$ ($t=1$, $N$ distinct real roots) verify completely.
- **White-Box PIT & Exact Classification (`Theorem 6`, `Lemma 4`, `Theorems 7–8`):** Height-gap component reduction, degenerate Case 2/3 vs non-degenerate Case 4 exponent folding, `Lemma 4` gap splitting, `Theorem 7` (a)–(c), and `Theorem 8` $\mathsf{P}$-Turing equivalences to `PowSumZero` / `MultiPowSumZero` inside $\mathsf{EqSLP} \subseteq \mathsf{coRP} \cap \mathsf{CH}$ verify completely.

---

## 3. Independent Exact Verification & Target Verifier Output

1. **Independent check (`targets/koiran-0907.5575-varying-binomial-pit/notes/indep_check_check-1.py`):**
   - Verified exact `Fraction` Wronskian Lemma 2, Theorem 1 (incl. rank-deficient $m=5, r=3$), Theorem 2, $8\Phi(Q) > Q^2$ ($1 \le Q \le 600$), Sturm real-root counts for Proposition 5 ($N \le 11$), independent deterministic $\mathsf{P}$ white-box PIT cross-checked on 120 randomized instances and $10^{100}$-exponent tests, and Theorem 8 reductions.
   - Output (`exit 0`):
     ```text
     [indep] Wronskian Lemma 2, Theorem 1 (incl. rank-deficient m=5,r=3), Theorem 2 passed
     [indep] Exact totient sum Phi(Q) > Q^2/8 (Q<=600) & Sturm Prop 5 (N<=11) passed
     [indep] Independent P white-box PIT (120 cross-checks + 10^100 tests) & Thm 8 passed
     PASS
     ```

2. **Target verifier (`targets/koiran-0907.5575-varying-binomial-pit/verify.py`):**
   - Output (`exit 0`):
     ```text
     PASS
     ```
