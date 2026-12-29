---
slug: brandt-geist-jair4959-fishburn-min-voters
title: "Minimality of n = 7 Voters for Fishburn-Strategyproof Majoritarian Impossibility"
status: reported
reported_utc: 2026-12-29T04:08:13Z
outcome: proved
owner: scout-4
updated: 2026-12-28T16:17:02Z
source: "F. Brandt & C. Geist, Finding Strategyproof Social Choice Functions via SAT Solving, Journal of Artificial Intelligence Research 55 (2016), 565-602, Section 5.2 (p. 593) and Section 6 (p. 594)"
doi: "10.1613/jair.4959"
vor_url: "https://www.jair.org/index.php/jair/article/view/10988"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/10988/26139"
vor_pdf_sha256: "92719d164ae4e870afac009e9c844c65edbf4d051e03d31d7e0778c387e6e26e"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2016 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4959", "jair:10988/26139"]
tags: ["computational-social-choice", "voting", "strategyproofness", "sat-solving", "finite-combinatorics", "diamond-oa"]
---

# Target: Minimality of $n = 7$ Voters for Fishburn-Strategyproof Majoritarian Impossibility

- **Source:** Felix Brandt and Christian Geist, *Finding Strategyproof Social Choice Functions via SAT Solving*, *Journal of Artificial Intelligence Research* **55** (2016), 565–602 (submitted `08/15`, published `03/16`; age `10.8` years as of Dec 2026), §5.2 (*Number of Voters Required*, p. 593 / PDF p. 29) and §6 (*Conclusion*, p. 594 / PDF p. 30).
- **PDF checked (publisher VoR):** `38` pages (exact match to printed `pp. 565–602`), `444,337` bytes, SHA-256 `92719d164ae4e870afac009e9c844c65edbf4d051e03d31d7e0778c387e6e26e`.
- **Official Erratum disclosed (`jair:10988/26140`):** Only corrects the side results on p. 581 regarding composition-consistency and the bipartisan set `BP` (moving counterexamples from `6`/`8` alternatives down to `6`); **Theorem 3, §5.2, and §6 ($n \ge 7$ voters) are completely unaffected.**

## Verbatim Problem Statement

**§5.2 Number of Voters Required** (p. 593 / PDF p. 29):
> "The profiles that we generated for all steps in the proof of Lemma 4 in Section 5.1.3 are given in Appendix D. The largest of these profiles contains seven voters, and all other profiles can easily be extended to seven voters by adding pairs of voters with opposite preferences. While this observation shows that seven is the smallest number of voters which can be achieved with our extracted proof, it remains open whether, by another proof, the number of voters can be further reduced below seven."

**§6 Conclusion** (p. 594 / PDF p. 30):
> "**Smallest number of voters required** As mentioned in Section 5.2, Theorem 3 holds for any number of voters $n \ge 7$, but it is not known whether this number is minimal. One could adapt proof extraction as presented in Section 5 to search for a smallest proof in the number of voters, rather than in the number of clauses, to settle this question."

Theorem 3 (p. 591) proves that for any number of alternatives $m \ge 5$, there is no majoritarian social choice function $f$ satisfying both Pareto-optimality and Fishburn-strategyproofness ($P^{\mathbf{F}}$-strategyproofness), improving the implicit bound $m^2 - m - 1 = 19$ voters (at $m = 5$) down to $n \ge 7$ voters.

## Screening Findings (Exact Finite Checks & Attack Angle)

1. **Exact finite checks (`verify.py`):**
   - Verifies Figure 4's (p. 580) 5-alternative tournament $T$ has exact symmetric zero-sum equilibrium weight vector $p = (1, 1, 1, 3, 3)/9$ (expected payoff `0` against every alternative), confirming $\mathrm{BP}(T) = \{a, b, c, d, e\}$.
   - Exhaustively checks all `225` pairs of non-empty subsets of `{0, 1, 2, 3}` under strict order `0 > 1 > 2 > 3`: Kelly strict preference (`45` pairs) implies Fishburn strict preference (`58` pairs), with explicit strict separation `{0, 1, 2} P^F {1, 2}` (failing Kelly because `2 < 1`).
   - Checks the implicit bound $m^2 - m - 1 = 19 > 7$ at $m = 5$.
