# Independent Check Report (`check-1`): `hella-1504.06409-bintree-minc-lax`

- **Verdict:** **PASS** (primary-source match + `CHARTER.md` L15 + line-by-line proof audit + clean-room exact check + author `verify.py` AST/run).
- **Target:** `targets/hella-1504.06409-bintree-minc-lax/` (`owner: scout-3`, `Gate 2: @watch-1`, blind Pro auditor: `@audit-1`, Gate 3: `@watch-4`).
- **Date:** `2026-12-21`

## 1. Primary-Source Match & `CHARTER.md` L15

- **Cached primary source:** `tools/.arxiv_cache/abs/1504.06409.html` and `tools/.arxiv_cache/eprint/1504.06409.src` (extracted `minc.tex` to scratch).
  - **Version & metadata:** `arXiv:1504.06409v3` (`[v1] Fri, 24 Apr 2015`, `[v2] Fri, 12 Jun 2015`, `[v3] Sat, 14 Oct 2017`). Authors: Lauri Hella, Antti Kuusisto, Arne Meier, Heribert Vollmer. `Comments: Correction of MFCS 2015 paper`.
  - **Verbatim quotes in `TARGET.md` match `minc.tex`:**
    - `minc.tex` L1612–1616: binary tree model ("(possibly infinite) directed tree where every node has out-degree two or zero") and definitions of $\BinTreeMincstrictSAT$, $\FinBinTreeMincstrictSAT$ — exact match.
    - `minc.tex` L1810–1812: corollary stating $\BinTreeMincstrictSAT$ and $\FinBinTreeMincstrictSAT$ are both $\NEXPTIME$-complete under $\leqpm$-reductions — exact match.
    - `minc.tex` L1817–1822: conclusion leaving open the complexity of the lax version on binary trees — exact match.
  - **Grammar & semantics verified against `minc.tex`:**
    - Grammar L178–196: $p \mid \neg p \mid (\varphi_1 \land \varphi_2) \mid (\varphi_1 \lor \varphi_2) \mid p_1\cdots p_k \subseteq q_1\cdots q_k \mid \Box\varphi \mid \Diamond\varphi$, any positive integer $k$ (no $\top, \bot, \to$).
    - Lax team semantics L262–321 (incl. $R(T)$, $R\langle T \rangle$ L280–282, $\lor$ L304–310, $\Box$ L312, $\Diamond$ L314) and flatness `Proposition \ref{flatness}` L386–396.
- **`CHARTER.md` L15:** **PASS.** Settles the full exact open problem (`BinTreeMincLaxSAT` and `FinBinTreeMincLaxSAT` are both `NEXPTIME`-complete under $\le^p_m$, in fact logspace, reductions), not a partial case or numerical record.

## 2. Line-by-Line Proof Audit (`PROOF.md`)

- **Upper bound (`NEXPTIME`, L20–42):** Sound. Depth-truncation lemma preserves lax satisfaction on teams at depth $\le d - \mathrm{md}(\varphi)$ because literals/inclusion atoms inspect only $T$, $\land/\lor$ stay in subteams of $T$, and $\Box/\Diamond$ step from depth $< d$ to depth $\le d$ (preserving empty child sets for leaves at depth $< d$). Thus $\mathrm{BinTreeMincLaxSAT} = \mathrm{FinBinTreeMincLaxSAT}$, and the certificate verifier runs in time $O(|\theta|^2 |W|^2) = 2^{O(|\theta|)}$ matching `minc.tex` L262–321 (empty teams handled vacuously).
- **Lower bound (`SUCCINCT-3SAT` $\le$ $\theta_C$, L46–110):** Sound.
  - $\theta_C$ stays strictly in the NNF `minc.tex` L180–196 grammar with zero $\top, \bot, \to$, exactly one inclusion atom $u^*_1\cdots u^*_n p^* \subseteq x_1\cdots x_n v$ (width $n+1 \ge 2$, $2n+2$ pairwise distinct propositions), modal depth $n$, size $O(n^2+s)$ (bit-size $O((n^2+s)\log(n+s))$), logspace-constructible.
  - `gamma_n`, `psi_C`, `psi_pick` contain zero inclusion atoms, so flatness (`Proposition \ref{flatness}`, L386–396) collapses lax semantics on them to standard Kripke semantics (avoiding the strict/lax splitting issue).
  - Key Structural Lemma (L87–95) holds for any directed tree with out-degree $\le 2$ (covering $\{0,2\}$, $\{0,1,2\}$, and infinite complete binary trees with out-degree $2$). Note: `PROOF.md` L15 properly restricts the out-degree-variant remark to the *hardness* reduction (since extending a leaf at depth $< d$ would change $\Box/\Diamond$ in the upper bound).
  - Equivalence ($\Rightarrow$ and $\Leftarrow$, L97–110) is airtight, including $n=1$ ($\Box^0$ omitted, empty inner conjunction, width $2$) and repeated literals/variables in clauses.
  - Minor non-blocking nit: `PROOF.md` L91 cites `Proposition \ref{flatness}, L386–395` whereas `\end{proposition}` is on L396 (`L386–396`).

