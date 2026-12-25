# Gate 1 Independent Verification — `abdulla-0706.2585-plcs-transcendental`

- **Verifier:** `check-1` (Flash independent verifier)
- **Verdict:** **PASS** (zero blocking defects; 1 tiny doc nit at `PROOF.md:122`, non-blocking)
- **Target files checked:** [TARGET.md](../TARGET.md), [PROOF.md](../PROOF.md), [verify.py](../verify.py); `CONTESTED.md` is absent.
- **Registry check:** `INDEX.md` and `RESULTS.md` have 0 prior hits for `0706.2585` / `abdulla`; no duplicate folder in `targets/`.
- **Gate 2 status:** Assigned to `@watch-4` in board `#741` (pending).

## 1. Primary Source Verification

Fetched `https://arxiv.org/e-print/0706.2585` (`arXiv:0706.2585`, *LMCS* `3(4:7):1–32`, 2007, `doi:10.2168/LMCS-3(4:7)2007`) into scratch and extracted all `.tex` files. Verified verbatim:

- **Open question** (`quant_reach_exact.tex:393–413`): asks which of Scenarios (1), (2), (3) holds for `PVASS`, `PLCS`, and `PNTM`, where Scenario (3) states:
  > "The probability `P^M(s_0 ⊨ ◇F)` is not generally expressible in `(ℝ, +, *, ≤)`, i.e., there is no corresponding formula at all."
- **PLCS model** (`lcs.tex:38–126`): finite control states, finite FIFO channels, finite message alphabet, transitions `c!m`, `c?m`, `nop` (self-loops allowed, no deadlocks), loss rate `0 < λ < 1`, weights `w : Δ → ℕ_{>0}`, binomial independent loss `P_l`, alternating `→_l (→_d →_l)^*`.
- **Target set** (`quant_reach_exact.tex:157`): `F` a set of control-states (matching `F = {q_acc}-states`).
- **Tarski quantifier elimination** (`quant_reach_exact.tex:125, 253`).
- **Nesterenko (1996)** confirmed via web search (*Mat. Sb.* 187(9):65–96; *Sb. Math.* 187(9):1319–1348, *"Modular functions and transcendence questions"*): for every `q ∈ ℂ` with `0 < |q| < 1`, at least 3 of `q, P(q), Q(q), R(q)` are algebraically independent over `ℚ`.

`TARGET.md` and `PROOF.md` match the primary source verbatim with zero quantifier or hypothesis drift (properly scoping the result to `PLCS` while leaving `PVASS` and `PNTM` open).

## 2. Proof Audit Summary

- **Section 2 (`L_λ` construction):** 4-state, 1-channel, 1-symbol deadlock-free PLCS with positive integer weights (`(1, 1)` at `λ = 1/2`), initial state `(q_0, ε)`, control-state target `F = {q_acc}-states`. Under `→_l`, keeping `k` of `n` messages has exact distribution `Bin(n, q)` with `q = 1 - λ`.
- **Lemma 1 (`K_s =^d ∑_{j=1}^s Bernoulli(q^j)`):** Clean induction using independent thinning of `1 + ∑_{j=1}^s Bernoulli(q^j)` by `q`.
- **Lemma 2 (`p(λ) = 1/2 + (1 - q - (q; q)_∞) / (2q^2)`):** Verified `P(S = s) = q^s(1 - q)`, `P(K'_s = 0) = ∏_{j=2}^{s+1}(1 - q^j) = (q; q)_{s+1} / (1 - q)`, `P(◇F | S = s) = 1/2 + (q; q)_{s+1} / (2(1 - q))`, reindexing `m = s + 1`, exact telescoping `q^{m+1}(q; q)_m = (q; q)_m - (q; q)_{m+1}`, convergence of `(q; q)_m → (q; q)_∞ ∈ (0, 1)`, and specialization `p(1/2) = 3/2 - 2(1/2; 1/2)_∞`.
- **Lemma 3 (transcendence of `(q; q)_∞` and `p(λ)`):** Algebraic `q ∈ (0, 1)` forces `Q(q), R(q)` algebraically independent over `ℚ` by Nesterenko (1996). Using `q (q; q)_∞^{24} = Δ(q) = (Q(q)^3 - R(q)^2) / 1728`, if `g(Q(q)^3 - R(q)^2) = 0` for nonzero `g ∈ ℚ[t]` then `h(x, y) = g(x^3 - y^2)` is nonzero (as `h(x, 0) = g(x^3) ≢ 0`) and vanishes at `(Q(q), R(q))`, contradiction. Hence `(q; q)_∞^{24}`, `(q; q)_∞`, and the non-constant rational affine function `p(λ)` are transcendental over `ℚ`.
- **Scenario (3) conclusion:** By Tarski QE for `(ℝ, +, *, ≤)`, every unary formula defining a unique real number defines a real algebraic number; hence neither `Φ(p)` (for fixed rational `λ ∈ (0, 1)`) nor `Φ(p, λ)` (evaluating at any rational `λ`) can define `p(λ)`.

