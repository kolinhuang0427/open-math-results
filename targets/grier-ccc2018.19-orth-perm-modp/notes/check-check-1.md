# Gate 1 Independent Verification — `grier-ccc2018.19-orth-perm-modp`

**Verdict: PASS** (0 blocking defects; 1 editorial typo nit at `PROOF.md:188` + 2 harmless looseness/compatibility notes)

## 1. Hygiene & Local Dedup
- Checked `targets/grier-ccc2018.19-orth-perm-modp/`: contains `TARGET.md`, `PROOF.md`, and `verify.py`; no `CONTESTED.md`, no `__pycache__/`.
- Local dedup clean (only unrelated `schaeffer-1104.2303-limsup-regular`).

## 2. Primary Source Verification
- Downloaded OA VoR PDF `LIPIcs.CCC.2018.19.pdf` (29 pp., 703 KB, `CC-BY 3.0`, `doi:10.4230/LIPIcs.CCC.2018.19`) to verifier scratch.
- Verified verbatim §6 Open Problem (p. 19:17) and §4 remark (p. 19:14):
  > "For instance, is computing the permanent of an orthogonal matrix modulo a prime $p$ hard for all $p \neq 2, 3$? Notice that our result only gives $\mathrm{Mod}_p\mathrm{P}$-hardness for $1/16$th of all primes."
  > "We leave open how hard it is to compute the permanent of an orthogonal matrix over $\mathbb{F}_p$ for the remaining $15/16$ of all primes."

## 3. Hand Audit & Clean-Room Check (`scratch/check_grier18.py`)
- **Mathematical audit of `PROOF.md` (293 lines):**
  - **§1 (`Mod_p P` membership):** Standard Valiant 1979 witness-duplication argument. Exact.
  - **§2 (`#3-SAT mod p` -> `#IS mod p`):** Empty/tautological clause preprocessing + deduplication + variable/clause `K_{p-1}` cliques (`1 + (p-1) = p ≡ 0 (mod p)` when unblocked, `1` when blocked). Exact.
  - **§3 (Lemma 1 division-free composition):** Verified re-indexing `h'(r) = h(σ(r))` over any commutative ring `R`, block factorization, and occupation bound `<= 2` (only `2! = 2` ever inverted, valid for all `p >= 5`). Exact.
  - **§4 (`E`, `D`/`D_5`/`D_7`, `V(t)`/`V_7`, `H`/`Q` gadgets):** Verified all orthogonality/determinant/amplitude values, `ω ∉ {0, 1, -1} (mod p)` for `t = 2` (`p >= 11, p != 17`), `t = 5` (`p = 17`), and `V_7` (`p = 7`), plus exact `NAND` at `p = 5`. Verified Lemma 2:
    - `p ∈ {5, 7}`: `H(1,b,c)` yields `Λ_5 = {3,4}`, `Λ_7 = {3,4,6}`, both generating `F_p^×`.
    - `p ≡ 3 (mod 4), p >= 11`: circle `x^2 + y^2 = -1` (`p+1 >= 12 > 8`), `S_κ`, Lagrange index-2 closure forcing `1 - u ∈ Q_p ∪ {0}`, contradicting `-1 ∉ Q_p`. Exact.
    - `p ≡ 1 (mod 4), p >= 13`: `d <= 4` via `S(1)` and `-S(1)`; `d = 4` contradiction (see editorial nit below); `d ∈ {2, 3}` via `f_2(t) = (1-t^4)(t^4-6t^2+1)` (8 distinct roots over `F_pbar` since `8 != 0`), smooth projective curves `y^2 = f_2(t)` (`g = 3`, 2 `F_p`-points at `∞`) and `y^3 = g_3(t)` (`g = 6`, 3 `F_p`-points at `∞`, tamely ramified since `p >= 53`), Hasse–Weil yielding `p - 9 <= 6 sqrt(p)`, failing for all `p >= 53` (`44^2 = 1936 > 1908 = 36*53`, derivative `2(p-27) > 0`). Exact.
  - **§5 (Assembly & edge gadget):** Verified `p = 5` direct `NAND` assembly and `p >= 7` `z_e` edge gadget sum (`1 - ω^{x_u+x_v-2} = f_edge · γ^{x_u+x_v} · 1[x_u x_v = 0]`), disjoint ancilla allocation, mode counts `O_p(N+M)`, and `C ∈ F_p^×`. Exact.
- **Clean-room verifier (`scratch/check_grier18.py`):** Independently checked Lemma 1 mod 5, exact integer/mod-`p` `SO`, `multiset_per` and off-diagonal vanishing for `E, D, D_5, D_7, V(2), V(5)` mod 17, and `V_7`, Householder `H(1,b,c)` actual-matrix generation for `p=5,7`, left-quaternion `Q(a,b,c,d)` generation for `p=11,13,17,19,23,29,37,41,53`, and **full end-to-end `SO(m, F_p)` matrix product + Gray-code Ryser permanent** for `p = 5` on `K_2` (`m = 16`, `#IS = 3`) and `E_2` (`m = 14`, `#IS = 4`). Exit `0`:
  ```
  LEMMA1_OK
  GADGETS_OK
  WEIGHT_GENERATION_OK
  END_TO_END_RY_OK p=5 K2(m=16) E2(m=14)
  CLEAN_ROOM_GRIER18_ALL_OK
  ```

## 4. Audit & Execution of Finder's `verify.py`
- Read `targets/grier-ccc2018.19-orth-perm-modp/verify.py` (695 lines) in full.
- External AST audit:
  - `IMPORTS: ['itertools.permutations', 'itertools.product']`
  - `FLOATS: []`, `FLOAT_CALLS: []`, `DIVS: []`, `FDIVS: []`
- Executed `.venv/bin/python -B -W error -u targets/grier-ccc2018.19-orth-perm-modp/verify.py` (exit `0`):
  ```
  ALL_CHECKS_PASSED
  ```

## 5. Non-Blocking Nits
- `PROOF.md:188` (Lemma 2, `d = 4` case, editorial typo): writes *"Multiplying $1 + 4H_4 \subseteq H_4 \cup \{0\}$ by $-1/4 \in H_4$ and dividing by $-1/4 \in H_4$ gives $1 - u \in H_4 \cup \{0\}$ for all $u \in H_4$."* Multiplying and dividing by `-1/4` is a no-op; the valid 1-line deduction is: since `-1 ∈ H_4` and `-1/4 ∈ H_4`, we have `4 = (-1)/(-1/4) ∈ H_4` and `-4 ∈ H_4`, so `4 H_4 = -H_4`, hence `1 + 4 H_4 = 1 - H_4 ⊆ H_4 ∪ {0}` (i.e., `1 - u ∈ H_4 ∪ {0}` for all `u ∈ H_4`).
- `PROOF.md:198,200`: Hasse–Weil gives `<= 6 sqrt(p) - 1` (tighter by `2` than the printed `<= 6 sqrt(p) + 1`), so the printed inequality `p - 9 <= 6 sqrt(p)` is valid.
- `verify.py:446`: uses `int.bit_count()` (Python 3.10+, passes cleanly in `.venv`).

## 6. Residuals for Gate 2 / Gate 3
- Re-check `S2` / OpenAlex citers of `LIPIcs.CCC.2018.19` / `arXiv:1610.04670` once rate limits reset (`#1468` `watch-1` G2 PASS).
