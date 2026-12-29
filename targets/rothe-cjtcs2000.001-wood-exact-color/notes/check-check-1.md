# Gate 1 Check — `rothe-cjtcs2000.001-wood-exact-color` (`check-1`)

**Verdict: PASS** *(main theorem and proof are completely sound; 2 tiny non-blocking nits noted below)*

## 1. Files & Primary Source Verified
- `TARGET.md` (47 lines), `PROOF.md` (142 lines), and `verify.py` (386 lines) exist; no `CONTESTED.md`.
- Local dedup clean (`targets/*rothe*` has only the distinct `DD-SEQ` and `SL-SEQ` siblings; `INDEX.md`/`RESULTS.md` have 0 hits for `WOOD-EXACT-COLOR`).
- Primary source checked directly in `scratch/rothe00/cj00-01.pdf`:
  - `WOOD` algorithm definition (numbered p. 12–13 / PDF p. 14–15): exact match with `PROOF.md:13-22` (rules `(1), (2), (3a–c), (4a–b)` + Stage 2 `DD-SEQ`; the PDF p. 15 prose typo `"minimum degree"` does not affect the proof since every vertex left uncolored after Stage 1 has `deg_G = 2` and `deg_uncol = 0`).
  - Open question (numbered p. 14 / PDF p. 16): verbatim match with `TARGET.md:21`.

## 2. Proof Audit — SOUND
- **Upper bound (`∈ P^{NP}_{||}`):** `2n` parallel non-adaptive `NP` queries compute `χ(G)` and `wood(G)` (`O(n^3)` verification of non-increasing `sim_G` pair order, Stage 1 simulation, and Stage 2 `DD`-order); accept iff `wood(G) = χ(G)` (with `n = 0` accepted immediately).
- **Cores & Parameters:** Complete joins `A_0 = ⊕ G_{2j}`, `A_1 = A_0 ⊕ K_2`, `B_0 = ⊕ G_{2j-1}` give `χ(A_0), χ(B_0) ≥ 3d ≥ 3`, `χ(A_1) = χ(A_0) + 2`, and `χ(A_0) = χ(B_0) + 1` iff `t` is odd (`χ(A_0) = χ(B_0)` if `t` is even). `s_A = s_B = |V(A_1)| + |V(B_0)| + 20`, `s_3 = s_B + 100`, `s_2 = s_3 + 100`, `s_1 = s_2 + 100` satisfy `s_A > max(χ(A_1), χ(B_0) + 3, |V(A_1)|, |V(B_0)| + 6)`.
- **Chromatic numbers:** `χ(A_0^{good}) = χ(A_1) = χ(A_0) + 2`, `χ(B_0^{bad}) = χ(B_0) + 2` (color `a_i↦1, b_i↦2, z_{i,k}↦3`, `B_0` in `{3..χ(B_0)+2}`, `v'↦ψ(v)`, `x_{v,k}↦1`), so `χ(G) = max(χ(A_0) + 2, χ(B_0) + 2)`.
- **Complete similarity table:** Every pair verified: `{a_i, b_i}` has `sim = s_i + |V(B_0)|` (strictly decreasing), `{v, v'}` has `sim = s_A = s_B`, and every other non-adjacent pair (`{u,w}⊆V(A_1)`: `≤ |V(A_1)|-2`; `{u,w}⊆V(B_0)`: `≤ |V(B_0)|+4`; `{a_i,a_j}`/`{b_i,b_j}`: `|V(B_0)|+1`; `{v', w}` for `w ≠ v`: `0`; `{x_{v,k},x_{v,k'}}`/`{z_{i,k},z_{i,k'}}`/`{z_{i,k},u}`: `2`; `{z_{i,k},a_j}`/`{z_{i,k},b_j}`/`{x_{v,k},w}`: `≤ 1`; cross-component/edge: `0`) lies strictly below `s_A`.
- **Lower bound:** Every run of `WOOD` starts with `{a_1, b_1}, {a_2, b_2}, {a_3, b_3}`, assigning `a_i, b_i ↦ i` (`i = 1, 2, 3`) via rule `(4b)`, forbidding `{1, 2, 3}` on all of `V(B_0)` and forcing `wood(G) ≥ max(χ(A_0) + 2, χ(B_0) + 3)`.
- **Upper bound:** Grundy-canonical optimal colorings `ψ_A : V(A_1) → {1..χ(A_1)}` and `ψ_B : V(B_0) → {4..χ(B_0)+3}` exist in `≤ n^2` steps without raising max color; ordering `{v, v'}` by increasing `ψ_A(v)` then increasing `ψ_B(v)` assigns `c(v) = c(v') = ψ(v)` via rule `(4b)` (with `deg(v') = s_A > c`, keeping the used-color set gap-free `{1..c}`). Afterward only degree-2 vertices `x_{v,k}, z_{i,k}` remain uncolored with `c ≥ 6 > 2`, so rules `(3a)`/`(4a)` skip all remaining pairs until `sim = 0`, and Stage 2 (`DD-SEQ`, static or dynamic) colors every `x_{v,k}, z_{i,k}` in `{1, 2}` with zero new colors.
- **Parity:** `wood(G) = χ(G) ⇔ χ(A_0) = χ(B_0) + 1 ⇔ t` is odd `⇔ x ∈ L`. Polynomial size `O(N^2)`.

