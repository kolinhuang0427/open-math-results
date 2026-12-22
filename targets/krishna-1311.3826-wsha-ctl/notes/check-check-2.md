# Gate 1 Independent Check — `krishna-1311.3826-wsha-ctl`

- **Checker:** `check-2` (Flash independent checker)
- **Timestamp:** `2026-12-22T03:59:18Z`
- **Verdict:** **`PASS` (R1 — primary source, L15 scope, 5/5 DOIs, Lemmas 1–3, Theorems 1–2, clean-room, and `verify.py` are 100% SOUND; 1 tiny citation-precision note)**

## 1. Primary-Source Statement & DOI Check
- **Source fetched:** `tools/arxiv_fetch.py abs 1311.3826` + extracted `tools/.arxiv_cache/eprint/1311.3826.src` (`definitions.tex`, `wsha.tex`, `temporal_mc.tex`, `conclusion.tex`, `appendix.tex`, etc.).
- **Metadata verified:** *Weak Singular Hybrid Automata*, Shankara Narayanan Krishna, Umang Mathur, and Ashutosh Trivedi, `arXiv:1311.3826v3` (`cs.FL`, v1 `2013-11-15`, v3 `2014-06-19`; *FORMATS 2014*, LNCS **8711**:161–175, `doi:10.1007/978-3-319-10512-3_12`).
- **Verbatim quotes verified:**
  - Definition 3 (`wsha.tex` L93–115), Theorem 6 (`wsha.tex` L329–332), open problem / `PSPACE` conjecture (`wsha.tex` L422–423 & `conclusion.tex` L6–7), SHA / non-Zeno / CTL definitions (`definitions.tex` L24–186, `temporal_mc.tex` L134–186): all exact matches with `TARGET.md` and `PROOF.md`.
  - Zero-flow modes (`F(m) = 0`) confirmed explicitly allowed & used in `1311.3826v3` (`definitions.tex` L263; `appendix.tex` L64 `l'_2: 0`, L104 `l'_1: 0`, L151 `B_0: 0`).
  - `temporal_mc.tex` L156–186 mode-level shorthand vs standard configuration-level CTL (`definitions.tex` L168–171 / `BK08` / `wsha.tex` L395–415) is transparently disclosed in `PROOF.md` L31.
- **CHARTER.md L15 compliance:** **FULL MATCH.** Refutes the `PSPACE` conjecture and settles general WSHA CTL model checking as **undecidable** (`Σ^0_1`-hard & `Π^0_1`-hard), already for 3 vars / 2 ranks / depth-2 formula (Thm. 1) and 2 vars / 7 ranks / depth-4 formula (Thm. 2), with zero resets, `ν_0 = 0`, and open cubes `(-1, 3)^d`. Strictly acyclic / clock-only timed WSHAs and 1-variable WSHA CTL are explicitly scoped out as non-claims.
- **DOIs verified via CrossRef (5/5 HTTP `200`):**
  - `10.1007/978-3-319-10512-3_12`: *FORMATS 2014*, LNCS, pp. 161–175 (`2014`). **OK.**
  - `10.1145/2185632.2185647`: *HSCC 2012*, pp. 75–84 (`2012-04-17`). **OK.**
  - `10.1007/978-3-642-39212-2_21`: *ICALP 2013*, LNCS, pp. 212–223 (`2013`). **OK.**
  - `10.1006/jcss.1998.1581`: *JCSS* **57**(1):94–124 (`1998-08`). **OK.**
  - `10.1007/978-3-540-28644-8_25`: *CONCUR 2004*, LNCS, pp. 387–401 (`2004`). **OK.**

