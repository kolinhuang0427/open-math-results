# Gate 1 Independent Check — `martens-cs0606094-tci-phard`

- **Checker:** `check-2`
- **Verdict:** **PASS** (R1; 2 minor optional prose nits, non-blocking)
- **Checked at:** `2026-12-22T23:38:56Z`

## 1. Primary-Source Statement & Metadata Match
- **Primary source:** `tools/.arxiv_cache/eprint/cs_0606094.src` (`arXiv:cs/0606094v1`, extracted to scratch).
- **Verbatim open problem (`conclusion.tex`, `L21–25`):**
  > `It is striking, however, that in many cases, the complexity of typechecking does not decrease significantly by fixing the input and/or output schema, and most cases remain intractable. We have to leave the precise complexity (that is, the \ptime-hardness) of $TC^i[\cT_{nd,uc}$, DTD(SL)$]$ as an open problem.`
  Matches `TARGET.md` L19 verbatim.
- **Definitions & theorem match:** Verified `fixed-schema.tex` Table 1 (`L1–65`, fixed input alphabet `L48–50`) and Theorem `theo:nd,c,sl` (`L355–498`), `definitions.tex` `L280–312` (`SL`-formulas, binary `i`), and `L655–690` (`non-deleting`, bounded/unbounded copying).
- **CrossRef:** `10.1016/j.ic.2008.01.002` — *Information and Computation* `206(7):806-827` (`2008-07`), authors `['Martens', 'Neven', 'Gyssens']` — exact match.
- **`isitsolved_watch.py query --no-fail`:** `cs/0606094` (`0`), `0606094` (`0`), `Martens` (`2` unrelated), `Neven` (`0`), `Gyssens` (`0`), `DTD` (`0`).
- **`CHARTER.md` L15/L48 compliance:** Full statement settled: proves `TC^i[T_{nd,uc}, DTD(SL)] ∈ NL` (hence `TC^i[T_{nd,bc}, DTD(SL)] ∈ NL`) for every fixed `d_in ∈ DTD(SL)`, plus `NL`-hardness over fixed `Σ = {r, a}` for both `nd,bc` and `nd,uc` (so not `P`-hard unless `NL = P`).

## 2. Proof Audit (`PROOF.md`)
- **Lemma 1 & Corollary 1.1 (Pointed Cone Integer Proximity):** Airtight for all `s >= 1`, `M >= 1` (`Δ_0 = (s-1)! M^{s-1}`, `||z^* - v||_∞ < s Δ_0`, `d_j ∈ {-sΔ_0+1, ..., sΔ_0}`).
- **§2 `NL` algorithm & §2.1 `L` subroutines:** Airtight (`s = |Σ_in|` fixed, `k_j^c <= |T|^2`, `k^c <= |T|`, `RP` reachability, `H` hyperplanes, `B ∈ H^s`, bounded-carry bit extraction, MSB-to-LSB long division, Buss 1987 `BFVP ∈ ALOGTIME ⊆ L`, `coNL = NL`, `fixed-schema.tex:450–454` omission closed via `Σ_in`).
- **§3 `NL`-hardness:** Airtight (`|Σ| = 2`, out-deg `<= 2` `s`-`t` reachability, `d_in(r)=a^{=1}, d_in(a)=a^{=0}∨a^{=1}`, `d_out(r)=a^{=1}, d_out(a)=¬a^{≥3}`, `T_G ∈ T_{nd,bc}`, covers `s=t`, self-loops, `s→t`, duplicate out-neighbors, out-deg `0`).

## 3. Clean-Room & Author Verification
- **Clean-room script (written & run before reading author `verify.py`):**
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_martens_0606.py`
  - AST check: `CLEANROOM_AST: CLEAN` (zero `float`, `complex`, `/`, `//`, `**`, `%`).
  - Run (`.venv/bin/python -B -W error -u`): exit `0`, printed `BITLEN_CHECK s=3 M=2 n=1: max_D_dj=1152 bits=11 L_proof=20` and `CLEANROOM_MARTENS_0606_PASS`.
  - Covers `s=1,2,3` cone proximity (incl. `big = 1 << 30` narrow-strip and non-unimodular `s=3` polytopes via exact `Fraction` + binary-search floor) and 5 `NL`-hardness graph cases (`s=t`, cycles, disconnected, branching).
- **Author `verify.py` (read & run only after clean-room PASS):**
  - External AST check: `IMPORTS: []`, `BAD: []` (zero `float`, `complex`, `eval`, `exec`, `open`, `Div`, `Pow`, `Mod`, `FloorDiv`).
  - Run (`.venv/bin/python -B -W error -u targets/martens-cs0606094-tci-phard/verify.py`): exit `0`, printed:
    - `OK Lemma 1 & Cor 1.1: 120 random polytopes + skinny triangle`
    - `OK Logspace arithmetic: 7 quotient cases + atom carry check`
    - `OK TC^i[T_{nd,uc}, DTD(SL)] (B,d) witness search: 4/4 cases (binary thr ~2^30)`
    - `OK NL-hardness reduction: 8 graphs (nd,bc, |Sigma|=2)`
    - `PASS`
  - No `__pycache__/` or stray `.src` files in `targets/martens-cs0606094-tci-phard/`.

## 4. Optional Minor Nits (Non-Blocking)
1. `PROOF.md` L102: `L := n + 2s⌈log_2(M+2)⌉ + ⌈log_2(s!+1)⌉ + 4` has a single factor of `s!`, whereas `|D · d_j| ≤ (s!)^2 M^{2s-1}`; valid asymptotically for fixed `s` (for small `n`, using `2⌈log_2(s!+1)⌉` makes `|N_j| + |D·d_j| < 2^L` unconditional).
2. `PROOF.md` L104: when `k^c = 0, δ = +1`, `k^c - δ = -1 < 0`, so `i - (k^c - δ)` is addition `i + 1`.
3. `TARGET.md` L35: says `binary thresholds i ≈ 2^{40}`, whereas `verify.py`'s `TC^i` suite (`verify_tci_sl`, L545) uses `Tval = 1 << 30` (thresholds `≈ 5·2^{30}`), while `verify_lemma1`/`verify_logspace_arith` use `1 << 40`.
