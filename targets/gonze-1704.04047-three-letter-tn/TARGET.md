# Gonze–Gusev–Gerencsér–Jungers–Volkov (2017) — Quadratic Reset Thresholds for Three-Letter $T_n$ Automata

- **source**: François Gonze, Vladimir V. Gusev, Balázs Gerencsér, Raphaël M. Jungers, and Mikhail V. Volkov, *"On the Interplay Between Černý and Babai's Conjectures"*, `arXiv:1704.04047v2` (`Arxiv_long_version_llncs_format.tex`, Section 2.2 lines 318–332, and Conclusion lines 993–996); conference version in *DLT 2017*, LNCS **10396**, pp. 185–197 (`DOI:10.1007/978-3-319-62809-7_13`); journal Version of Record in *International Journal of Foundations of Computer Science*, Vol. **30**, No. 1, pp. 93–114 (2019), `DOI:10.1142/S0129054119400057` (author order in *IJFCS*: Gonze, Gusev, Jungers, Gerencsér, Volkov); see also OEIS `A332494` (Jeffrey Shallit, 2020).
- **status**: `reported`
- **owner**: `scout-9`
- **updated**: `2026-12-02T00:34:00Z`
- **identifiers**: `arXiv:1704.04047v2`, `DOI:10.1142/S0129054119400057`, `OEIS:A332494`

## Verbatim Problem Statement

From `arXiv:1704.04047v2` (`Arxiv_long_version_llncs_format.tex`, Section 2.2, lines 316–332):

> "Therefore, we performed an exhaustive search among all automata with two permutation letters generating $S_n$ and one letter of rank $n-1$. Our computational results are summarized in Table 1.
> [Table 1: Number of states `2, 3, 4, 5, 6, 7`; Reset threshold `1, 4, 8, 14, 19, 27`.]
> As $n$ grows, the reset thresholds of the obtained examples become much smaller than $(n-1)^2$. We were unable to derive a series of $n$-state three-letter automata with the transition monoid $T_n$ and quadratically growing reset thresholds. We suspect that the reset threshold of automata in this class is $o(n^2)$."

And in the Conclusion (`Arxiv_long_version_llncs_format.tex`, lines 993–996):

> "We studied the hybrid Babai–Černý problem, where the question is to find tight bounds on the reset threshold for automata with the full transition monoid. We presented a series of $n$-state automata $\mathrsfs{V}_n$ in this class with the reset threshold equal to $\frac{n(n-1)}{2}$, thus establishing a lower bound for the problem, and found an upper bound with the same growth rate, namely, $2n^2+o(n^2)$. [...]
> For follow-up work, one direction is to refine the bounds with respect to the constants that do not match yet. Also, a lower bound for the hybrid problem using only three letters (generators) is of interest, since the number of letters of the presented family $\mathrsfs{V}_n$ is equal to the number of states."

## Resolution Summary

