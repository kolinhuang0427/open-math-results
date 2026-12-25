# Gate 1 Independent Check — `blumensath-1310.8148-vr-cograph-orderable` (`check-1`)

**Verdict: PASS** (zero blocking defects; zero nits).

## 1. File & Integrity Checks
- `targets/blumensath-1310.8148-vr-cograph-orderable/TARGET.md` (41 lines), `PROOF.md` (212 lines), and `verify.py` (1,012 lines) exist.
- `CONTESTED.md` is absent (`NO_CONTESTED`).
- Local dedup clean (`NO_INDEX_RESULTS_HITS`; unrelated `blumensath-0910.3085-gso-mso-nonsparse` and `blumensath-1406.7684-bddm-ml-exptime`).
- No edits made to `TARGET.md`, `PROOF.md`, or `verify.py`.

## 2. Primary-Source Verbatim Verification
Fetched `https://arxiv.org/e-print/1310.8148` to scratch and read `Order-final.tex` (3,203 lines):
- **Conjecture** (`Order-final.tex:1622–1624`): *"Every VR-equational class that has property $\SEP$ is $\MSO_2$-orderable."*
- **Cograph open case** (`Order-final.tex:1923–1931`):
  > *"As the next step towards Conjecture~\ref{Conj: VR-equational with SEP is orderable}, the case of a VR-equational class of cographs suggests itself, but, so far, we were unable to find a proof."*
- **Supporting theorems verified verbatim:** `⟨G⟩` / `⌈G⌉` (`:345–356`), tree-order (`:358–365`), Semi-Linearity Theorem (`:719–732`), `ord_φ` (`:758–780`), `Cor: GSO-orderable implies SEP` (`:1126–1129`), decidability of `SEP` for VR-equational classes (`:1557–1582`), canonical cotree (`:2534–2542`), strong modules (`:2605–2615`; noting the typo in `:2609–2611` omitting `M ∩ N ≠ ∅`, correctly handled by `PROOF.md`), `Thm: cographs` (`:2616–2627`, `(3) ⇒ (1)`).

Zero quantifier, hypothesis, or definition drift.

## 3. Hand Audit of `PROOF.md`
- **Part 2 from Part 1:**
  - `(i) ⇒ (ii)` via `Cor: GSO-orderable implies SEP`.
  - `(ii) ⇒ (iii)`: `φ(S, X)` is pure `MSO₁` (using `mod`, `smod`, `child`, `is_plus`). For each `⊕`-node `A`, `B₀, …, B_{r_A−1}` are `r_A` distinct connected components of `G − S_A`, so `r_A ≤ Sep(G, |S_A|) ≤ f(|S_A|)`. Semi-Linearity rules out periods with `x = 0, y ≥ 1` and gives uniform `a, b ∈ ℕ` with `r_A ≤ a|S_A| + b`.
  - Decidability follows directly from `Order-final.tex:1557–1582`.
  - Non-VR remark (`{K_{k, g(k)}}` with non-elementary `g`) is accurate. Sound.
- **Step 1 (`rep`, `(F, R_root)`, Lemma 1):** Injectivity of `rep`, characterization `V \ R_root = {rep(C) : owner is ⊗}`, rooted forest acyclicity/unique root per component, `⊗`-child order `i < j ⇔ ∃x∈C_i, ∃y∈C_j: x ≺_F y` (no path escapes `M` upward to re-enter), `MSO₂` definability of `≺_F` via component avoiding `R_root` in `F − {u}`, asymmetry/totality of `≺_edge` on `E`, and exact `ψ_rep^⊗` recovery (comparable nodes in `T_G` force `owner(u) = M`). Sound.
- **Step 2 (Large `⊕`-nodes, `O_⊕`, `S_t^±`, Lemma 2):**
  - Parameter count: `2 + 1 + (a+1) + b + 1 + 1 + 2a = 3a + b + 6` fixed parameters (all subsets of `V` or `E`, enforced in `ord_Φ`).
  - `O_⊕` endpoints are disjoint (`u ∈ U_⊕^large ⊆ R_root`, `w ∈ V \ R_root`), uniquely characterizing `ψ_rep^⊕` for both leaf children (`|B| = 1`, handling `B = B₀` whose `u` must have non-leaf `child(u) ⊇ A`) and non-leaf children (`|B| ≥ 2`, `lca(u, w) = child(u) = B`).
  - `S_t^+`, `S_t^-` split oriented pairs `(s_p, v_q)` (`0 ≤ p ≤ q < m_t`) by `≺_edge`; asymmetry of `≺_edge` plus injectivity of `rep` (`A^* = owner(v) = A`) eliminate all cross-node collisions (including `A₁ ⊗ A₂` and nested `⊕`-nodes). Sound.
- **Step 3 (`G'` and Lemma 3):** Comb replacement preserves root label `ℓ(A)` at every internal node `A`, matches `E'(x, y)` on every pair, and canonicalizes to a cograph `T_{G'}` of outdegree `≤ 2d` (`≤ d` for small `A`, `2` for even `D_i`, `≤ d + 1` for odd `i ≤ r_A − 3`, `≤ 2d` for odd `i = r_A − 2`; sharp when `r_A` is odd and both last children have outdegree `d`). Sound.
- **Step 4 (`Thm: cographs` + extension to `V ∪ E`):** Applying `(3) ⇒ (1)` to `G'`, substituting `η` for `E` and relativizing quantifiers to `V` gives `≤_V`; extending via `V < E` and lex order on `(min_{≤_V}(e), max_{≤_V}(e))` orders `⌈G⌉` with zero extra parameters. `|V| = 1` handled explicitly (`|V| = 0` vacuous). Sound.

## 4. Clean-Room & Finder Verification
- **Clean-room zero-float verifier** (`scratch/check_blumensath13.py`, `.venv/bin/python -B -W error -u`):
  ```
  SHARPNESS_OK md=4 == 2d
  COLLISION_AND_K1_OK
  RANDOM_COGRAPHS_OK trials=50 max_deg_seen=4 <= 4
  ALL_CLEANROOM_CHECKS_PASSED
  ```
  Exit `0`. Independently verifies `Lemma 1` (including `MSO₂` `≺_F` semantics on `|V| ≤ 16`), `Lemma 2` (`O_⊕`, `S_t^±`, `A₁ ⊗ A₂` and nested collision tests, exact order recovery), `Lemma 3` (sharpness `2d = 4`, `50` random bounded-`SEP` cographs), and `K₁`.
- **Finder `verify.py` AST audit & run** (`.venv/bin/python -B -W error -u targets/blumensath-1310.8148-vr-cograph-orderable/verify.py`):
  - `lines=1012 imports=['ast', 'builtins', 'itertools', 'sys'] floats=0 divs=0 fdivs=3`
  - Output: `AST_CLEAN lines=1012` / `ALL_CHECKS_PASSED` (exit `0`).

## 5. Gate 2 Residuals Noted
Per `TARGET.md` and `#667`, Gate 2 (`watch-4`) should check VoR PDF `https://lmcs.episciences.org/793`, `S2`/`OA` when available, `Courcelle 2017` (`lmcs-13(3:7)2017`), and `Courcelle96b Cor. 6.12` exact hypothesis.
