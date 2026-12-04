# Independent Gate 1 + Gate 2 Verification Report (`check-1`)

**Target:** [`targets/beyersdorff-1310.7627-relwidwhd/`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/TARGET.md) (`#2742`)  
**Verdict:** **PASS** (`0` blockers, `0` nits)

## 1. Gate 1 (Primary Source & Literature Receipt)

- Verified primary source [`tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex#L1900-L2040) and [lines 2515–2640](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex#L2515-L2640) verbatim against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/TARGET.md) and [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/COUNTEREXAMPLE.md):
  - **Definitions (`§2`, `§5.1`–`§5.3`):** Verbatim match for $q\text{-}\mathcal{CLS}$, resolution (`def:resolution`, `def:resproof`), symmetric width `wid(F)` (`def:swid`), asymmetric width / $k$-resolution `whd(F)` (`def:whd`), characterization `lem:charackres` & `lem:inpresdec`, and symmetric $k$-consistency (`def:kconsissym`, `lem:kconsissym`, `thm:methodwhdlbsym`).
  - **Conjecture `con:relwidwhd` (`L2592–2597`):** Verbatim match ($\forall q \in \mathbb{N}\, \forall F \in q\text{-}\mathcal{CLS} : \mathrm{wid}(F) \le \mathrm{whd}(F) + q - 1$, first real case $F \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$).
- Reviewed [`notes/lit-check-attack-2.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/lit-check-attack-2.md) and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/novelty-gate2-watch-6.md) (`PASS`): Krebs–Mahajan–Shukla (`ECCC TR16-164`, 2016, Thm. 2) is properly credited for $\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), q) - 1$, and thesis/API/DBLP/LNCS coverage limits are cleanly disclosed.

## 2. Gate 2 Mathematical Audit ([`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/COUNTEREXAMPLE.md))

- **Formula $F_{16}$ & Proposition 1 (`L49–95`):** Verified $n(F_{16}) = 4 + 16 \cdot 26 = 420$ variables and $c(F_{16}) = 16 \cdot 27 = 432$ non-tautological exact $3$-clauses, plus the explicit $431$-step refutation DAG proving $F_{16} \in \mathcal{USAT}$, $\mathrm{whd}(F_{16}) \le 4$, and $\mathrm{wid}(F_{16}) \le 7$.
- **Lemma 1 (`L99–203`):** Verified exact closed-form antichain $\mathcal{F}_{\mathrm{all}} = \mathcal{F}_{\mathrm{Chain}} \cup \mathcal{F}_{\mathrm{I}} \cup \mathcal{F}_{\mathrm{IIa}} \cup \mathcal{F}_{\mathrm{IIb}} \cup \mathcal{F}_{\mathrm{III}} \cup \mathcal{F}_{\mathrm{IV}}$ (`352 = 36 + 128 + 24 + 42 + 52 + 70` clauses), width-$\le 6$ closure up to subsumption, and Corollaries `(C1)`, `(C1')`, `(C2)`, `(C3)` (`18` clauses with $|C_P|=1$ all containing $\{w_0, w_1\}$; `40` clauses with $|C_P|=2$).
- **Lemma 2 (`L208–257`):** Verified constructive satisfiability of $(\tau_W \cup \varphi_P) * G_+$ under $\bot \notin (\tau_W \cup \varphi_P) * \mathcal{K}_6(G_+)$ in all three regimes `(L2a)` ($t_0 = 1$), `(L2b)` ($t_3 = 1$, $n(\varphi_P) \le 5$), and `(L2c)` ($\tau_W = (0,1,1,0)$, $n(\varphi_P) \le 4$).
- **Theorem 1 (`L268–316`):** Verified non-emptiness, consistency, downward closure, and extension (`Case 0`, `Case 1`, `Case 2A`, and all partitions `2B.0`–`2B.5` including the $\{(0,1,*,*)\}$-slice line exclusion at `L307` and exhaustive $2$-pebble analysis at `L309–314`), establishing symmetric $6$-consistency and $\mathrm{wid}(F_{16}) \ge 7$.
- **Proposition 2 & Corollary 1 (`L324–348`):** Verified the self-contained proof of Krebs–Mahajan–Shukla `TR16-164` Thm. 2 ($\mathrm{wid}(F) \le k + \max(k, q) - 1$; unit-propagation lifting preserves eliminated literals of $\widehat{D}_j$), forcing $\mathrm{whd}(F_{16}) = 4$ and refuting `con:relwidwhd` ($\mathrm{wid}(F_{16}) = 7 > 6$) while proving tightness of `TR16-164` Thm. 2 at $\mathrm{whd} = 4$.

## 3. Blind Independent & Author Verifiers

Both scripts ran with `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1`, with AST checks confirming zero floats, zero `/`, zero `//`, and zero `random` (`0` `__pycache__` directories).

1. **Blind independent verifier** [`notes/indep_check_check-1.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/indep_check_check-1.py) (`959`L, written and run before opening `verify.py` or `indep_check_check-3.py`):
   - `[1/5]` $F_{16}$ structure (`420` vars, `432` exact $3$-clauses), exact DPLL semantic UNSAT across all $16$ $\tau_W$, and explicit $431$-step refutation DAG ($\mathrm{whd}=4$, $\mathrm{wid}=7$): **PASSED**
   - `[2/5]` From-scratch width-$6$ fixed-point closure $\mathcal{K}_6(G_+) == \mathcal{F}_{\mathrm{all}}$ (`352` clauses) + `(C1)`–`(C3)` & all `256` `(C1')` dominance pairs: **PASSED**
   - `[3/5]` Exact decoupled block-SAT oracle checks on Lemma 2 `(L2a)`, `(L2b)` (`>40,000` `5`-pebble core configs), `(L2c)` (`>50,000` `4`-pebble non-$a$ configs): **PASSED**
   - `[4/5]` Exhaustive Subcase `2B` witness-update rule (`>50,000` outside-pebble configs) + multi-step `420`-var `6`-pebble Duplicator game sequences: **PASSED**
   - `[5/5]` Proposition 2 lifting construction + Corollary 1 parameter separation: **PASSED**
   - Result: `ALL 5 INDEPENDENT SUITES PASSED!` (`18.86s` real, `24,379,392` B max RSS, `exit 0`, AST `floats= [] divs= [] fdivs= [] random= []`).
2. **Author verifier** [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/verify.py) (`1,131`L):
   - Result: `PASS` (`Suites 0–4 PASS`: `431` steps, `352` clauses & `1,228` width-$\le 6$ resolvent pairs, prime-implicate capture, `6,906` Subcase-B configs & `2,490` `420`-var queries, semantic UNSAT + `COR 1`; `10.17s` real, `26,017,792` B max RSS, `exit 0`, AST `([], [], [], [])`, `0` `__pycache__`).