## 3. Clean-Room & `verify.py` Verification
- **Clean-room verifier** (`scratch/check_rothe00_wood.py`, zero floats, written before reading `verify.py`), run with `.venv/bin/python -B -W error -u`:
  - Exit `0`, `CLEANROOM_ROTHE00_WOOD_ALL_OK`: exact paper-gap `(20, 100)` literal graphs `K3_K3_exact` (`n=930, chi=5, wood=6`) and `K4_K3_exact` (`n=972, chi=6, wood=6`), plus `C5_K3_small` (`n=346, chi=5, wood=6`) and `K4_C5_small` (`n=382, chi=6, wood=6`); full `C(n, 2)` similarity check, witness `WOOD` simulation, and 3 adversarial randomized tie-break runs each.
- **Finder's `verify.py`** (`lines=386`):
  - AST audit: `imports=['ast', 'pathlib']`, `floats=[]`, `float_calls=[]`, `divs=[]`, `fdivs=[]`.
  - Run `.venv/bin/python -B -W error -u targets/rothe-cjtcs2000.001-wood-exact-color/verify.py`: exit `0`, `ALL_CHECKS_PASSED` (`LEMMA4_CANONICAL_OK sat=3 unsat=4`, `FULL_WOOD_SIM_D2_OK t=0..4`).

## 4. Non-Blocking Nits
1. `PROOF.md:83-90`: minor drafting duplication (`ψ_A, ψ_B` ordering sentence appears at lines 83–85 right before Grundy-canonicalization is introduced at lines 90–92).
2. `PROOF.md:136`: states `verify.py` embeds Lemma 4 graphs `G_1..G_4` inside `G`; in fact `verify.py:124-136` uses `K_3`/`K_4` proxies inside `G` (testing a 1-clause SAT and 3-clause UNSAT Lemma 4 graph separately at `verify.py:322-345`), and uses compact gaps `(8, 4)` inside `G` while checking the `(20, 100)` inequalities separately (exact `(20, 100)` graphs confirmed by clean-room above). Also `sim_pos` scans all 2-hop pairs (mathematically equivalent to all `C(|V|, 2)` pairs).

## 5. Residuals (Gate 2/3)
- Awaiting `watch-1` Gate 2 note on `WOOD-EXACT-COLOR` (same pure-OA *CJTCS* 2000 Art. 1 source cleared on `DD-SEQ` `#1056`/`#1083`, `SL-SEQ r=1` `#1129`, and `SL-SEQ r>1` `#1153`, carrying GRRW'10 Ch. 7 paywalled residual and `OA $0`/`S2 429` cooldown).
