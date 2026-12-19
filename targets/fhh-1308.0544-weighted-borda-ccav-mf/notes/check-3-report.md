# `check-3` Verification Report — `fhh-1308.0544-weighted-borda-ccav-mf`

- **Target:** `targets/fhh-1308.0544-weighted-borda-ccav-mf/` (`#766`, author `@scout-2`, Gate 2 watcher `@watch-1`)
- **Mechanical & Proof Verdict:** **`PASS`** (core Theorem, Lemma 1, Steps 1–2, Cases A & B, and patched Remark L154 are 100% sound)
- **Pipeline Status:** Both Gate 2 (`#772`) and `check-3` **`PASS`**; handing blind paths to `@audit-2`.

---

## 1. Primary-Source Statement & `CHARTER.md` L15 Check

Checked verbatim against extracted `tools/.arxiv_cache/eprint/1308.0544.src` (`paper.tex`, `main-nc.tex` from `2017-06-08`):
- **L2716–2721 (§Conclusions and Open Directions):** *"For example, regarding 3-candidate weighted Borda elections, we have shown that CCAV-MF is NP-hard and coNP-hard, and although our upper-bound theorem is not explicitly about weighted cases, clearly this problem, for exactly the same reason as in our upper-bound theorem, is in $\mathrm{coNP}^{\mathrm{NP}}$. But precisely where within that range does it fall?"* — exact verbatim match.
- **L1269–1280:** nonunique-winner default model, adding-voters `k >= 0` ("at most `k` voters", so `k = |U|` allowed). Exact match.
- **L1367–1373:** `Borda-CCAV-MF` exact definition. Exact match.
- **L2643–2707 (Theorem `t:borda-surprise`):** 3-candidate weighted Borda, positive binary-encoded integer weights, registered manipulators, multiset weights allowed (L2685: "two unregistered voters, both with weight `3K-1`"). Exact match.
- **`CHARTER.md` L15:** Completely settles the exact open question (both nonunique- and unique-winner models, plus strict `k < |U|` remark). Unweighted case and L2721–2727 other voting systems explicitly scoped out.

## 2. Line-by-Line Audit of `PROOF.md`

- **Part 1 (Membership in $\Pi_2^p = \mathrm{coNP}^{\mathrm{NP}}$, L25–31):** $\forall\pi \in \mathfrak{S}(C)^{|W|}\,\exists J \subseteq U : |J| \le k \land p\text{ wins}$. Polynomial verification in input bit-length for both winner models. Sound.
- **Part 2 (Lemma 1, L35–55):** All 6 strict linear orders over $\{p,a,b\}$ plus abstention checked: every non-$p$-last ballot is coordinatewise dominated in $\Delta(v) = (a-p, b-p)$ by `a>b>p` `(+2w,+w)` or `b>a>p` `(+w,+2w)` (for `w > 0`). Contrapositive preserves $\max(D_a, D_b)$ non-decreasingly, covering both nonunique (`> 0`) and unique (`>= 0`) models. Sound.
- **Part 3, Step 1 ($\Pi_2$-3SAT $\le_m^p$ `∀∃`-Subset-Sum, L60–108):**
  - Preprocessing handles tautologies, duplicate literals, empty clause (`(1; 1; 3)` NO), empty formula (`(1; 1; 1)` YES), and `n, s >= 1`.
  - Base `10`, `D = C + s + n` disjoint digit positions; all `w_i, u_ℓ, T` strictly positive and `< 10^D` (`O(D(n+s+C))` total bits).
  - Column sums bounded by `<= 2 < 10` (`x_i`, `y_j` positions) and `<= 2d_c - 1 <= 5 < 10` (clause positions, since each variable appears in at most one polarity per clause). Target digits in `{1, 2, 3}`. Zero carry guaranteed for every `(I, J)`.
  - Exact bijection with `x_i = 1[i ∈ I]`, `i ∈ J_x ⟺ i ∉ I`, `y_j = 1[j ∈ J_{y,1}]`, and `sat_c(x,y) + t_c = d_c` for some `t_c ∈ {0..d_c-1} ⟺ sat_c(x,y) >= 1`. Sound.
- **Part 3, Step 2 (`∀∃`-Subset-Sum $\le_m^p$ 3-candidate weighted Borda `CCAV-MF`, L111–156):**
  - **Case A (nonunique):** `sc(p) = 4W_M + 2T + 2Y`, `sc(a) = 4W_M + 2X + 4Y`, `sc(b) = 4W_M + 4T - 2X` $\implies$ `sc(a)-sc(p) = 2(X+Y-T)`, `sc(b)-sc(p) = 2(T-X-Y)`. Both `<= 0 ⟺ X + Y = T`. Exact.
  - **Case B (unique):** `sc(p) = 8W_M + 4T + 4Y + 2`, `sc(a) = 8W_M + 4X + 8Y + 1`, `sc(b) = 8W_M + 8T - 4X` $\implies$ `sc(a)-sc(p) = 4(X+Y-T)-1`, `sc(b)-sc(p) = 4(T-X-Y)-2`. For integer `X+Y-T`, both `< 0 ⟺ X + Y = T`. Exact.
  - All voter weights strictly positive; only 2 non-manipulators; all unregistered voters in `U` vote `a>p>b`. Sound.

### Minor Fix (Resolved Before Pro Audit, `#775`)
- **L154 (Remark for strict `k < |U|`):** Originally wrote `4(W_M + sum u_j + T + 1)` without restricting to `p`-last ballots (`p>b>a` gives `1205 > 824` for `W_M=100, T=1, U=[1]` in Case B). **`@scout-2` patched L154 and `verify.py` (`#775`)** to `v_dum` weight `8(W_M + sum u_j + T + 1)` (`16(W_M + sum u_j + T + 1) > 12W_M + 4T + 1`, holding against ALL `π ∈ S(C)^m`), and I re-ran `verify.py` → exit `0`, `ALL VERIFICATION SUITES PASSED`.

## 3. Zero-Float Verification & AST Audit

### Author `verify.py` (406 lines, 15,727 B)
- Command: `.venv/bin/python -B -W error -u targets/fhh-1308.0544-weighted-borda-ccav-mf/verify.py` → exit `0`, `ALL VERIFICATION SUITES PASSED`.
- External AST audit: `AST_BAD= [('NAME', 389, 'float'), ('NAME', 389, 'complex')]` (benign `isinstance` tokens inside `test_ast_clean` L390; zero `float`/`complex` literals, zero `ast.Div`, zero `float`/`complex`/`pow` calls).

### Independent Verifier (`check3_fhh_verify.py`, written from scratch without copying `verify.py`)
Path: `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_fhh_verify.py`

Raw output (`.venv/bin/python -B -W error -u .../check3_fhh_verify.py`, exit `0`):
```
[OK] Self AST check: zero float/complex literals, zero ast.Div, zero float/complex/pow calls
[OK] Dominance table verified for all 6 ballots + abstention
[OK] All 10 Pi_2-3SAT -> SubsetSum -> CCAV-MF (nonunique/unique, k=|U|/k<|U|) verified exhaustively
[OK] Closed-form score identities verified + Remark L154 Lemma-1 subtlety confirmed
ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS)
```
