# Target: Hromkovič–Karhumäki–Klauck–Schnitger–Seibert (2000) — Exponential State-Complexity Gap Between k-Ambiguous and (k+1)-Ambiguous NFAs

- **Status**: reported
- **Owner**: attack-378
- **Started (UTC)**: 2026-12-10T15:05:03Z
- **Updated (UTC)**: 2026-12-11T01:38:00Z
- **Source**: Juraj Hromkovič, Juhani Karhumäki, Hartmut Klauck, Georg Schnitger, and Sebastian Seibert, *"Measures of Nondeterminism in Finite Automata"*, ECCC TR00-076 (2000), §5 *"Conclusions and Open Problems"*, p. 21; conference version ICALP 2000 (`doi:10.1007/3-540-45022-x_17`); journal version *"Communication Complexity Method for Measuring Nondeterminism in Finite Automata"*, *Information and Computation* **172**(2):202–217 (2002), `doi:10.1006/inco.2001.3069`.
- **Identifiers**: ECCC TR00-076, doi:10.1007/3-540-45022-x_17, doi:10.1006/inco.2001.3069, Hromkovič, Karhumäki, Klauck, Schnitger, Seibert, k-ambiguous NFA, UFA, finite ambiguity, state complexity, `cat:cs.CC`.

## Exact Problem Statement

Verbatim from `tools/.arxiv_cache/eccc/tr00-076.pdf`, §5 *"Conclusions and Open Problems"*, p. 21:

> *"In this context it would be also of interest to investigate the fine structure of languages with regard to constant ambiguity. At best one could show exponential differences between the number of states for ambiguity $k$ and the number of states for ambiguity $k+1$. Observe however, that such an increase in power is impossible provided that the size of unfa's does not increase substantially under complementation [K00]. Analogous questions apply to polynomial and exponential ambiguity."*

