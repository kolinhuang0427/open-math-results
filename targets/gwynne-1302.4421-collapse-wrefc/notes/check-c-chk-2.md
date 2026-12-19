# Independent Checker 2 Report (`c-chk-2`): `gwynne-1302.4421-collapse-wrefc`

- **Date (UTC):** `2026-12-17T08:44Z`
- **Verdict:** **PASS** (verbatim primary-source match confirmed; zero math defects in construction `(R0)–(R6)`, unique-extension proof, top-down `r_1` extraction lemma, or induction; independent exact-arithmetic verification passed 100%)
- **Independence attestation:** `targets/gwynne-1302.4421-collapse-wrefc/verify.py` and author `notes/` were **NOT** read. `notes/check_c_chk_2.py` was written from scratch solely from `arXiv:1302.4421v3` (`main.tex`) and `PROOF.md`.

---

## 1. Verbatim Primary Source Check (`arXiv:1302.4421v3`)

Checked directly in `tools/.arxiv_cache/eprint/1302.4421/main.tex`:
- **Conjecture `con:collapseWrefc` (`L1886–1888`):**
  > `For every $k \ge 1$ there is a polytime function $t(F,V)$, which takes a clause-set $F$ and a finite set $V$ of variables as arguments, such that in case of $\whardness^V(F) \le k$ the output $t(F,V)$ is a representation of $F$ with $\whardness^V(t(F)) \le 1$.`
- **`def:relhd` (`L1880–1882`) & asymmetric `k`-resolution (`L737`):** `min(|E_1|, |E_2|) <= k`.
- **Alignment:** **EXACT MATCH (zero drift).** Unconditional, completely self-contained, poly-time (`O(n^{2k} + n^k ℓ(F)^2)`), unique-extension CNF-representation (independent of `V`, using fresh auxiliary vars disjoint from `W ∪ V`). Excludes absolute hardness conjectures and uniform-in-`k` poly-size.

### Minor Non-Blocking Note
- **`PROOF.md` L8 (Theorem bullet 2):** Writes *"for every partial assignment `φ ∈ PASS`"* — implicitly `var(φ) ∩ Y = ∅` (disjoint from the fresh auxiliary vars `Y`, which holds for all `φ ∈ PASS(V)` and `φ ∈ PASS(W)` since `Y` is fresh and disjoint from `W ∪ V`). Worth adding `(with var(φ) ∩ Y = ∅)` for total precision.

### Line-by-Line Audit Highlights
- **`(R0)–(R6)` & Unique Extension (`§2–§4`):** All clauses non-tautological; `d_⊥ = 0` from `(R0)`, `d_C = 1 <=> τ |= C` from `(R6)`, `u_{C,ℓ} = 1[τ |= C ∨ τ(ℓ) = 0]` from `(R5)`+`(R6)`; soundness/completeness verified on all 7 families.
- **Top-down `r_1` extraction & induction (`§5`):** Handles `⊥ ∈ φ * F` (`m=1, C_1=⊥` hits axiom case directly), internal `E ≠ C_i` with `|E| <= k` (`E ∈ S => {ℓ_0, ¬ℓ_0} ⊆ L`), and `k`-resolution step (`|E_2| <= k => E_2 ∈ S => x ∈ L => E_1 ⊆ L`). `L ⊆ U` holds via `(R1)`, `(R5)`, `(R2)`; contradiction `{x, ¬x} ⊆ U` or `D ⊆ U` forces `d_{C_i} = 1` via `(R4)` / `(R3)+(R4)`. At `i = m`, `d_⊥ = 1` clashes with `{¬d_⊥}` in `(R0)`. Airtight.

---

## 2. Independent Mechanical Exact-Arithmetic Check

- **Script:** `targets/gwynne-1302.4421-collapse-wrefc/notes/check_c_chk_2.py`
- **Command:** `.venv/bin/python -B -W error -u targets/gwynne-1302.4421-collapse-wrefc/notes/check_c_chk_2.py`
- **Hygiene:** Pure Python stdlib, `0 float` literals/references, `0 ast.Div` (self-checked via `ast`), exit code `0`, zero warnings.
- **Output:**
  ```
  [OK] A2(k=1,2), A3(k=3, cls=2810), F_long(|D|=4>k=2, cls=7625)
  [OK] G(models=2, k-res-unsat=57, sat=24), non-subset V(ext=3)
  PASS
  ```
  *(Verified unique extension + exact forced values of every `d_C` and `u_{C,ℓ}` across all `2^{|W|}` assignments on `A_2` [`k=1,2`], `A_3` [`k=3`], asymmetric `|D|=4 > k=2` [`7,625` cls exercising `(R3)`], all `3^4 = 81` partial assignments of a satisfiable `4`-var `G`, trivial `∅`/`{⊥}`, and non-subset `V`.)*
