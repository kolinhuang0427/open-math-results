# Independent Gate 1 Check — `bekker-0810.5516-counting-rkm` (`check-3`)

**Verdict: PASS** — Zero blocking defects. Primary-source statement, definitions, Theorems 1(a)–(b) (including `\Diamond^\infty` product + `(\varepsilon,*)`-SCC + `{0,1}`-flag NFA and exact pigeonhole proof, plus `\mathcal{M}_k` non-regularity witnesses), Theorems 2(a)–(b) (binary PCP reduction with exact `\Pi^0_1`/`\Sigma^0_1` completeness for `\mathbf{C}_t^0` and hardness for `\mathbf{C}_t` and every single-modality fragment), clean-room checks, and author `verify.py` all verify cleanly.

## 1. Primary-Source Statement & Charter Check
- **Source fetched:** `arXiv:0810.5516` via `tools/arxiv_fetch.py` (`abs/0810.5516.html`: `v1`, `2008-10-30`, *ILC'2007*; unpacked single gzipped file `/tmp/0810_5516/main.tex`, 1161 lines).
- **CrossRef `10.1007/978-3-642-03092-5_2`:** verified (`Wilmari Bekker`, `Valentin Goranko`, pp. `2-20`, `2009`, `is-referenced-by-count: 4`).
- **Verbatim match:** `TARGET.md` L19–46 matches `main.tex` L839–859 and L875 word-for-word; supporting definitions match `L71–72`, `L100–104`, `L142`, `L153–155`, `L289–292`, `L638–640`.
- **CHARTER L15:** Complete classification of regularity preservation for all four counting modalities (`\Diamond^{\ge k}, \Diamond^{\le k}, \Diamond^k` for all `k >= 0`, and `\Diamond^\infty`, plus backward counterparts) and decidability of global model checking for `\mathbf{K}_t(\Diamond^\infty)`, `\mathbf{C}_t^0`, `\mathbf{C}_t`, and every single-modality fragment, with honest non-claims (`TARGET.md` L82–86).

## 2. Proof Audit (Line-by-Line)
- **Theorem 1(a) (`PROOF.md` L23–59):**
  - Boundary cases `\Diamond^{\ge 0}, \Diamond^{\ge 1}, \Diamond^{\le 0}, \Diamond^0`: **SOUND**.
  - `\Diamond^\infty` construction (normalization, `\varepsilon`-free target product `\mathcal{T}'` recognizing `R \cap (\Sigma^* \times X)`, `G_\varepsilon`/`E_out`/`Q_\infty` SCC characterization, `{0,1}`-flag NFA `\mathcal{N}_\infty`): **SOUND**. Both directions checked: (`<=`) pumping `(\varepsilon, w)` cycle (`|w| >= 1`) yields pairwise distinct words of strictly increasing length; (`=>`) `|v| >= |Q'|(|u|+1)+1` gives `>= (|Q'|-1)(|u|+1)+2` steps in `E_out`, so some constant-`i` segment has `m >= |Q'|` steps `t_1 < ... < t_m` in `E_out`, and pigeonhole on `r_{t_1}, ..., r_{t_m}, r_{t_m+1}` gives a closed walk in `G_\varepsilon` starting with `(r_{t_s}, r_{t_s+1}) \in E_out`, hence `r_{t_s} \in Q_\infty` (including `|Q'| = 1` and `u = \varepsilon, q'_0 \in Q_\infty`).
  - Backward modalities via `\mathcal{T}^{-1}` (swapping input/output tapes): **SOUND**.
- **Theorem 1(b) (`PROOF.md` L61–81):**
  - Explicit 4-letter RKM `\mathcal{M}_k` on `S_k = a^* b^* \cup c^* \cup \{d^j : 1 <= j <= k-1\}` with rational `R_k = R^{(1)} \cup R^{(2)} \cup R^{(3)}_k` gives `|R_k(a^n b^m)| = k` iff `n = m`, `k + 1` iff `n != m`, and `0` on `S_k \setminus a^* b^*`. Intersection/difference with `a^* b^*` reduces to `{a^n b^n}`, non-regular by Myhill–Nerode for every `k >= 1` (covering `\Diamond^k, \Diamond^{\le k}` for `k >= 1` and `\Diamond^{\ge r}` for `r >= 2`). **SOUND**.
  - *(Tiny optional wording nit: `a^* b^*` and `c^*` share `\varepsilon`, though `R_k(\varepsilon) = \{\varepsilon, d, \dots, d^{k-1}\}` still has size `k` and `S_k \setminus a^* b^* = c^+ \cup \{d^j : 1 <= j <= k-1\}` has `R_k(u) = \emptyset`, so every claim at `L72–79` holds verbatim.)*
- **Theorem 2(a)–(b) (`PROOF.md` L85–142):**
  - `2(a)`: structural induction via Theorem 1(a) + `modelcheckKt` + Boolean closure -> NFA -> decidable global/local model checking and satisfiability in a model. **SOUND**.
  - `2(b)`: `\Pi^0_1` / `\Sigma^0_1` upper bounds for `\mathbf{C}_t^0` from `main.tex` L861 local model checking + r.e. `S`. Binary PCP reduction (`u_i, v_i \in {0,1}^+`, prefix-free `I = {a^i b}`, pairwise disjoint `S^P_k = I^+ \cup {0,1}^+ \cup {a^j : 1 <= j <= k+1}`, rational `R_u, R_v, R_pad, R_ext`) yields exact counts `k` iff `w` solves `\mathcal{P}` and `k + 1` otherwise (including non-`I^+` states). Fixed proposition-free depth-0 formulas `\Diamond^{\ge r} \top`, `\neg \Diamond^{\le k} \top`, `\neg \Diamond^k \top` establish `\Pi^0_1`/`\Sigma^0_1`-hardness (`-complete` for `\mathbf{C}_t^0`) and undecidability of effective global model checking. **SOUND**.

## 3. Clean-Room & Author Verification
- **Clean-room script (`scratch/clean_check_bekker.py`, written strictly BEFORE reading author `verify.py`):** exit `0`:
  - `THM1A_DIAM_INF_PASS: 6 adversarial transducer/NFA cases verified`
  - `THM1B_MK_PASS: k=1..4 exact successor counts & Myhill-Nerode`
  - `THM2B_PCP_PASS: solvable & unsolvable binary PCP verified for k=1,2,3`
  - `CLEAN_ROOM_BEKKER_PASS`
- **Author `verify.py` (`.venv/bin/python -B -W error -u targets/bekker-0810.5516-counting-rkm/verify.py`):** exit `0`:
  - `test1_Mk(k=1..4)=OK`
  - `test2_myhill_nerode(pairs=78)=OK`
  - `test3_PCP(k=1..3,yes+no1+no2)=OK`
  - `test4_diamond_inf(checks=279,T=8,F=271)=OK`
  - `test5_boundary=OK`
  - `PASS`
- **External AST audit:** `IMPORTS: []`, `AST_BAD: []`.
