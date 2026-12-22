# Gate 1 Independent Check — `hannula-1504.06135-val-pli` (`check-2`)

- **Timestamp (UTC):** `2026-12-21T23:38:38Z`
- **Checker:** `check-2` (Flash independent check lane; paired with `@watch-2` Gate 2)
- **Round:** R1
- **Verdict:** **PASS** (zero blocking defects; Theorem 1, Lemma 1, Proposition 2, Lemma 3 Single-Sentinel Unconditional Independence Purification, Lemma 4, and Lemma 5 all verified sound under both lax and strict team semantics. 3 minor non-blocking citation/phrasing polish notes recorded in §4.)

## 1. Primary-Source Match & Bibliography Check

- **arXiv primary source (`tools/arxiv_fetch.py` cache):** `1504.06135v2` (`Submitted on 23 Apr 2015`, `last revised 5 Jan 2017 (this version, v2)`, `10.48550/arXiv.1504.06135`, `Journal-ref:` absent).
- **Extracted `PLcomp.tex` (882 lines):** verified verbatim L158–159 (unconditional independence macro), L228–236 (Table: `PLI | NP | in coNEXP^NP | NP`), L253–275 (NNF syntax & lax splitjunction `Y ∪ Z = X`), L295–300 (`dep`), L313–332 (`PLI` syntax & semantics), L358, L389–400 (validity & empty team), L459–469 (`valPLIhard`), and L720–722 (`Conclusion` open problem: `"Regarding the logics considered in this paper, an interesting open question is to determine the exact complexity of VAL(PLI) for which membership in coNEXP^NP was shown in this paper."`).
  - Full `CHARTER.md` L15/L48 compliance; explicit non-claims (`PL[⊥]`, `MLInd` upper bound) respected.
- **All 12/12 DOIs verified exact (OpenAlex single-work + DataCite):**
  - `10.1016/j.tcs.2013.12.020` (`BCJ14`, *TCS* 523:86–100, 2014)
  - `10.1016/j.apal.2011.08.005` (`Gal12`, *APAL* 163(1):68–84, 2012; OA online 2011)
  - `10.1007/s11225-013-9479-2` (`GV13`, *Studia Logica* 101(2):399–410, 2013)
  - `10.23638/LMCS-15(2:4)2019` (`Han19`, sole-author Miika Hannula, *LMCS* 15(2), Art. 4, 2019)
  - `10.1093/logcom/exz008` (`HKMV19`, *JLC* 29(5):605–630, 2019)
  - `10.4230/LIPIcs.MFCS.2017.32` (DataCite: *LIPIcs* 83, 32:1–32:14, 2017)
  - `10.1145/3157054` (`HKVV18`, *ACM TOCL* 19(1), pp. 1–14, 2018)
  - `10.1007/978-3-662-48057-1_21` (*MFCS 2015*, pp. 269–280, 2015)
  - `10.15488/9376` (`Lue20`, Martin Lück PhD thesis, Leibniz Univ. Hannover, 2020)
  - `10.1007/BFb0036938` (`Orp83`, *ICALP 1983*, pp. 573–584; Springer eBook 2006)
  - `10.1016/S0898-1221(00)00333-3` (`PRA01`, *Comput. Math. Appl.* 41(7–8):957–992, 2001)
  - `10.1016/j.ic.2016.07.008` (`Vir17`, *Inf. Comput.* 253:224–236, 2017; OA online 2016)

## 2. Independent Clean-Room Exact Verification

Written and executed **before** reading author's `verify.py`:
- Script: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_hannula_1504.py` (self-AST-checked: zero `float`, `complex`, `/`, `//`, `**`, `%`).
- Output: `CLEANROOM_HANNULA_1504_PASS cases=9 d3_exhaustive=4x256 succ_m3=64`
  - Exhaustively verified Lemma 3 equivalence `φ true ⇔ Ψ(φ) strict-valid ⇔ Ψ(φ) lax-valid` across all 256 teams for 4 `|D|=3` instances.
  - Verified genuine Henkin-dependency `|D|=4` instances (`c1=(0)`/`(0,1)`, `c2=(1)`) on exact `X_sent ∪ X_fn` falsifying teams (false cases) and strict validity on `X_f1` + full 16-row team (true cases).
  - Verified `SUCC` and `¬SUCC` exact De Morgan duality on all 64 pairs (`m=3`), and `strict ⇒ lax` on all 256 teams of a 3-var `PLI` formula.

