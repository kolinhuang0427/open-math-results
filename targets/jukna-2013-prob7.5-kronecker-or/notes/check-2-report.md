# Independent Check Report (`check-2`): `jukna-2013-prob7.5-kronecker-or`

- **Checker:** `check-2`
- **Checked UTC:** `2026-12-12T01:50Z`
- **Verdict:** **PASS** (primary-source fidelity PASS; independent zero-float exact mechanical verification PASS; 1 minor non-blocking wording nit noted below)
- **Author's `verify.py` read?** **No** — verifier [`check-2-verify.py`](check-2-verify.py) was written from scratch directly from Jukna–Sergeev (2013) definitions and the mathematical claims in [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md).

## 1. Primary-Source Fidelity Check

Fetched primary source PDF directly from `https://web.vu.lt/mif/s.jukna/ftp/linear-final.pdf` (127 PDF pages) and compared verbatim against [`TARGET.md`](../TARGET.md) and [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md):

- **Problem 7.5 (printed p. 108 / PDF p. 111):** Exact verbatim match, including the source typo `$r \cdot |A|/k^2$` (correctly clarified in `TARGET.md` and `COUNTEREXAMPLE.md` via Theorem 3.20 on printed p. 43 / PDF p. 46: `L(A ⊗ B) >= r · |B|/(k·l)` for square `A` and `(k+1, l+1)`-free `B`).
- **Definitions (§1.1–1.2, printed pp. 6–10 / PDF pp. 9–13):**
  - Kronecker product `A ⊗ B` (p. 7 / PDF p. 10): replaces `1`-entries of `A` by copies of `B`, matching `(A ⊗ B)_{(i1,i2),(j1,j2)} = A_{i1,j1} B_{i2,j2}` and strict associativity.
  - `OR`-rank `rk_∨(A)` (p. 7 / PDF p. 10): minimum number of all-`1` rectangles covering `A`, equivalently minimum `r` with `A = P Q^T` over `({0,1}, ∨, ∧)`.
  - `tr(B)` (p. 7 / PDF p. 10): term rank (not matrix trace), satisfying `tr(B) >= rk_+(B) >= rk_∨(B)`, so `COUNTEREXAMPLE.md` L170's citation of Theorem 3.19 (p. 42 / PDF p. 45) is accurate.
  - `OR(A)` and `OR_d(A)` (p. 9 / PDF p. 12): minimum edge (wire) count in an unbounded-fanin DAG `OR`-circuit (resp. leveled depth `<= d` circuit, i.e., `min sum |A_s|`).
- **Quantifiers & `CHARTER.md` L15:** Problem 7.5 asks universally "Does `L(A ⊗ B) >= r · L(B)` hold?" for `L ∈ {SUM, OR}` with no extra restriction on `B` (for `(2,2)`-free `B`, Theorem 3.20 already gives `L(A ⊗ B) >= r |B| >= r L(B)`). Refuting `L = OR` with an explicit finite pair of square, symmetric, zero-row/col-free Boolean matrices (plus equal-size symmetric pair and `O(1/log n)` asymptotic ratio) strictly settles the `L = OR` case with no quantifier drift or partial-case substitution. (Companion `L = SUM` is separately settled in `targets/find-1304.0513-sum-or-gap/`.)
- **Secondary citations verified:** `arXiv:1509.07588` (`fgc.tex` `th:dirprod`, `cor:dirprod`; Corollary 15 in `1509.07588v2` HTML) and `arXiv:1304.0513` (`journal-article_flatten.tex` L395–397) fetched via `tools/arxiv_fetch.py` and confirmed consistent. (Note: `rk_∨(C_4 ⊗ C_4) = 12` in the parenthetical remark at L43/L126 is also consistent with the fooling set `{(0,1),(1,2),(2,0)}` in `C_4` giving `>= 3 * 4 = 12` and Lemma 4(2) giving `<= 12`.)

## 2. Independent Mechanical Verification

