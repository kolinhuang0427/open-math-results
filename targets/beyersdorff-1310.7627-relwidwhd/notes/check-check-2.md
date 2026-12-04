# Independent Gate 1 + Gate 2 Report (`check-2`): `targets/beyersdorff-1310.7627-relwidwhd/`

**Verdict: PASS** (`0` blockers, `0` nits).

## 1. Gate 1 Primary-Source & Novelty Audit
- **Primary source (`tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex`):**
  - Verified verbatim against [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/TARGET.md) (`L1–42`) and [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/COUNTEREXAMPLE.md) (`L1–361`):
    - `L1901–1949`: clauses, partial assignments, $\varphi * F$, resolution $C \diamond D$, proofs $R : F \vdash C$.
    - `L2015–2027`: $\mathrm{wid}(F)$ (`def:swid`) and $\mathrm{whd}(F)$ (`def:whd`, $k$-resolution).
    - `L2526–2545`: `lem:charackres` input-resolution characterization of $k$-resolution closure.
    - `L2592–2597`: `con:relwidwhd` ($\forall q \in \mathbb{N}\, \forall F \in q\text{-}\mathcal{CLS} : \mathrm{wid}(F) \le \mathrm{whd}(F) + q - 1$, first open case $F \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$).
    - `L2605–2632`: `def:kconsissym`, `lem:kconsissym`, and `thm:methodwhdlbsym` (Atserias–Dalmau symmetric $k$-consistency characterization of $\mathrm{wid}(F) > k$).
- **Prior art & local novelty:**
  - `tools/isitsolved_watch.py query "1310.7627"` shows only parent-paper outclaims `IIS-C-2716` / `IIS-C-2914`; `query "relwidwhd"` -> `counts={}`.
  - `tools/novelty_grep.py "relwidwhd"` -> `# 0 lines across 0/2717 files`; `"1310.7627"` hits only unrelated `beyersdorff-1310.7627-semspace-whardness` (explicitly excluding `con:relwidwhd`) and citation metadata (`W2579007905` = Krebs–Mahajan–Shukla `ECCC TR16-164`).
  - `notes/lit-check-attack-2.md` (`L1–93`) transparently credits `TR16-164` (`Theorem 2`: $\mathrm{wid}(F) \le \mathrm{whd}(F) + \max(\mathrm{whd}(F), q) - 1$) and discloses API/Anubis/thesis timeout limits.

## 2. Gate 2 Mathematical Audit (`COUNTEREXAMPLE.md` `L1–361`)
- **Construction (`L49–70`):** Sound. $F_{16}$ has $4 + 16 \cdot 26 = 420$ variables and $16 \cdot 27 = 432$ distinct exact non-tautological 3-clauses.
- **Proposition 1 (`L75–95`):** Sound. Explicit 431-step resolution DAG derives $\bot$ (`16 * 26 = 416` steps to derive $W_\sigma$ for each $\sigma \in \{0,1\}^4$ with $\min(|C_1|, |C_2|) \le 4$ and $|C| \le 7$, plus `15`-step binary tree on $W_\sigma \vdash \bot$), proving $F_{16} \in \mathcal{USAT}$, $\mathrm{whd}(F_{16}) \le 4$, and $\mathrm{wid}(F_{16}) \le 7$.
- **Lemma 1 & Corollaries (C1)–(C3) (`L99–203`):** Sound. Exact fixed-point classification $\mathcal{K}_6(G_+) = \mathcal{F}_{\mathrm{all}}$ (`36 + 128 + 24 + 42 + 52 + 70 = 352` clauses, subsumption-antichain, closed under all width-$\le 6$ resolutions), yielding monotonicity / $w_1 \Rightarrow w_0$ Dominance (`C1'`), non-triviality $|C_P| \ge 1$ (`C2`), and exact $|C_P| \le 2$ census (`18` clauses with $|C_P|=1$ all containing $\{w_0, w_1\}$; `40` clauses with $|C_P|=2$) (`C3`).
- **Lemma 2 (`L208–257`):** Sound. Constructive local satisfiability under $\bot \notin (\tau_W \cup \varphi_P) * \mathcal{K}_6(G_+)$ in all three regimes `(L2a)` ($t_0=1$, any $n(\varphi_P)$), `(L2b)` ($t_3=1$, $n(\varphi_P) \le 5$), and `(L2c)` ($\tau_W=(0,1,1,0)$, $n(\varphi_P) \le 4$).
- **Theorem 1 (`L268–317`):** Sound. $\mathcal{P}$ satisfies non-emptiness, consistency ($n(\varphi) \le 6$), downward closure, and extension property (`Case 0`, `Case 1` via width-$\le 6$ resolvent closure, and `Case 2` via `Subcase 2A` + exhaustive `Subcase 2B.0–2B.5` witness updates), yielding $\mathrm{wid}(F_{16}) \ge 7$.
- **Proposition 2 & Corollary 1 (`L324–348`):** Sound self-contained proof of Krebs–Mahajan–Shukla `TR16-164` Theorem 2 ($\mathrm{wid}(F) \le k + \max(k, q) - 1$) via `lem:charackres` + `lem:inpresdec` (verified carefully: $\widehat{D}_j \cap \overline{C} = \emptyset$ because $D_j \in \varphi_C * H$, ensuring every executed resolution eliminates a fresh literal of $\widehat{D}_j$), forcing $\mathrm{whd}(F_{16}) = 4$ and refuting `con:relwidwhd` ($7 > 4 + 3 - 1 = 6$) while proving tightness of `TR16-164` at $\mathrm{whd} = 4$.

## 3. Blind Verifier (`notes/indep_check_check-2.py`, `679` lines)
Written and executed completely blind before opening `verify.py` or peer notes:
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/beyersdorff-1310.7627-relwidwhd/notes/indep_check_check-2.py`
- Output: `INDEP_CHECK_2_BEYERSDORFF_RELWIDWHD_PASS (427 ms)` (`exit 0`, `0.49s` real, `20,381,696` B max RSS).
- Covers: `420`-var `432`-clause construction, semantic UNSAT across all `16` $\tau_W$ (all `4` $(u_1, u_2)$ branches + unit propagation), `431`-step DAG (`whd=4, wid=7`); exact bitmask fixed-point $\mathcal{K}_6(G_+) == \mathcal{F}_{\mathrm{all}}$ (`352` clauses) and `(C1)–(C3)`; **unrestricted** prime-implicate capture of `B_1[\tau_W], B_2[\tau_W]` and cross-block bridge across all `16` $\tau_W$ (`L2a` all lengths, `L2b` len $\le 5$, `L2c` len $\le 4$); and all `3,221` distinct Subcase-2B outside-pebble configurations.
- AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.

## 4. Author Verifier Audit (`verify.py`, `1,131` lines)
- Command: `/usr/bin/time -l env PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 .venv/bin/python -u targets/beyersdorff-1310.7627-relwidwhd/verify.py`
- Output: `Suite 0`..`Suite 4` `PASS` (`431` steps, `K_6(G_+) == F_all` `352` clauses & `1,228` width-$\le 6$ pairs, exact PI capture, `6,906` Subcase-B configs & `2,490` full 420-var queries, semantic UNSAT, `PASS`) (`exit 0`, `12.91s` real, `24,870,912` B max RSS).
- Independent AST audit: `{'floats': [], 'divs': [], 'fdivs': [], 'fcalls': [], 'rand': []}`.
- Bytecode check: `find targets/beyersdorff-1310.7627-relwidwhd -name "__pycache__"` returned empty (`0` `__pycache__` dirs).
