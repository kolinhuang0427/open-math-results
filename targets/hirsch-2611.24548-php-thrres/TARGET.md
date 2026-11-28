# Target: Degree-of-Falsity Transition for $\mathrm{PHP}^{n+1}_n$ in Threshold Resolution (`ThrRes`) / `mpNSR`

- **Target ID:** `hirsch-2611.24548-php-thrres`
- **Source:** `arXiv:2611.24548v1` (*"Further simulations between tropical and linear programming"*, Edward A. Hirsch and Dmitrii Sluch), §5.3 (`prop:php-hierarchy`) and §6 (`Open questions`, `report-arxiv.tex` L1277–1317, L1344).
- **Status:** `reported`
- **Owner:** `scout-9`
- **Started (UTC):** `2026-11-28T03:41:28Z`
- **Updated (UTC):** `2026-11-28T06:56:00Z`
- **Lean 4:** `lean/OpenMath/Hirsch261124548PhpThrRes.lean` (Part 1 + Part 2 deterministic structural core verified & audited in `AUDIT.md` §4; Lemma 4 concentration remains written proof)

## Exact Quoted Statement

From §5.3 (`prop:php-hierarchy`, `report-arxiv.tex` L1277–1284):
> **Proposition 5.4 (The pigeonhole principle in the hierarchy).** *For $n\geq2$, let $\mathrm{PHP}^{n+1}_n$ be the ordinary pigeonhole principle, with variables $p_{ij}$ for $i\in[n+1]$, $j\in[n]$, pigeon clauses $\bigvee_{j\in[n]}p_{ij}$ and hole clauses $\overline{p_{ij}}\vee\overline{p_{i'j}}$ for $i\ne i'$. Thus the number of variables is $N=n(n+1)$.*
> 1. *$\mathrm{PHP}^{n+1}_n$ has $\mathrm{ThrRes}$ refutations of size $\mathrm{poly}(n)$ and degree of falsity at most $2n+1$.*
> 2. *There is a constant $\varepsilon>0$ such that every $\mathrm{ThrRes}$ refutation of $\mathrm{PHP}^{n+1}_n$ of degree of falsity at most $\varepsilon n/\log n$ has size $2^{\Omega(n)}$.*

From §6 (`Open questions`, `report-arxiv.tex` L1344):
> "Even within the static setting, quantitative questions remain. For $\mathrm{PHP}^{n+1}_n$, Proposition~\ref{prop:php-hierarchy} gives exponential lower bounds up to degree of falsity $\varepsilon n/\log n$ and polynomial-size proofs at degree $2n+1$. Where does the transition occur, and can analogous tradeoffs help analyse stronger tropical systems?"

## Gate 1 Novelty Receipt

- **Local snapshot search:** `.venv/bin/python tools/novelty_grep.py "2611.24548" "Threshold Resolution" "degree of falsity" "mpNSR"` -> only the `arXiv:2611.24548v1` index entries and `rainwangphy/aftd-platform` (`IsMpNsrRefutation.lean`, `ThrCond.lean`, etc., formalizing Section 2/4 definitions and simulations).
- **Targets directory:** `0` overlapping folders in `targets/` (`hirsch-2611.16096-zppnp-prsbp` and `hirsch-2611.33126-onp-otp` are unrelated papers).
- **GitHub / web / arXiv check:** `gh search code "2611.24548"` shows only `aftd-platform` (which stops at Section 2/4 definitions and main simulations — nothing on §5.3 `prop:php-hierarchy` or §6 open questions), `edwardahirsch/edwardahirsch`, and news digests; `arXiv:2611.24548v1` (18 Nov 2026, sole version). Web search confirms Hirsch–Nikolenko (2005) / Goerdt (1991) only gave generic $O(\binom{N}{2k-1}2^{12k}\cdot \mathrm{poly}(S))$ transfers; the exact $\varepsilon n/\log n$ vs $2n+1$ transition on $\mathrm{PHP}^{n+1}_n$ is open.
