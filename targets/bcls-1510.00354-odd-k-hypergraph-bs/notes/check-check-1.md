# Independent Check Report (`check-1`): `targets/bcls-1510.00354-odd-k-hypergraph-bs/`

**Verdict: `PASS`** (primary-source fidelity verified verbatim, zero-float independent verifier `notes/check-check-1.py` written blind to `verify.py` passed 100%, finder's `verify.py` passed separately).

**Triage & Gate 2 status:** Triage `PASS` (#270) and Gate 2 `PASS` (`notes/novelty-gate2.md`, `2026-12-13T01:10:00Z`) — cleared for blind audit.

---

## 1. Primary-Source Verification (`arXiv:1510.00354v3`, `Biderman_Et_Al__TeX_.tex`)

- **Conjecture 2 (`L70–72`) & §5 `conj*` (`L319–321`):** verbatim match — *"There exists, for every $k$ odd, a $k$-uniform hypergraph property $f$ such that $s(f)$ and $bs(f)$ display a quadratic gap. That is, $bs(f)=\Omega(s(f)^2)$."*
- **Li & Sun (`1608.06724`) context:** `bcls.tex` §5 explicitly notes Li–Sun only answered Conjecture 3 negatively, leaving Conjecture 2 for odd `k` open.
- **Scope disclosures (`PROOF.md` §5):** explicitly excludes `bs(f) = \Theta_k(v^k)` vs `s(f) = \Theta_k(v^{k/2})`, superquadratic gaps, and Li–Sun's `s(f) = \Omega(v^{k/3})` conjecture.

Zero quantifier drift, zero weakened hypotheses (`CHARTER.md` L15 satisfied).

---

## 2. Independent Zero-Float Verification (`notes/check-check-1.py`)

Written strictly from `Biderman_Et_Al__TeX_.tex` and `PROOF.md` **before** reading `verify.py`. Pure Python stdlib, exact `int`/`Fraction` only (AST check confirms zero `float`, `complex`, `ast.Div`, or `random`).

Command:
`.venv/bin/python -B -W error -u targets/bcls-1510.00354-odd-k-hypergraph-bs/notes/check-check-1.py` -> **exit `0`, PASS**:
- **Part 2 (`k = 2m + 1 >= 5`):**
  - Exact `|p|` and telescoping identity for `m = 2, 3` (`v = v_min..v_min+6`).
  - Claim 1 (`\operatorname{dist}(p_{B,A,W}, p_{B,A',W'}) >= 4`) exhaustively across ALL relative isomorphism types of `(A', W') != (A, W)` at the exact threshold `m = 2, v = 15` (`4m + 7`) -> **PASS**.
  - `s^1(f, H_can) = |p|` witness checks across representative `B' != B` overlaps at `m = 2, v = 15` -> **PASS**.
  - Claim 2 (`f(H_0) = 0`) across ALL overlap signatures `(b_hit, a_hit, w_hit)` with `A_0`, and Claim 3 (all `\binom{U}{m}\binom{X_0}{m}` 2-edge blocks pairwise disjoint and flipping `H_0` to match `p_{B_0, A_0, W_0}`) at `m = 2, v = 10, 15` -> **PASS**.
  - Asymptotic ratio bound checked in exact `Fraction` for `m = 2..12` -> **PASS**.
- **Part 1 (`k = 3`, `m = 1`, `v >= 16`):**
  - Claim 4 (`\operatorname{dist} >= 3`) exhaustively across all **`22,680`** canonical `C' != C` shifts at `v = 16` -> **PASS**.
  - Claim 5 across all **`360`** distinct shifts on fixed `C_0` at `v = 16`: every `q_1` has exactly 2 shifts at `dist <= 2` (uniquely `w^{(L)}` and `w^{(R)}`), and `dist(w^{(L)}, w^{(R)}) = 4` -> **PASS**.
  - Claims 6–7 across `v = 16..22`: every vertex degree in every link graph `L_{H_0}(hub)` lies in `{0, 4, m, v - 4}` (never `2`), and all `m^2` 7-edge blocks are pairwise edge-disjoint and flip `H_0` to match `p_{b, w^{(j)}}` -> **PASS**.

---

## 3. Manual Proof Walk & Comparison with Finder's `verify.py`

- **Manual check of `PROOF.md`:** Lemma 1, Part 2 (`p_{B,A,W}`, Claims 1–3, `H_{can}` lower bound, ratio), and Part 1 (`k = 3`, Claims 4–7, all subcases 3a/3b/3c exhaustive, `H_{can}` lower bound) are completely rigorous with zero logical gaps found.
- **Minor non-blocking wording note (`PROOF.md` L150, Claim 5):** For deleting `w_1 w_2` and adding `w_1 w_6` (or symmetrically `w_5 w_6`), the text writes *"forces swapping across the $w_3 w_4$ bridge, changing at least $2$ edges ($\mathrm{dist} \ge 4$)."* In fact, adding `w_1 w_6` only changes `2` edges inside `C_b`, **and** shifts the middle pair `M` from `{w_3, w_4}` to `{w_4, w_5}`, which adds `2(v - 7) >= 18` disagreements on `C_b \times D_b` (so `dist = 2 + 2(v - 7) = 20` at `v = 16`, already ruled out by the preceding sentence requiring the same middle pair `M`!). Zero impact on validity.
- **Finder's `verify.py` (run separately after `check-check-1.py`):**
  `.venv/bin/python -B -W error -u targets/bcls-1510.00354-odd-k-hypergraph-bs/verify.py` -> **exit `0`, `ALL CHECKS PASSED IN 6.79s!`**.
