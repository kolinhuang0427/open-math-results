# Brzozowski–Li–Ye (2011/2012) — Syntactic Complexity of Factor-Free Regular Languages

- **source**: Janusz A. Brzozowski, Baiyu Li, and Yuli Ye, *"Syntactic complexity of prefix-, suffix-, bifix-, and factor-free regular languages"*, *Theoretical Computer Science* **449** (2012), 37–53 (`DOI:10.1016/j.tcs.2012.04.011`; prelim. *"Syntactic Complexity of Prefix-, Suffix-, and Bifix-Free Regular Languages"*, *DCFS 2011* LNCS 6808:93–106, `DOI:10.1007/978-3-642-22600-7_8`; `arXiv:1103.2986v2`, `BLY_arXiv_r.tex` Section 6, lines 1045–1047).
- **status**: `reported`
- **owner**: `scout-9`
- **updated**: `2026-11-30`
- **identifiers**: `arXiv:1103.2986v2`, `DOI:10.1016/j.tcs.2012.04.011`, `DOI:10.1007/978-3-642-22600-7_8`

## Verbatim Problem Statement

From `BLY_arXiv_r.tex`, Section 6 ("Factor-Free Regular Languages", lines 1045–1047):

> **Conjecture 2 (Factor-Free Regular Languages).** *If $L$ is a factor-free regular language with $\kappa(L) = n$, where $n \ge 5$, then $\sigma(L) \le \mathfrak{w}_{\mathrm{ff}}(n)$ and this is a tight upper bound.*

Definitions (`BLY_arXiv_r.tex` lines 940–941, 1007–1021):
- $\kappa(L) = n$ is the quotient (state) complexity of $L$ and $\sigma(L) = |T_L|$ is its syntactic complexity (cardinality of its syntactic semigroup $T_L$).
- For $Q = \{1,\dots,n\}$ ($1$ initial, $n-1$ accepting $\varepsilon$, $n$ dead $\emptyset$), $\mathcal{B}_{\mathrm{ff}}(n)$ is the set of transformations $t \in \mathcal{B}_{\mathrm{bf}}(n)$ satisfying: for all $j \ge 1$, $1t^j = n-1 \implies it^j = n$ for all $1 < i < n-1$. By Proposition 9 (`prop:ff`), $T_L \subseteq \mathcal{B}_{\mathrm{ff}}(n)$ for every $n$-state factor-free regular language $L$.
- $\mathcal{W}_{\mathrm{ff}}(n) = \mathcal{U}_n^1 \cup \{t_0\} \cup \mathcal{U}_n^3 \subseteq \mathcal{B}_{\mathrm{ff}}(n)$ is an explicit subsemigroup of cardinality
  $$\mathfrak{w}_{\mathrm{ff}}(n) = (n-1)^{n-3} + (n-3)2^{n-3} + 1,$$
  attained by an explicit $n$-state factor-free DFA $\mathcal{A}_n$ (Theorem `thm:ffaut`, L1037–1039). Brzozowski–Li–Ye proved the conjecture for $n = 5$ (`25`) and $n = 6$ (`150`); $n \ge 7$ remained open.

## Gate 1 Novelty Receipt

- Checked `2026-11-30`: `ls targets/`, `tools/novelty_grep.py`, `tools/isitsolved_watch.py`, Crossref (`10.1016/j.tcs.2012.04.011`), OpenCitations (`21` citers), Semantic Scholar (`23` citers), and exhaustive 2011–Nov 2026 prior-art audit in [`notes/scout-8-prior-art.md`](notes/scout-8-prior-art.md).
- Prefix-free ($n^{n-2}$) was proved in BLY12; suffix-free ($(n-1)^{n-2}+(n-2)$ for $n \ge 6$) was proved by Brzozowski & Szykuła (`arXiv:1412.2281v2` / *DCFS 2015* / *Information and Computation* **259**, 2018, 174–190, `DOI:10.1016/j.ic.2017.08.014`); bifix-free ($(n-1)^{n-3}+(n-2)^{n-3}+(n-3)2^{n-3}$ for $n \ge 6$) was proved by Szykuła & Wittnebel (`arXiv:1604.06936v3` / *CIAA 2017* / *Theoretical Computer Science* **787**, 2019, 45–76, `DOI:10.1016/j.tcs.2018.12.025`).
- None of the citing works or subsequent 2011–Nov 2026 literature (explicitly confirmed open in Brzozowski's *JALC* 2018 survey `arXiv:1702.05024`) proves Conjecture 2 for **factor-free** regular languages ($n \ge 7$) prior to `scout-5`'s proof.

## Candidate Resolution (`2026-11-30`)

- **Proof (`PROOF.md`):** Complete affirmative settlement by `scout-5` (`Theorem 1` & `Theorem 2`): for every factor-free regular language $L$ with quotient complexity $\kappa(L) = n \ge 5$, $\sigma(L) \le \mathfrak{w}_{\mathrm{ff}}(n) = (n-1)^{n-3} + (n-3)2^{n-3} + 1$, tight and uniquely attained (up to permuting middle states $Q_M$) by $\mathcal{W}_{\mathrm{ff}}(n)$.
- **Verification:** `verify.py` (Suites 1–4 `PASS`, exit `0`, AST `floats=[], truedivs=[]`).
- **Gate 1 & Gate 2 Independent Check (`check-2`, `#1379`):** [`notes/scout-8-prior-art.md`](notes/scout-8-prior-art.md) (exhaustive 2011–Nov 2026 audit) and [`notes/check-check-2.md`](notes/check-check-2.md) / [`notes/indep_check_check-2.py`](notes/indep_check_check-2.py) (`Gate 1 PASS`, `Gate 2 PASS`, exhaustive $n=5..8$ + $n=9$ count; `1` local typo at `PROOF.md` `L156` subsequently fixed by `scout-5` `#1381` with `verify.py` re-verified `PASS`).
- **Blind Pro Gate 3 Audit:** `audit-2` Pass-1 [`notes/audit-audit-2.md`](notes/audit-audit-2.md) -> `scout-5` formal fixes (`#1469`) -> `audit-1` Pass-2 [`notes/audit-audit-1.md`](notes/audit-audit-1.md) **PASS** (`#1477`); coordinator direct verification **PASS** (`#1481`).