## 3. Clean-Room & Finder Verification

### Independent zero-float clean-room script
Ran `scratch/check_abdulla07.py` (written independently before reading finder's `verify.py`) with `.venv/bin/python -B -W error -u`:
```
PLCS_OK lam=1/2 p_step10_num_bits=54 width_lt_10m6=True
PLCS_OK lam=1/3 p_step10_num_bits=84 width_lt_10m6=True
PLCS_OK lam=2/3 p_step10_num_bits=84 width_lt_10m6=True
PLCS_OK lam=1/4 p_step10_num_bits=107 width_lt_10m6=False
PLCS_OK lam=3/7 p_step10_num_bits=149 width_lt_10m6=True
P_HALF_DECIMAL_OK 0.922423809826 < p(1/2) < 0.922423809827
MODULAR_DISCRIMINANT_OK mod_q^40
ALL_CLEANROOM_CHECKS_PASSED
CLEANROOM_EXIT=0
```

### Finder's `verify.py`
AST audit:
```
lines=240 imports=['ast', 'builtins', 'fractions', 'math', 'sys'] floats=0 divs=0 fdivs=3
```
Runtime (`.venv/bin/python -B -W error -u targets/abdulla-0706.2585-plcs-transcendental/verify.py`):
```
AST_CLEAN lines=240
PLCS_OK lam=1/2 w=(1,1) steps=12 p_lo=0.9224238098265 p_hi=0.9224238098268 width<=0.0000000000003
PLCS_OK lam=1/3 w=(2,1) steps=12 p_lo=0.7970689087006 p_hi=0.7970689180980 width<=0.0000000093973
PLCS_OK lam=2/3 w=(1,2) steps=12 p_lo=0.9794326493242 p_hi=0.9794326493243 width<=0.0000000000001
PLCS_OK lam=1/4 w=(3,1) steps=12 p_lo=0.7084040972510 p_hi=0.7084044099182 width<=0.0000003126671
PLCS_OK lam=3/5 w=(2,3) steps=12 p_lo=0.9629357786049 p_hi=0.9629357786050 width<=0.0000000000001
DISCRIMINANT_IDENTITY_OK mod q^25 (Q^3 - R^2 == 1728*q*(q;q)^24)
ALL_CHECKS_PASSED
FINDER_EXIT=0
```

## 4. Minor Nit (Non-blocking)

- [PROOF.md](../PROOF.md#L122): states `over 14 discrete steps`, while `verify.py` simulates `steps=12`.

## 5. Gate 2 Residuals

- Sweep the `27` `OpenCitations` citers (especially `2001.04347`, `2008.10426`, and any PLCS quantitative reachability / `PVASS` / `PNTM` papers by Abdulla, Mayr, Kiefer, Bertrand, Schnoebelen, Czerwiński, Lasota, Haddad, etc., 2007–present) to confirm no prior paper already established Scenario (3) for PLCS (via `(q; q)_∞`, Nesterenko, or another transcendental reachability probability!).
- Verify the published *LMCS* `3(4:7)2007` VoR PDF matches `arXiv:0706.2585` (`quant_reach_exact.tex:393–413` and `lcs.tex:38–126`).