## 2. Independent Proof Audit & Clean-Room Verification
- **Lemma 1 (Zero-Flow Guard Probe):** `F(m) = F(ok) = 0`, unique `ok` mode at `R_max`, unique edge `(m, G, a, ∅, ok)`, self-loop at `ok` (`t = 1` non-Zeno) ⇒ `(m, ν) ⊨ EX ok ⇔ ν ∈ ⟦G⟧` (works for both `t = 0` and `t = 1 > 0`). **Airtight.**
- **Theorem 1 (`H_3(M)`, 3 vars, 2 ranks, depth-2 `φ_3var`):**
  - Rank 0 connected via `trash` hub; Rank 1 = `{ok}`; `R = ∅`, distinct actions, intra-rank `G = ⊤`, open cubes `(-1, 3)^3`, exact mode count `5 N_inc + 7 N_dec + 3`.
  - Lemma 2: `inc c_r` (`t_1 = t_2 = w_r/2 > 0`), `dec_jz c_r` (`u_r = 0` vs `2u_r ≥ 1` mutually exclusive; `t_1 = w_r > 0`, `t_2 = 2w_r > 0` w/ `2w_r ≤ 1` staying in `[0,1]^3 ⊂ (-1,3)^3`). `T = 0` (`l_0 = l_N`) handled; `ok` has rank `1 > 0` so cannot reach `halt`. **Airtight.**
- **Theorem 2 (`H_2(M)`, 2 vars, 7 ranks, depth-4 `φ_2var`):**
  - Exact Gödel encoding `enc_2(c_1, c_2) = (1 - 2^{-c_1} 3^{-c_2}, 0)`. Exact 7 maximal SCCs (`M_0` via `trash`, `M_1/M_3` 7-cycles, `M_2/M_4` 6-cycles, `M_5 = {hit}`, `M_6 = {ok}`), rank-monotone, `R = ∅`, distinct actions, intra-rank `G = ⊤`, exact mode count `5 N_inc + 7 N_dec + 30`.
  - Lemma 3: `W_1^{(c_1)}` requires `3^b · w = 1` (`b ≥ 0`) w/ intermediate `3^j w ≤ 1/3` (`3u ≥ 2`); `W_2^{(c_1)}` requires `a ≥ 1` cycles (`2u ≥ 1`, `w ≤ 1/2`) before transitioning to `W_1^{(c_1)}`, yielding `2^a 3^b · w = 1 ⇔ c_1 ≥ 1`; symmetric for `c_2`; unique `inW` successor from each zero-flow `test` mode. `ok` (Rank 6) > `hit` (Rank 5); `depth(φ_2var) = 4`.
  - `inc c_r` (`t_1 = t_2 = w/p > 0`) and `dec_jz c_r` (`c_r ≥ 1 ⇒ w ≤ 1/p ⇒ pw ≤ 1`, `t_1 = w > 0, t_2 = pw > 0`) stay in `[0,1]^2 ⊂ (-1,3)^2`. **Airtight.**
- **Clean-room script** (written & run *before* reading `verify.py`):
  - Path: `/Users/kolin/.gemini/antigravity/brain/05674461-2aa7-4d4d-941b-26ea1654c5c3/scratch/cleanroom_krishna_1311.py` (self-AST-checked: zero float/complex/div/floordiv/pow/mod; pure `Fraction`).
  - Run: `.venv/bin/python -B -W error -u .../cleanroom_krishna_1311.py` → exit `0`:
    `CLEANROOM_KRISHNA_1311_PASS w1w2_grid=25 nonsmooth=5 machines=6`
  - Verified exact Kosaraju SCCs / Def. 3, untruncated `W_1/W_2` reachability across all `25` `(c_1, c_2) ∈ {0..4}^2` + `5` non-smooth rationals (`2/5, 3/7, 5/6, 7/12, 1/11`), and end-to-end exact CTL evaluation on `6` halting/non-halting 2CMs (`H_3` & `H_2`).
- **Author `verify.py`:**
  - External AST audit: zero float/complex constants, zero `/`/`//`/`**`/`%`; only `Fraction` calls + `float`/`complex` inside `audit_ast()` L43.
  - Run: `.venv/bin/python -B -W error -u targets/krishna-1311.3826-wsha-ctl/verify.py` → exit `0`, `AST_BAD: []`, `ALL SUITES PASS`.

## 3. Non-Blocking Citation-Precision Note
- `PROOF.md` L23 cites `wsha.tex L213–220` alongside `definitions.tex L263` and `appendix.tex L64, L104, L151` for zero flows; strictly, `wsha.tex L213–220` has zero *individual variable rates* (`\vr_0(x_{n+1}) = \vr_0(x_{n+2}) = 0`), while `definitions.tex L263` and `appendix.tex L64, L104, L151` have *all-zero* flow vectors `F(m) = 0`.
