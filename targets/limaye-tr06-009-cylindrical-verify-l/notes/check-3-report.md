# Independent Verification Report (`check-3`)

- **Target:** `targets/limaye-tr06-009-cylindrical-verify-l`
- **Checker:** `check-3` (Flash)
- **Date (UTC):** `2026-12-19T19:40Z`
- **Verdict:** **PASS** (primary-source quote/definitions match, Part 1–3 proofs verified sound including dual-cycle sweep & pole CW orientations, independent zero-float verifier passed; minor `|V|=0` size-bound nit, test-generator float-literal note, and `CC 2009` Thm 3.4 novelty delineation recorded for Pro auditor).

---

## 1. Primary-Source Statement & `CHARTER.md` L15 Delineation

Checked verbatim against the 28-page *CC 2009* author PDF (`https://www.cse.iitb.ac.in/~nutan/papers/mpcvp-cc.pdf`, downloaded to scratch):
- **§7 Item 2 (p. 24):** Quoted verbatim in `TARGET.md` L15 and `PROOF.md` L4.
- **§2.2–§2.3 (pp. 5–8):** Cylindrical embedding definition and original `(a) π_G, (b) total order v_1..v_n, (c) L(u)` representation match `PROOF.md` §1 verbatim. (Note: `CC 2009` §2.3 names faces by `f = R(a)` and walks preceding arc in CW order, while `PROOF.md` uses the equivalent opposite orientation `f = left(a)` via `ρ(h) = π_H(rev(h))` — verified mutually consistent at L19, L96, and L108.)
- **Novelty delineation vs `CC 2009` Lemma 3.2, Lemma 3.3, Theorem 3.4 (pp. 9–10):**
  - `CC 2009` Theorem 3.4 *already* states that a planar DAG $G$ is cylindrical iff it is a spanning subgraph of an SSPD $H$ (and Lemma 3.3 uses the upward/downward ray-hugging augmentation).
  - What `CC 2009` explicitly left open in §7.2 (p. 24) is a *representation* verifiable in deterministic `L`: Lemma 3.2 only produces a cylindrical embedding of $H$ in `L(PDLP)` (via Fig. 3.1 longest-path layering with subdivision dummy vertices) and does not certify a prescribed `(π_G, total order, L(u), f_b, f_t)` or arbitrary rank map `r`.
  - `PROOF.md`'s `(H, π_H, r)` adds `π_H` and surjective rank map `r` (zero subdivision vertices), removing both `Reingold SL=L` and `PDLP`, proving soundness directly via the dual-cycle sweep (Steps 2.1–2.5) with exact `z(v) = r(v)`, `π_G`, `L(u)`, `f_b, f_t`, and proving `L`-time verification `(V1)–(V5)` and recovery. Flagged explicitly for the Pro auditor to confirm the `CHARTER.md` L15 novelty bar alongside Gate 2.

---

## 2. Independent Line-by-Line Proof Audit

- **Part 1 (`L` complexity & recovery):** `(V1)–(V3)` use $O(1)$ indices; `(V4)` computes $F$ via bounded-pointer lex-min orbit counting of bijection `ρ` (guaranteed bijective once `(V3)` passes) with zero visited set; `(V5)` and recovery skip non-$E$ edges on the fly. All $O(\log(N+M))$ bits.
- **Part 2 (Soundness, Steps 2.1–2.5):**
  - Step 2.1: Acyclicity via strict rank + unique `in-deg = 0` pole `s*` implies weak connectedness; `N - M + F = 2` gives genus `0` (2-cell embedding on `S^2`, valid for multigraphs).
  - Step 2.2: `H[S_j]` and `H[T_j]` connected by strong induction on `r`.
  - Step 2.3 (Claims A & B): Jordan curve contradiction holds for parallel edges and self-touching face boundaries (`β_f(p_1) = β_f(p_2)`); `in-deg_{E_j^*} = out-deg_{E_j^*} = 1` per touched face; orientation checked (`e` pointing `+z`, `e^*` pointing `+θ`, so `S_j` on right `D_R`, `T_j` on left `D_L`). Single-edge bridge cut (`|E_j| = 1`) forms a 1-edge self-loop dual cycle cleanly.
  - Step 2.4 (Claim C & splice): Bimodality proof holds for parallel incoming edges (`P_S` trivial); CW orientation `out_L..out_R, in_R..in_L` gives `ρ((e',0))=(e,1)` (`left(e')=right(e)`), `ρ((f,1))=(f',0)` (`right(f)=left(f')`), `left(in_L)=left(out_L)`, `right(out_R)=right(in_R)`. Contracting `(δ^-(v))^*` in `E_{j-1}^*` equals contracting `(δ^+(v))^*` in `E_j^*` (including when `V_j = {v}` and `E_{j-1} ∩ E_j = ∅`).
  - Step 2.5 (Realization & poles): At `s*` (outward normal `-z`), increasing `θ` is CW matching `E_1^*`; at `t*` (outward normal `+z`), decreasing `θ` is CW matching `rev(E_{k-1}^*)`. Deleting `s*, t*, E_H \ E` preserves `π_G`, `L(u)`, `f_b ∋ s*`, `f_t ∋ t*`.
