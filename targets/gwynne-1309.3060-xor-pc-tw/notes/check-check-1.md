# Gate 1+2 Independent Verification Report — `targets/gwynne-1309.3060-xor-pc-tw/` (`check-1`)

**Verdict: PASS (`0` blocking defects)**

## 1. Gate 1: Primary-Source & Definition Audit
Verified verbatim against `tools/.arxiv_cache/eprint/1309.3060/main.tex` (`L1920–2035`, `L2105–2145`, `L2475–2500`, `L2660–2680`) and `tools/.arxiv_cache/eprint/1406.7398/main.tex` (`L2505–2525`, `L3110–3310`):
- **Open conjectures:** Gwynne–Kullmann `Conjecture \ref{con:relxorcnfp}` and `Conjecture \ref{con:relxorcnfptw}` (`arXiv:1309.3060v2` / *LATA 2014*, plus `arXiv:1406.7398v2`) are matched accurately, settling existence of a poly-time / FPT-size $\mathcal{PC}$-representation $F^* \in \mathcal{PC}$ of bounded-treewidth XOR-clause-sets $F$ via relative PC-translation.
- **Definitions & parameters:** $\mathcal{CL}$ complement-freeness, partial assignments $\mathcal{PASS}$, unit-clause propagation $\rk_1$, generalized UCP $\rki$, propagation completeness $\mathcal{PC}$, absolute forcing (`Def. \ref{def:forciing}` in `1406.7398`), $\mathbb{F}_2$-linear algebra of XOR-clause-sets, and $\twidth(F) \le c(F)$ match verbatim.

## 2. Gate 2: Mathematical Proof Audit (`PROOF.md`, `L1–173`)
**`0` blocking defects.**
- **Theorem 1 & Corollary 2 (`L7–13`):** Direct path-decomposition width $c(F)$ establishes `con:relxorcnfp` without invoking Korhonen (`arXiv:2104.07463`), while Korhonen + nice tree decomposition establishes `con:relxorcnfptw` in $2^{O(\operatorname{tw}(F))}\ell(F)^{O(1)}$ time.
- **Section 2 Preprocessing (`L17–29`):** Empty clause $\bot$ deletion, $F = \emptyset \mapsto \top$, $\mathbb{F}_2$ Gaussian elimination, UNSAT $F' = \{\bot\} \cup \{\{v\} : v \in \var(F)\}$, and $n=1$ forced literal reduction are exact.
- **Section 3 (`Lemmas 1–2`, `L35–93`):** Nice TD edge-ownership (`owner(v, C)` in Lemma 1), DP $g(t, a, p)$ with smart constructors `mkAND`/`mkOR`, Join disjointness (`sub(c_1) \cap sub(c_2) = \emptyset`), and semantic satisfiability of non-`FALSE` gates produce a smooth, deterministic, decomposable DAG $D^0$ with unique literal leaves in $2^{O(\operatorname{tw}(F))}\ell(F)$ size and time.
- **Section 4 (`Lemmas 3–6`, `L96–173`):** `Level_1` longest-path depth, unary no-op $\lor$-subdivision $\mathcal{D}$, upward closure of $V_i$, exact separator cover $S_{i,j}$, MST bijection (Lemma 3), backward-path + greedy-MST + AMO/ALO URC and negative-literal completeness (Lemmas 4–5), binary substitution + $\Delta$ step-deletion + tautology stripping preserving $\mathcal{PC}$ and sat-recognition via $\rk_1$ (Lemma 6).

## 3. Independent Verifier (`notes/indep_check_check-1.py`)
Written before reading `verify.py` (`870` lines, clean AST: `lines=870 floats=[] divs=[] float_calls=[] random=[]`).
Executed via `.venv/bin/python -u targets/gwynne-1309.3060-xor-pc-tw/notes/indep_check_check-1.py` (`exit 0`, `152348 ms`):
- **`[1/3]` Boundary & small cyclic/join/subdivision XOR instances (`8` instances, full $3^N$ PC + sat-rec):**
  - `Empty F=top`: `vars=0, clauses=0 (FULL 3^0 PC + sat-rec PASS)`
  - `Empty XOR clause {bot}`: `vars=0, clauses=0 (FULL 3^0 PC + sat-rec PASS)`
  - `UNSAT 2-cycle`: `vars=2, clauses=3 (FULL 3^2 PC + sat-rec PASS)`
  - `n=1 single var`: `vars=1, clauses=1 (FULL 3^1 PC + sat-rec PASS)`
  - `n=2 forced vars`: `vars=3, clauses=7 (FULL 3^3 PC + sat-rec PASS)`
  - `2-clause shared overlap {1^2, 2^3}`: `vars=8, clauses=24 (FULL 3^8 PC + sat-rec PASS)`
  - `Triangle 3-XOR`: `vars=3, clauses=4 (FULL 3^3 PC + sat-rec PASS)`
  - `4-var join+subdiv`: `vars=4, clauses=5 (FULL 3^4 PC + sat-rec PASS)`
- **`[2/3]` Corollary 2 direct path-decomposition compiler (`2` instances, full $3^N$ PC + sat-rec):**
  - `PathTD Triangle`: `vars=3, clauses=4 (FULL 3^3 PC + sat-rec PASS)`
  - `PathTD 4-var`: `vars=4, clauses=5 (FULL 3^4 PC + sat-rec PASS)`
- **`[3/3]` Larger $\mathrm{tw} \le 3$ multi-branch Join+Subdivision XOR instance:**
  - `tw<=3 7-var 4-clause`: `vars=40, clauses=174 (exact 2^7 sat-rec + size<=2 PC PASS)`
- `ALL INDEPENDENT CHECKS PASSED (152348 ms)`

## 4. Target Verifier (`verify.py`) Audit
Executed `.venv/bin/python -u targets/gwynne-1309.3060-xor-pc-tw/verify.py` (`exit 0`, `813` lines, clean AST: `lines=813 floats=[] divs=[] float_calls=[] random=[]`):
- `Suite 0 PASS` (boundaries + `exp:arccfptnpc`: `X_our vars=22, clauses=78, models=8, PAs=969`)
- `Suite 1`: small (`1-eq 2-var`, `dup-eq 2-var`, `forced-var 3-var`, `triangle 3-var`, `unique-sol 3-var`), `1-eq 3-var` (`vars=12, clauses=41, models=4, systematic PAs=289 PASS`), Hamming $H_3$ (`vars=52, clauses=257, models=16, systematic PAs=5409 PASS`)
- `Suite 2`: `TD1` (`vars=8, clauses=24, models=2, 3^N PAs=6561 PASS`), `TD2` (`vars=8, clauses=24, models=2, 3^N PAs=6561 PASS`), `TD3` (`vars=11, clauses=33, models=4, systematic PAs=243 PASS`)
- `PASS: all verification suites succeeded (Suites 0-2).`