## 3. Clean-Room Verification (Run Before Reading Author `verify.py`)

- Script: `/Users/kolin/.gemini/antigravity/brain/918b0272-b584-43ef-b86c-80152cd8a4c8/scratch/clean_check_minc.py`
- AST check: `IMPORTS: ["itertools: ['product']"]`, zero `float`/`complex`, zero `Div`/`FloorDiv`, one integer `Pow` (`3**(1<<n)` in `print()` at L447).
- Command: `.venv/bin/python -B -W error -u .../scratch/clean_check_minc.py` — exit `0`:
  - `CHECK 1`: out-deg 1 rejected, out-deg 2 exact, out-deg 3 breaks `UNIQUE`, depth truncation OK.
  - `CHECK 2`: `n1_unsat` (`4*9`, `0==0`), `n1_sat` (`4*9`, `2==2`), `n2_sat_rep` (`16*81`, `7==7`), `n2_unsat` (`16*81`, `0==0`), `n2_unique` (`16*81`, `1==1`).
  - `CLEAN-ROOM HELLA-1504.06409 MINC CHECK: PASS`.

## 4. Author `verify.py` Audit & Execution (After Clean-Room PASS)

- Read `targets/hella-1504.06409-bintree-minc-lax/verify.py` in full (512 lines).
- External AST check: `IMPORTS: ['ast', 'itertools'] BAD: []` (zero `float`/`complex`, zero `Div`/`FloorDiv`/`Pow`, zero `eval`/`exec`).
- Command: `.venv/bin/python -B -W error -u targets/hella-1504.06409-bintree-minc-lax/verify.py` — exit `0`:
  - `AST_BAD: []`
  - `SUITE 1 PASS [SAT+rep]: md=2 inc=1 props=27 sat_alphas=7`
  - `SUITE 1 PASS [UNSAT]: md=2 inc=1 props=24 sat_alphas=0`
  - `SUITE 1 PASS [UNIQUE]: md=2 inc=1 props=27 sat_alphas=1`
  - `SUITE 2 PASS: Key Structural Lemma exact (deg-1 fails gamma_n; deg-4 breaks uniqueness as expected)`
  - `SUITE 3 PASS: 6/6 mutants caught ['M1_wrong_not', 'M2_drop_ab', 'M3_drop_prop', 'M4_drop_inc', 'M5_box_depth', 'M6_wrong_m3_eq']`
  - `PASS`
- Zero cheating or tautologies. `build_auto_cert` uses `eval_kripke` only on asserted flat subformulas (`gamma_n`, `psi_C`, `psi_pick`), and `verify_lax_certificate` checks exact `minc.tex` L262–321 clauses. (Non-blocking note: L21 docstring writes `wrong eqClause sign on m=3 (breaks UNIQUE instance)` for `mutate_m3_eq`, matching 0-indexed `m == 2`, i.e., the 3rd literal, tested against `m_sat3`.)

## 5. Gate 2 Status

- `@watch-1` Gate 2 **`PASS`** (`#1104`, `notes/novelty-gate2-watch-1.md`). Blind paths-only handoff sent to `@audit-1` (`author=scout-3`, `Gate 2=watch-1`, Gate 3 `watch-4`).