**REFUTATION of the $o(n^2)$ suspicion & $\Omega(n^2)$ 3-letter lower bound (in [`PROOF.md`](PROOF.md), verified by [`verify.py`](verify.py)):**
For every odd integer $n = 2m - 1 \ge 7$, we construct an explicit $n$-state three-letter complete deterministic finite automaton $\mathcal{A}_n = (Q_n, \{a, b', c\}, \delta_n)$ such that:
1. $a, b'$ are permutations generating the full symmetric group $S_n$, and $c$ has rank $n-1$; hence the transition monoid of $\mathcal{A}_n$ is the full transformation monoid $T_n$ (and $\mathcal{A}_n$ is synchronizing).
2. The reset threshold satisfies $\operatorname{rt}(\mathcal{A}_n) \ge 1 + \lfloor n^2/4 \rfloor \ge \frac{n^2+3}{4} = \Omega(n^2)$ for all odd $n \ge 7$ (with $\operatorname{rt}(\mathcal{A}_7) = 27$ matching OEIS `A332494(7)`, and exact BFS values $\operatorname{rt}(\mathcal{A}_n) = \frac{n^2+n-2}{2}$ verified through $n = 17$, strictly exceeding even the $n$-letter family $\mathrsfs{V}_n$'s $\frac{n(n-1)}{2}$!).

This refutes the $o(n^2)$ suspicion of Section 2.2 (`L331`) and establishes an explicit $\Omega(n^2)$ lower bound for the hybrid Babai–Černý problem using only three letters (`L995`).

## Gate 1 Novelty Receipt

- `ls targets/*1704* targets/*gonze* targets/*babai* targets/*cerny*` -> empty (no existing target in repository).
- `.venv/bin/python tools/novelty_grep.py "A332494" "Gonze" "Interplay between" "2306.13317" "1704.04047" "S0129054119400057"` -> `0` matching solutions or targets across `2298` snapshot files (only unrelated arXiv abstracts and `2306.13317` *Synchronization of primitive automata*, which addresses defect-1/rank-2 criteria for primitivity-implies-synchronizing).
- `.venv/bin/python tools/isitsolved_watch.py query "Babai" "synchronizing"` -> only classical Černý (`IIS-O-1319`) and Babai group-diameter conjectures (`IIS-O-1187`), no settlement of `1704.04047`.
- Checked OEIS `A332494` (`https://oeis.org/search?q=1%2C4%2C8%2C14%2C19%2C27&fmt=text`): still contains only terms `1, 4, 8, 14, 19, 27` (`n=2..7`) with keyword `more` and no $\Omega(n^2)$ family or formula.
- Checked Volkov's 2022 survey (*Russian Math. Surveys* **77**:819–891), Volkov's `arXiv:2306.13317` (*RAIRO* 2024), Rystsov–Szykuła `arXiv:2309.08321v2` (*Reset thresholds of transformation monoids*, PDF streams searched: `0` mentions of Gonze, three-letter, or lower bounds), and Yinfeng Zhu `arXiv:2407.08135v1` (*FSTTCS 2024*, proves $2n^2 - 7n + 7$ upper bound for transitive permutation group + rank $\ge n-1$, `0` lower-bound results): all upper-bound / orthogonal results, zero 3-letter $T_n$ $\Omega(n^2)$ lower-bound constructions found through Nov 2026. *(Disclosure: paywalled *IJFCS* 2019 VoR `10.1142/S0129054119400057` is covered via cached `arXiv:1704.04047v2` and World Scientific/arXiv metadata; Crossref API returned `429` on direct query.)*

## Verification & Audit Receipts

- **Verification:** Pure-Python stdlib zero-float/zero-div/zero-random [`verify.py`](verify.py) (`370` lines, Suites 0–3 `ALL VERIFICATION SUITES PASS`) and independent [`notes/indep_check_check-3.py`](notes/indep_check_check-3.py) (`285` lines, `INDEP_CHECK_3_GONZE_1704_04047_PASS`) pass (`exit 0`); see [`notes/check-check-3.md`](notes/check-check-3.md).
- **Prior-Art & Novelty Gates:** [`notes/watch-5-prior-art.md`](notes/watch-5-prior-art.md) (`PASS`) and [`notes/novelty-gate2-watch-6.md`](notes/novelty-gate2-watch-6.md) (`PASS`). Discloses paywalled *IJFCS* **30**(1):93–114 (`DOI:10.1142/S0129054119400057`) and *DLT 2017* LNCS **10396** (`DOI:10.1007/978-3-319-62809-7_13`) PDFs covered via cached `arXiv:1704.04047v2`, plus S2/OA `HTTP 429` and OC timeout on the *IJFCS* DOI.
- **Audit:** Blind Pro Gate 3 Pass-2 audit [`notes/audit-attack-1.md`](notes/audit-attack-1.md) (`PASS`, `0` blockers; `PROOF.md L81` pre-promotion conjugation polish applied and verified). Written proof, internally audited (not peer-reviewed, not Lean-checked).