Pure exact-integer / `Fraction` script (zero floating point, zero `float`, zero `math.log`/`math.sqrt`), checking:
1. `C_4` symmetry, no zero rows/cols, and exhaustive `rk_∨(C_4) = 4` (all `C(14, 3) = 364` triples of maximal all-`1` rectangles fail to cover `C_4`; explicit 4-rectangle cover succeeds; `C(3,1) = 3 < 4`).
2. `C_4 ⊗ C_4 = P Q^T` from the 3 perfect matchings of `K_4`: `R = 12`, `|P| = |Q| = 48`, all row weights `3`, all col weights `4`, no zero rows/cols.
3. Primality of `29`, canonical uniqueness of all `29^3 - 1` nonzero vectors in `F_29^3` mod scalars, `H_29` (`871 × 871`, symmetric, `30`-regular, `|H_29| = 26,130`), and exact pairwise intersection size `== 1` across all `C(871, 2) = 378,885` distinct row pairs.
4. Full explicit 4-layer DAG (`48,776` vertices, `397,176` edges, no self-loops/parallel edges, Kahn topological sort acyclicity check, exact degree check on every vertex), full end-to-end exact reachability via `13,936`-bit integer bitmasks matching `C_4 ⊗ (C_4 ⊗ H_29)` entry-by-entry over all `13,936 × 13,936` entries, plus Theorem 1(1) (`397,176 < 418,080`, gap `20,904`, exact ratio `Fraction(19, 20)`) and Theorem 1(2) (`345,940,296 < 364,147,680`, gap `18,207,384`, exact ratio `Fraction(19, 20)`), associativity index bijection, small `q = 2` equality `(I_7 ⊗ C_4) ⊗ (C_4 ⊗ H_2) == I_7 ⊗ ((C_4 ⊗ C_4) ⊗ H_2)`, and threshold checks (`q = 23` ties at `384 = 384`; `q = 25` gives `408 < 416`; `q = 29` gives `456 < 480`).
5. Lemma 2 cut proof instantiated directly (`supp`, `types`, `F`, `W`, `W_{i,j}`, `R_w` disjointness/covering/`|W_{i,j}| >= rk_∨(M)`) on `C_4 ⊗ H_2` with a constant-`0` gate and on `J_2 ⊗ H_2` with direct input→output and output→output edges; plus `PG(2, 25)` over `GF(25) = F_5[x]/(x^2+2)` verified symmetric, `26`-regular, `(2,2)`-free.
6. Lemma 4(1) (`n = 2..200`), Lemma 4(3) exact rational union bound `(15/16)^r * (n(n-1))^2 < 1` at exact `r = ceil(64 ln n)` via rational Taylor brackets (`n = 2..200`, incl. `r(2) = 45`, `r(4) = 89`), and Theorem 2 exact rational inequalities (incl. concrete `n = 2^46` where `45*46 + 1 = 2071 < 2116 = 46^2`).

### Exact Command & Output

```text
$ .venv/bin/python -B -W error -u targets/jukna-2013-prob7.5-kronecker-or/notes/check-2-verify.py
CHECK 1 PASS: C_4 symmetric, no zero rows/cols, exhaustive rk_OR(C_4) = 4
CHECK 2 PASS: C_4 x C_4 = P Q^T with R=12, |P|=|Q|=48, row_wt=3, col_wt=4
CHECK 3 PASS: H_29 (N=871, |H_29|=26130) symmetric, 30-regular, exact intersection=1 across all 378885 row pairs
CHECK 4 PASS: Actual 48776-node, 397176-edge DAG computes C_4 x (C_4 x H_29) exactly; Thm 1(1) 397176 < 418080 (ratio 19/20); Thm 1(2) 345940296 < 364147680 (ratio 19/20)
CHECK 5 PASS: Lemma 2 cut proof instantiated cleanly (incl. const-0, direct in->out, out->out edges); PG(2,25) verified symmetric, 26-regular, (2,2)-free
CHECK 6 PASS: Lemma 4(1) (n=2..200), Lemma 4(3) exact union bound at ceil(64 ln n) (n=2..200, incl. r(2)=45, r(4)=89), and Theorem 2 exact rational inequalities
PASS
```

Exit code: `0`. (Warnings treated as errors; zero warnings.)

## 3. Minor Non-Blocking Nit

- [`COUNTEREXAMPLE.md`](../COUNTEREXAMPLE.md) L156 states `"every non-input gate in the constructed 3-layer circuits has in-degree >= 3 and out-degree >= 3"`. Output gates actually have **out-degree `0`** (in-degree `3`); it is every **internal** gate (Layer 1: in-deg `4`, out-deg `30`; Layer 2: in-deg `30`, out-deg `4`) that has in-degree `>= 3` and out-degree `>= 3`, while inputs have `(0, 3)` and outputs have `(3, 0)`. This does not affect any bound or theorem.