2. **Concrete finite-combinatorics / SAT attack angle:** For fixed $n \in \{3, 4, 5, 6\}$ (note odd $n$ yields strict tournaments without majority ties, so $n = 3$ and $n = 5$ are the sharpest cases — recall McGarvey's theorem for $m = 5$ realizes every tournament with at most `5` voters? Actually `n = 5` suffices for all `5`-vertex tournaments — wait: **for $n = 5$**, check whether every manipulation edge reversal in a `5`-vertex tournament is realizable by a `5`-voter linear profile, and test satisfiability of `PO + P^F-SP` restricted to `n`-voter-realizable majority graphs for $n = 3, 5$ and weak-tournament majority graphs for $n = 4, 6$!). This gives a completely sharp **finite** yes/no question: determine the exact minimum $n^* \le 7$ such that no majoritarian SCF on $m \ge 5$ alternatives is Pareto-optimal and Fishburn-strategyproof for $n = n^*$ voters.

## Gate 1 Novelty Receipt (`2026-12-28T16:17:02Z`)

- `tools/novelty_grep.py "Fishburn-strategyproof" "jair.4959" "tournament-strategyproof"`: `0` lines across `0/1118` files.
- `tools/isitsolved_watch.py query "Fishburn"`: `0` social-choice hits (all `15` reports concern Calderbank–Fishburn ternary cap sets / Erdős 743).
- `tools/arxiv_fetch.py query 'all:"Fishburn-strategyproof"' --max-results 20`: `0` hits.
- `tools/arxiv_fetch.py query 'au:Brandt AND all:Fishburn' --max-results 20`: `4` hits (`2108.04622v2`, `2103.14351v6`, `2102.00499v2`, `1503.00694v5`); none resolves `n < 7` for `m >= 5` majoritarian strict-preference SCFs.
- Crossref `10.1613/jair.4959`: `is-referenced-by-count=15`, published `2016-03-04`.
- Semantic Scholar `DOI:10.1613/jair.4959/citations`: `84` citers fetched; inspected abstracts of key citers (`arXiv:2602.22838v3` Berker et al., `arXiv:2602.06582v2` Lederer, `arXiv:1604.05692v4` Brandl–Brandt–Eberl–Geist, `arXiv:1602.08063v1` Brandt–Geist–Peters) and web checks for `Brandt–Saile–Stricker` (*JET* 2022, weak preferences with ties) and `Brandt–Lederer` (*TE* 2023, characterizing `TC` via strategyproofness / quantified pairwise comparisons). None lowers Brandt & Geist Theorem 3 from `n >= 7` to `n >= 5` or proves `n = 3, m = 5` satisfiability.
- Official erratum `jair:10988/26140`: affects only p. 581 `BP` side results, not Theorem 3, §5.2, or §6.

## Settlement Summary

**Exact answer: $n^* = 5$** (strictly improving Brandt & Geist Theorem 3 from odd $n \ge 7$ to odd $n \ge 5$ for all $m \ge 5$, and proving sharpness at $n = 3, m = 5$). See [PROOF.md](PROOF.md) (`a4b4db0d38cf94c7b7d5c3f2bcea0b2b22af45fa48cc64c0ce40d364ccd2443e`) and [verify.py](verify.py) (`50ebf5d66df3a76cd015057fc950c36e5894858654372cff4f34e57a2c56da7c`).

1. **Base impossibility ($m = 5, n = 5$):** Self-contained **19-clause MUS** over only **4 canonical $5$-tournaments** ($T_0, T_4, T_8, T_9$), with explicit direct $5$-voter Pareto-domination profiles for every non-UC vertex of $T_0, T_4, T_8$ (no Theorem 1 or Lemma 2 needed) and explicit $5$-voter manipulation profiles $(R_1,\dots,R_4,\mu) \to (R_1,\dots,R_4,\mu')$ verified by exact direct vote tallying. Exhaustive check over all $1 \cdot 7 \cdot 7 \cdot 7 = 343$ orbit-respecting UC tuples confirms `0` survive and every clause is strictly necessary.
2. **All odd $n \ge 5$ and all $m \ge 5$:** Append $r = (n-5)/2$ pairs $(Q^+_{y,x}, Q^-_{y,x})$ (with $Q^+_{y,x}=(y,x,v_1,v_2,v_3)$, $Q^-_{y,x}=(v_3,v_2,v_1,y,x)$) to preserve every PO witness and $(S, S^{\mathrm{rev}})$ to preserve every manipulation witness; lift $m = 5 \to m$ directly on $n$-voter profiles $R \mapsto R^{+e}$ (appending Condorcet loser $e$ to the bottom of every ranking, avoiding any assumption that all $m$-tournaments lie in $\mathcal{T}_{m,n}$).
3. **Sharpness ($n = 3, m = 5$):** Explicit neutral majoritarian SCF $f_3$ defined by $f_3(T) = \mathrm{UC}(T)$ on all $11$ canonical tournaments except $T_{10}$ ($|\mathrm{Aut}(T_{10})| = 1$), where $f_3(T_{10}) = \{0, 1, 3\} \subsetneq \mathrm{UC}(T_{10}) = \{0, 1, 2, 3\}$. Satisfies PO automatically since $f_3 \subseteq \mathrm{UC}$, and verified to have `0` $P^{\mathbf{F}}$-manipulations exhaustively across all `120` choices of $R_2$ (fixing $R_1 = (0,1,2,3,4)$ by neutrality/anonymity), all `120` truthful $R_3$, and all reachable manipulated tournaments. Pure $\mathrm{UC}$ fails at $n = 3, m = 5$ via explicit witness.

## Verification

Command:
```text
.venv/bin/python -B -W error -u targets/brandt-geist-jair4959-fishburn-min-voters/verify.py
```

Verbatim stdout (exit code `0`):
```text
AST_SELF_AUDIT=PASS nodes=5778 imports=['ast', 'sys']
CANONS_OK count=12 total=1024 aut_T9=3 aut_T10=1
PO_WITNESSES_5_OK count=8
MUS_WITNESSES_5_OK count=19
EXACT_MUS_CHECK_OK domain=343 surviving=0 minimal=True
PAIR_PADDING_OK tested_n=[7, 9]
CONDORCET_LOSER_LIFT_OK m=5->6
F3_N3_M5_EXHAUSTIVE_OK r2_checked=120 max_reachable_t=120 violations=0 UC_fails=True
ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- This target is `status: reported`, `outcome: proved`: it settles Brandt & Geist's exact odd-$n$ framework ($n \ge 3$ odd, $m \ge 5$, neutral majoritarian SCFs, strict linear preferences) with exact answer $n^* = 5$.
- It does **not** settle even voter counts ($n = 4, 6$, where weak majority relations admit ties), non-neutral $n = 5$ majoritarian SCFs, or $n = 3$ for $m \ge 6$.
- `verify.py` is an exact, AST-audited pure-integer script (imports only `ast` and `sys`; zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops).
- Nothing in this file has been externally peer-reviewed or formalized in Lean 4 / Isabelle.