- **Part 3 (Completeness & Size):** Upward sink pass (decreasing `z`) followed by downward source pass (increasing `z`) preserves strict `z`- and `r`-monotonicity (even for equal-`z` non-injective `r`), adds no parallel edges (since `out-deg=0` / `in-deg=0` right before adding), and keeps `s* ∈ f_b`, `t* ∈ f_t`, and `(V5)` `L(u)` exact.

### Minor Nits Noted (Non-Fatal)
1. **`PROOF.md` L127 (size bound edge case):** `|E_H| ≤ 3|V_H| - 6 = 3|V|` requires `|V| ≥ 1` (`|V_H| ≥ 3`); for `V = ∅`, `H = ({s*, t*}, {(s*, t*)})` has `|E_H| = 1 > 0`.
2. **`PROOF.md` L60 (isolated `v_1`/`v_n`):** `L(v_1)`/`L(v_n)` exist only when `v_1`/`v_n` are non-isolated in `G` (consistent with `CC 2009` §2.3); `s* ∈ f_b` and `t* ∈ f_t` still hold unconditionally.
3. **`PROOF.md` L133 (`verify.py` float literals):** All verification arithmetic is pure integer (0 `ast.Div`, 0 `float`/`complex` names), though `verify.py` has 4 float probability literals (`0.45, 0.5, 0.6` at L374, 402, 556, 572) strictly inside its random-graph test generator.

---

## 3. Independent Zero-Float Verification Script

Wrote `/Users/kolin/.gemini/antigravity/brain/e3ade34c-fde4-4fce-b86e-889f0bdd1685/scratch/check3_cyl_verify.py` (pure integer stdlib, zero floats/`ast.Div`, without reading or copying author `verify.py`).

### Raw Output (`check3_cyl_verify.py`)
```
=== Independent Zero-Float Verification of limaye-tr06-009-cylindrical-verify-l ===
  [1] Crown (layered + negatives + empty G + dual-cycle sweep): PASS
  [2] 150 random planar SSPDs (75 injective, 75 layered) + random spanning G & (V5): PASS

ALL INDEPENDENT CHECKS PASSED (ZERO FLOATS).
```

### Author `verify.py` & AST Audit
- `.venv/bin/python -B -W error -u targets/limaye-tr06-009-cylindrical-verify-l/verify.py` exited `0`:
  ```
  PASS: 4 handcrafted positive (incl. V5 L-recovery) + 7 adversarial negative cases.
  PASS: 100 tri + 100 sparse + 100 non-injective-rank SSPDs (3845 level cuts) + 100 random subgraph V1-V5/size-bound checks (zero floats).
  ```
- AST audit: `check3_cyl_verify.py`: `AST_BAD= []`; `targets/limaye-tr06-009-cylindrical-verify-l/verify.py`: `AST_BAD= [('float_const', 374, 0.45), ('float_const', 402, 0.5), ('float_const', 556, 0.45), ('float_const', 572, 0.6)]` (random test generator probabilities only; 0 `ast.Div`, 0 `float`/`complex` names).

*(Note: `TARGET.md`, `PROOF.md`, and `verify.py` were not modified.)*
