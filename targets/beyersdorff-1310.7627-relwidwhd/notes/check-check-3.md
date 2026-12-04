# Independent Gate 1 + Gate 2 Verification Report (`check-3`): `targets/beyersdorff-1310.7627-relwidwhd/`

## Verdict: **PASS**

Checked independently against primary source [`tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex), [`TARGET.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/TARGET.md), [`COUNTEREXAMPLE.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/COUNTEREXAMPLE.md), [`notes/lit-check-attack-2.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/lit-check-attack-2.md), and Gate 2 receipt [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/novelty-gate2-watch-6.md), with zero blockers and zero nits.

---

## 1. Primary-Source Statement & Definition Fidelity

- Verified verbatim against [`2013_PHP_arxiv2.tex`](file:///Users/kolinhuang/Documents/open-math/tools/.arxiv_cache/eprint/1310.7627/2013_PHP_arxiv2.tex):
  - `con:relwidwhd` (`L2592–2597`): `\fa\, q \in \NN \, \fa\, F \in \Pcls{q} : \wid(F) \le \whardness(F) + q - 1`, noting item 1 (`Holds for q <= 2. So the first real case is F \in 3-CLS \cap USAT`).
  - `def:swid` (`L2016–2018`) and `def:whd` (`L2021–2027`): both `wid(F)` and `whd(F)` count clause length (`|C|`), matching `Proposition 1`, `Theorem 1`, `Proposition 2`, and `Corollary 1` in `COUNTEREXAMPLE.md` (`L27–38`, `L75–95`, `L324–348`).
  - `def:kconsissym`, `lem:kconsissym`, and `corol thm:methodwhdlbsym` (`L2605–2632`): symmetric $k$-consistency characterizes $\mathrm{wid}(F) > k$ for $F \in \mathcal{USAT}$.
  - `lem:inpresdec` (`L2521–2523`) and `lem:charackres` (`L2526–2545`): match the self-contained proof of Krebs–Mahajan–Shukla (`ECCC TR16-164` Theorem 2) in `Proposition 2` (`L324–337`).
- Explicit $F_{16} \in 3\text{-}\mathcal{CLS} \cap \mathcal{USAT}$ (`420` variables, `432` exact 3-clauses) gives $\mathrm{whd}(F_{16}) = 4$ and $\mathrm{wid}(F_{16}) = 7 > 4 + 3 - 1 = 6$, refuting `con:relwidwhd` at its minimal open parameter $(q, \mathrm{whd}) = (3, 4)$ and demonstrating tightness of `TR16-164` Theorem 2's $2\,\mathrm{whd}(F) - 1$ upper bound at $\mathrm{whd} = 4$.

---

## 2. Independent Blind Exact Verification & Target Script Runs

### A. Blind Independent Verifier (`notes/indep_check_check-3.py`)

Written purely from `COUNTEREXAMPLE.md` and `2013_PHP_arxiv2.tex` before reading `verify.py`: [`notes/indep_check_check-3.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/indep_check_check-3.py) (`926` lines).

- Command:
  `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/beyersdorff-1310.7627-relwidwhd/notes/indep_check_check-3.py`
- Output & resources:
  - `Suite 1 (F_16 structure, USAT, 431-step DAG whd<=4 wid<=7): PASS` (including exact DPLL check of all `16` $\tau_W \in \{0, 1\}^4$ on $G_+$ and $\mathbf{0} * G_+ \in \mathcal{USAT}$)
  - `Suite 2 (K_6(G_+) == F_all, 352 clauses, C1-C3): PASS`
  - `Suite 3 (Prime-implicate capture in Lemma 2 & Dominance C1'): PASS`
  - `Suite 4 (2B exhaustive 228+912+12996+372 patterns, 657 420-var queries): PASS`
  - `INDEP_CHECK_3_BEYERSDORFF_1310_PASS (elapsed_ns=24910010291)`
  - `25.05 real`, `29835264` B max RSS, `exit 0`.
- AST audit (`notes/indep_check_check-3.py`, `926` lines): `[('Name_float', 896)]`, where line `896` is `isinstance(node.value, float)` inside `self_ast_audit()` (`0` float literals, `0` `/`, `0` `//`, `0` `random`).

### B. Finder Verifier (`verify.py`)

- File: [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/verify.py) (`1131` lines).
- Command:
  `PYTHONDONTWRITEBYTECODE=1 OMP_NUM_THREADS=1 /usr/bin/time -l .venv/bin/python -u targets/beyersdorff-1310.7627-relwidwhd/verify.py`
- Output & resources:
  - `[Suite 0] PASS: F_16 (420 vars, 432 3-clauses) refuted in 431 steps (whd <= 4, wid <= 7)`
  - `[Suite 1] PASS: K_6(G_+) == F_all (352 = 36+128+24+42+52+70 clauses; 1228 width-<=6 resolvent pairs subsumed; |C_P|=1: 18, |C_P|=2: 40)`
  - `[Suite 2] PASS: Exact prime-implicate capture verified for all 8 w0=1 (all lengths), all 4 (w0=0,w3=1) (len<=5), and (0,1,1,0) (len<=4), plus constructive solver checks`
  - `[Suite 3] PASS: Explicit analytic Duplicator rule verified on all 6906 Subcase-B configurations (0 failures) and 2490 full 420-var queries`
  - `[Suite 4] PASS: F_16 in 3-CLS intersect USAT verified semantically; whd(F_16)=4, wid(F_16)=7 > 6=whd+q-1 (and matches TR16-164 bound 2*whd-1=7)`
  - `PASS`
  - `11.57 real`, `23265280` B max RSS, `exit 0`; `0` `__pycache__` directories.
- AST audit (`verify.py`, `1131` lines): `[]` (`0` floats, `0` `/`, `0` `//`, `0` `random`).

---

## 3. Gate 2 Novelty & Literature Status

- [`notes/lit-check-attack-2.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/lit-check-attack-2.md) and [`notes/novelty-gate2-watch-6.md`](file:///Users/kolinhuang/Documents/open-math/targets/beyersdorff-1310.7627-relwidwhd/notes/novelty-gate2-watch-6.md) record `PASS (NOVEL / CLEAR)` (`ECCC TR16-164` explicitly credited and `OpenAlex W2579007905` `cited_by_count: 0`, `1310.7627` `8/8` & *SAT 2014* `19/19` S2 citers clear, access gaps for Springer *SAT 2014* PDF / Cronfa theses / DBLP Anubis gate / S2 `429` disclosed).