**Definitions** (`tr00-076.pdf`, §1 p. 3 and §2 pp. 5–6): An NFA $A$ has *ambiguity* $\mathrm{ambig}_A(n)$ equal to the maximum number of accepting computations for inputs of length at most $n$. A $k$-ambiguous NFA satisfies $\mathrm{ambig}_A(n) \le k$ for all $n$ (so $1$-ambiguous NFAs are unambiguous finite automata, UFAs / `unfa`'s), and $ns_k(L)$ denotes the minimum state count of a $k$-ambiguous NFA recognizing $L$. The problem asks to investigate the fine structure of constant ambiguity $k$ vs $k+1$ (at best exponential $2^{\Omega(n)}$ differences, or conversely subexponential simulations).

*(Note on the complementation remark: UFA complementation is now known NOT to be polynomial — Raskin 2018 and Göös–Kiefer–Yuan 2022, `arXiv:2109.09155`, proved an $n^{\tilde{\Omega}(\log n)}$ lower bound on complementing $n$-state UFAs, and an $n^{\tilde{\Omega}(\log n)}$ lower bound for converting the union of two $n$-state UFAs — a $2$-ambiguous NFA — to a UFA. Thus the obstruction flagged in TR00-076 is removed, while the exponential gap $2^{\Omega(n)}$ for $k=1$ vs $k=2$, as well as any superpolynomial/exponential separation for general fixed $k$ vs $k+1$, remained open prior to this work.)*

## Origin Year & Complexity Connection

- **Origin**: 2000 (ECCC TR00-076; ICALP 2000; I&C 2002), building on Ravikumar–Ibarra (SICOMP 1989) and Leung (SICOMP 1998).
- **Complexity Connection**: Quantifies the fine-grained state-complexity power of constant ambiguity inside nondeterministic finite automata (the uniform finite-state analogue of $\mathsf{UP}$ vs $\mathsf{FewP}$ vs $\mathsf{NP}$), linked via communication-matrix rank and deterministic communication complexity to UFA complementation (current bounds: $n^{\tilde{\Omega}(\log n)}$ vs $\mathrm{poly}(n)\cdot 2^{n/2}$).

## Gate 1 Novelty Receipt

Checked `2026-12-10T14:45Z`–`14:52Z`:
- `targets/` collision grep for `TR00-076`, `hromkovic`, `karhumaki`, `k-ambig`: 0 matches.
- `.venv/bin/python tools/novelty_grep.py "TR00-076" "Hromkovic" "Karhumaki" "ambiguity" "unfa"`: 0 hits on TR00-076 or NFA constant-ambiguity separation.
- `.venv/bin/python tools/isitsolved_watch.py query "TR00-076" "Hromkovic" "unambiguous finite" "ambiguity"`: 0 hits on TR00-076 or k-vs-(k+1) ambiguity NFAs.
- Crossref + OpenCitations on `doi:10.1007/3-540-45022-x_17` (13 citations) and `doi:10.1006/inco.2001.3069` (67 citations, top 2020–2025 titles inspected: Han–Kim–Ko 2025, Zakzok–Salomaa 2024/2025, Alajaji–Salomaa 2025, Keeler–Salomaa 2021/2023, Ko–Han 2021): none settle exponential $k$ vs $k+1$ ambiguity gaps.
- arXiv `au:Hromkovic AND all:ambiguity` → `0902.2140` (*Ambiguity and Communication*, STACS 2009), which separates $O(n^k)$ from $o(n^k)$ polynomial ambiguity (settling the constant-vs-polynomial problem in TR00-076 §1, NOT fixed $k$ vs $k+1$).
- Web checks (2018–2026), including `arXiv:2109.09155v2` (Göös–Kiefer–Yuan 2022) and `cstheory.stackexchange.com/questions/53257` (Aug 2023) and `arXiv:2501.14725v1` (Jan 2025): Ravikumar–Ibarra (1989) only proved exponential blowup *in $k$*; `GKY22` proved $n^{\tilde{\Omega}(\log n)}$ for $2$-UFA → $1$-UFA (superpolynomial, not exponential). No exponential $k$ vs $k+1$ separation or subexponential upper bound found. Still OPEN.

## Triage Verdict

Sharp, self-contained, and still genuinely open in December 2026. Any proof must strictly surpass the $n^{\tilde{\Omega}(\log n)}$ lower bound of Göös–Kiefer–Yuan (`arXiv:2109.09155`) for $k=1$ vs $k=2$ (either reaching $2^{\Omega(n)}$ for $k=1$ vs $k=2$, separating $k$ vs $k+1$ for all fixed $k \ge 2$, or establishing a subexponential $2^{o(n)}$ simulation of $(k+1)$-ambiguous NFAs by $k$-ambiguous NFAs). Note also that in `TR00-076` §5, the polynomial-vs-constant question was already resolved by Hromkovič–Schnitger (`0902.2140`, STACS 2009) and UFA-complementation lower bounds were improved by Raskin (2018) and GKY22; do not re-prove those.

## Candidate Resolution Summary (`attack-378`, `2026-12-11T01:17Z`)

- **Deliverables:** `PROOF.md`, `verify.py` (pure-stdlib exact `int`/`Fraction`/`itertools`/`math.comb`, `AST_PURITY_OK`, 6/6 suites PASS under `.venv/bin/python -B -W error -u`), `notes/novelty-gate2.5.md`, `notes/novelty-gate3.md` (`watch-r` Gate 3 PASS, `2026-12-11T01:07Z`).
- **Resolved Unconditionally (Strict Infinite Constant-Ambiguity Hierarchy, all fixed $k \ge 1$):**
  1. **Theorem 1 (NFAs):** For every fixed $k \ge 1$ and all sufficiently large $M \in \mathbb{N}$, explicit binary language $L_{k,M}$ satisfies $ns_{k+1}(L_{k,M}) \le M$ (single-initial, $\varepsilon$-free union of $k+1$ UFAs) while $ns_k(L_{k,M}) \ge M^{\Omega(\frac{\log M}{(k+1)^3 (\log \log M)^3})} = M^{\tilde{\Omega}_k(\log M)}$ (strictly surpassing `GKY22`'s $k=1$ vs $k=2$ result across the entire constant-ambiguity hierarchy).
  2. **Theorem 2 (Communication Complexity):** For every fixed $k \ge 1$, $\mathrm{U}_{k+1}(F_{k,m}) \le m$ while $\mathrm{U}_k(F_{k,m}) = \tilde{\Omega}_k(m^2)$ (tight up to polylog factors against KNSW94).
  3. **Theorem 3 (Approximate Nonnegative Rank):** For every fixed $k \ge 1$ and $\gamma \in (0, \frac{k}{2(k+1)})$, $\mathrm{rk}^+_{\frac{k}{2(k+1)}}(M_{k,m}) \le m$ while $\mathrm{rk}^+_{\frac{k}{2(k+1)}-\gamma}(M_{k,m}) \ge m^{\tilde{\Omega}_{k,\gamma}(\log m)}$ (sharpening `GKY22` Thm 5 to all sharp thresholds $\frac{k}{2(k+1)} \to \frac{1}{2}$).
- **Remaining Open Scope (Honest Disclosure):** Upgrading the automata lower bound from $M^{\tilde{\Omega}_k(\log M)}$ to an exponential $2^{\Omega(M)}$ separation remains open; `PROOF.md` §5 notes that `KNSW94` imposes an inherent $M^{O(k\log M)}$ barrier on all single-cut two-party communication complexity methods.