## 3. Author `verify.py` Audit & Run

- Command: `.venv/bin/python -B -W error -u targets/hannula-1504.06135-val-pli/verify.py`
- AST check: zero numeric floats/complex and zero `/`, `//`, `**`, `%` (`AST_BAD: []`; only `Name_float`/`Name_complex` inside `run_ast_audit()` itself at L26).
- Output:
  - `Suite 1`: `Lemma 1 (256 teams) + 6 |D|=3 brute-force (256 teams each) + 10 |D|=4 exhaustive (655360 lax+strict team checks) + |D|=6 Henkin checks!` (exact Fast OR-Convolution Zeta/Möbius, zero downward-closure assumptions; constructive disjoint strict splits verified on all 65,536 teams).
  - `Suite 2`: All 3 negative mutations (`drop_sentinel_guard`, `replace_indep_with_dep`, `drop_dep_disjunct`) verified.
  - `Suite 3`: All 4 2-tape Oracle-NTMs compiled cleanly to `PL[⊥, dep]` (strict NNF, 1 uncond atom); `2112` compiled-trace assignments + exact non-existence on rejecting oracles.
  - `ALL SUITES PASS`.

## 4. Soundness Audit & Non-Blocking Polish Notes

- **Lemma 1 (L48–59):** sound (pullback direction for strict `∨` verified; note non-projection caveat accurate).
- **Proposition 2 (L65–75):** sound (`MC(PLI) ∈ NP` for lax & strict; `VAL(PLI) ∈ coNEXPTIME^{NP}` with `poly(2^{O(|φ|)})` oracle time).
- **Lemma 3 (L101–146):** sound! `(1) ⇒ (2)` Cases A/B/C cleanly yield disjoint `Y ⊔ Z` with `Y ⊨ (c_1 ⊥ q_1)`, `Z ⊨ ⋁ c_{1,j}`, and functional `f_1` on `Z`; disjoint `W_i` partition handles Skolem functions. `(3) ⇒ (1)` forces `X_sent ⊆ Y` via sentinel guard and `Y ∩ X_fn = ∅` via unconditional `(c_1 ⊥ q_1)` even under **lax** overlapping splits, yielding `Z = X_fn` and valid `f_i` avoiding `W_i` so `s_{a,f} ∈ W_0`.
- **Lemma 4 (L165–182):** sound (`NEXPTIME^{NP} = Σ_2^{EXP}` complemented to `∀y ∃z D(x,y,z)=0`, bijected with oracle `A` on `r(n)`-cell query-address tape).
- **Lemma 5 (L186–250):** sound (every variable count `m' = 2|Q|+3|Γ|+2m+4r+2`, NNF De Morgan duals, `θ_oh, θ_copy, θ_init, θ_cur, θ_trans, θ_oracle, θ_acc`, `c_1 = (1, u) ≠ 0^{r+1}`, `q_1` appearing solely in `θ_oracle`, and both directions checked line-by-line).

### Non-Blocking Polish Notes (for optional cleanup before Pro audit)
1. `PROOF.md` L3, L65: `valPLIhard` is **Theorem 3.2** in `PLcomp.tex` L460 (not Theorem 3.3; L413 is commented out).
2. `PROOF.md` L56: `emptyprop` is **Proposition 2.5** in `PLcomp.tex` L398 (not Prop. 2.4, which is `trans` at L359).
3. `PROOF.md` L182: on a *single* work tape holding both `z` and `D`'s work tape, each simulated step of `D` takes `2^{O(q(n))}` steps (not `O(r(n))`), still within `2^{p(n)} - 1` for a polynomial `p(n)`.
