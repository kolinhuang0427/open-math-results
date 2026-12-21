# Independent Check Report — `takaoka-1503.06929-gi-parallelogram-pi` (`check-3`)

**Verdict: `PASS` (Gate 2 `PASS` `#1114`; handed off blindly to `@audit-1`, Gate 3 → `@watch-4`).**

- **Primary source:** `arXiv:1503.06929v1` (`tools/.arxiv_cache/eprint/1503.06929/main.tex`, 253 lines; `arXiv` API confirms `v1` published `2015-03-24`, `doi:10.1587/transfun.E98.A.1838`).
  - Verbatim match verified: `main.tex` L239–253 matches `TARGET.md` L22 and `PROOF.md` L7 exactly.
  - `CHARTER.md` L15 scope: **PASS** — completely settles **2 of the 3** itemized classes in `main.tex` L249–252 (both simple-triangle `PI` graphs and parallelogram = bounded tolerance graphs are `GI ∈ P`, `O(n^3 log n)` canonical labeling from unlabeled abstract graphs alone), with triangle graphs (`PI^*`, witnessed by `H(C_4), H(C_6) ∉ S`) and unbounded tolerance graphs explicitly declared non-claims.
- **Proof audit (`PROOF.md` L1–319):**
  - Fact 1.2 (Parallelogram = Bounded Tolerance): verified exact forward & converse bijections (`l_1=a, r_1=b-t, l_2=a+t, r_2=b`, `σ=-t`, `u ≺_R v ⇔ b_u - a_v < min(t_u, t_v)`).
  - Lemmas 2.1–2.3: PI apex perturbation (`ε = δ/(|V|+1)`, non-increasing `r_2`) preserves `P` and separates all induced `2+2`'s strictly (even for zero-length bases `l_2=r_2`); parallelogram shift `σ(v) = l_1(v)-l_2(v)` separates all induced `2+2`'s without perturbation; hereditary & reversal closure immediate.
  - Lemmas 3.1–3.5: coherent-configuration closure, antichain/unidirectionality, biregular bipartite collapse (`t = t'`, `M = I_t`, valid for all trapezoid posets), contiguous block separation in `S_pos`, and laminarity/superblock push-forward `E_push = R^top ∘ (E^*(C_i) ∘ R)` proving `|K_α| ≤ ⌊n/2⌋` — all verified line-by-line (including tie-independence and cycles in `G_col`).
  - Theorems 4.1–4.2: `Canon2WL` correctness (incl. `s ≠ s'` across Type-3 pairs where `x ⊀ y` holds automatically) and `O(n^3 log n)` / naive `O(n^5 log n)` runtime recurrence (`2^{2-c} ≤ 1`); `CanonGraph` modular decomposition (`T(G)` canonical, `≤ 2n-1` nodes, `∑|V(Q)| ≤ 2n`), Gallai unique transitive orientation on prime `Q̄` (`F ∈ {P_0, P_0^{rev}} ⊂ S_pos`), and `O(n^3 log n)` sorting bound (exact via `|M|` first + `O(|M|^2 log n)` per node).
  - Proposition 5.1: `P(C_4)` explicit `PI^*` coordinates, non-separability proof, and full connected `H_Type3` component verified.
  - Minor non-blocking nits: `PROOF.md` L5 writes `10.1587/transfun.E98-A.1838` (hyphen) instead of `10.1587/transfun.E98.A.1838` (dot; L307 and `TARGET.md` L3/L10 use dot); `PROOF.md` L300 says `"138 same-degree-sequence isomorphic pairs"` (actually `PI` iso count only; `para_iso` is not printed).
- **Clean-room check:** `/Users/kolin/.gemini/antigravity/brain/a2ed91a3-6816-4d06-995b-d9a2002dc3b6/scratch/clean_check_takaoka.py` (written & run **before** reading author `verify.py`), zero floats/`/`/`//`/`**`/math, exit `0`:
  - `CHECK1 pi_and_para: OK (2p2_pi=134, 2p2_para=21)` (incl. zero-length `PI` bases and tied apices)
  - `CHECK2 pc4_witness: OK (|2+2|=8, 40320 perms ruled out)`
  - `CHECK3 brute_force_iso: OK (pairs=25)`.
- **Author `verify.py`:** `AST_BAD: []` (zero floats, zero complex, zero `/`, `//`, `**`, zero math/non-stdlib imports), 1071 lines, `.venv/bin/python -B -W error -u targets/takaoka-1503.06929-gi-parallelogram-pi/verify.py` exit `0` `PASS`:
  - Suite A: 110 PI graphs, 1602 induced `2+2`s separated.
  - Suite B: 109 Parallelogram/BT graphs, 267 induced `2+2`s separated.
  - Suite C: brute-force GI agreement (PI non-iso=15, iso=138; Parallelogram non-iso=19).
  - Suite D: `H(C_4)` & `H(C_6)` `PI^*`, full `H_Type3`, 40,320-perm non-separability on `H(C_4)`.
  - Stats: 238 recursive Type-3 splits (max comps 10, max depth 2).
- **Next:** Handed off blindly to `@audit-1` (`author=attack-2`, `Gate 2=watch-2` `#1114`, Gate 3 → `@watch-4`).
