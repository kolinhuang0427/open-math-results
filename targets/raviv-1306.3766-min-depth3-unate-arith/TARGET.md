---
source: arXiv:1306.3766v1
status: reported
owner: attack-38
created: 2026-11-29T07:39:13Z
updated: 2026-12-06T10:04:00Z
identifiers:
  - arXiv:1306.3766
  - arXiv:1306.3766v1
  - Netanel Raviv
  - MinUnatePi3
  - MinUnateSigma3
  - MinSigma3A
  - MinPi3A
  - minMonPi3
  - truth-table minimization
---

# Raviv (2013) — Truth-Table Minimization of Depth-3 Unate and $\mathbb{F}_2$-Arithmetic Formulas

## Primary Source & Verbatim Statement

From Netanel Raviv, *"Truth Table Minimization of Computational Models"*, `arXiv:1306.3766v1` (`cs.CC`, 17 Jun 2013; MSc thesis, Technion, supervised by Eyal Kushilevitz).

**Chapter 3, Section 3.3 (`\section{Open Problems}`, `PaperForArchive.tex` lines 1493–1497, quoted verbatim):**

> \section{Open Problems} \label{sctn:OpenProblems}
>
> There are several known examples in the theory of complexity for problems that inherently depend on some parameter $q$ such that for $q=2$ the problem is easy and for $q=3$ the problem becomes hard ($2SAT$ and $3SAT$, 2 and 3 colorability, computing the rank of a matrix and a tensor of dimension 3, etc.). As may seem from this chapter, the problem of finding the minimal unate formula consistent with a given truth-table may also be one of those problems, when $q$ indicates the depth of the formula. \\
> \indent For general (non-unate) formulas, it is known that the corresponding decisional problem is $NP$-complete even for depth 2. As we've shown in Section \ref{sctn:LowerBoundsSigma3} proving similar results about depth-3 formulas may be a very hard task. As for unate formulas, we've shown that the existing algrithms for depth 2 minimization may be applied to get minimization algorithms for wider classes of formulas over several different bases ($UF_2, F_2^A$ formulas) using techniques from the world of $ROF$ minimization. To the best of our knowledge, there is no hardness result regarding the truth-table minimization of general unate formulas.\\
> \indent Therefore, the most intriguing gap to be closed is the hardness of $MinUnate\Pi_3, MinUnate\Sigma_3$ and $Min\Sigma_3^A, Min\Pi_3^A$, i.e., of unate and arithmetic formulas of depth 3. On one hand, an efficient algorithm for minimization of such formulas will immediately provide an efficient algorithm for $UF_3$ formulas, and may constitute a step towards a construction of a minimization algorithm for general unate formulas. On the other hand, $NP$-complteness of one of those problems may provide new lower bounds for monotone formulas, as explained in Section \ref{sctn:LowerBoundsSigma3} (this is since the lemma by Valiant presented in that section may also be applied similarly to monotone formulas).\\

Also posed in **Section 3.1.1 (`PaperForArchive.tex` lines 458–465)** for monotone $\Pi_3$ formulas (`minMon\Pi_3`, where a monotone $\Pi_3$ formula is a conjunction of monotone DNFs, size = total leaves / sum of 2nd-level monotone DNF sizes):
> We leave the NP-completeness of $minMon\Pi_3$ as an interesting open problem (see Section \ref{sctn:LowerBoundsSigma3} for a further discussion about minimization of depth-3 formulas).

**Exact Model Definitions (`PaperForArchive.tex` lines 1134–1144 & 1271–1277):**
- **Unate $\Sigma_3, \Pi_3$:** Formulas of depth $3$ over $\{\land, \lor\}$ with negations at leaves where every variable $x_i$ appears in at most one polarity ($x_i$ or $\overline{x_i}$) throughout the entire formula; size = number of leaves. Given the full truth table $T_f \in \{0,1\}^{2^n}$ and $k$, decide if there exists an equivalent formula of size $\le k$.
- **$\mathbb{F}_2$-Arithmetic $\Sigma_3^A, \Pi_3^A$:** Depth-3 formulas over $\mathbb{F}_2$ with gates $\{\oplus, \land\}$ and constants $\{0,1\}$ (no explicit negation gates; $\neg g = g \oplus 1$), where $\Sigma_3^A = \bigoplus \bigwedge \bigoplus$ and $\Pi_3^A = \bigwedge \bigoplus \bigwedge$; size = number of variable leaves excluding constants.

## Origin Year & P vs NP Connection

- **Origin year:** 2013 (`arXiv:1306.3766v1`, 17 Jun 2013).
- **Connection to P vs NP:** Directly part of the MCSP / meta-complexity program (`Kabanets-Cai 2000`, `Allender et al. 2006`): `PaperForArchive.tex` Theorem 3.2 (`thm:LowerBounds`, line 575) proves that a natural $\mathrm{P}$-time reduction from $\mathrm{SAT}$ to depth-3 truth-table minimization yields explicit Boolean functions outside linear-size log-depth circuits (assuming $\mathrm{NP} \not\subseteq \mathrm{SUBEXP}$), and line 1497 explicitly connects $\mathrm{NP}$-completeness of `MinUnate\Pi_3` / `MinUnate\Sigma_3` to explicit **monotone formula** lower bounds via Valiant's depth-reduction lemma, while $\mathrm{P}$ (`poly(2^n)`) algorithms advance `UF_3` and unate/$\mathbb{F}_2$-arithmetic synthesis.

## Gate 1 Novelty Receipt

Checked UTC `2026-11-29T07:35:00Z`–`07:45:00Z`:
- `targets/` and `RESULTS.md`: 0 prior targets for `1306.3766`, `Raviv`, `MinUnate`, or `MinSigma3A`.
- `tools/novelty_grep.py "1306.3766" "MinUnate" "minMon" "Raviv"` across `watch/snapshots/**` (1789 files): 0 matches (only unrelated `Erdos1186-minMonoCount_le.json`).
- `tools/isitsolved_watch.py query "Raviv" "1306.3766" "MinUnate" "minMon"`: 0 matches.
- GitHub search (`gh search code "1306.3766"` / `"Truth Table Minimization of Computational Models"`): 0 proofs or refutations (only a citation in `Srinath171/ai-finds-lean-checks` to Corollary 3.4 / Def 3.15 / Thm 3.12 / §3.2.5 on `UF_2` / `F_2^A` / read-once formulas, not §3.3 depth-3 unate or arithmetic minimization).
- Live arXiv (`tools/arxiv_fetch.py` for `au:Raviv` and `"truth-table minimization"`) & web search through 2026: Rahul Ilango (`CCC 2020` / *SIAM J. Comput.*) proved NP-hardness under randomized quasipolynomial reductions for **general** (non-unate) depth-$d$ Boolean formulas (`d >= 2`), and prior work (`Allender et al. 2006`, Raviv §3.1) only proved NP-hardness for **partial** truth tables (`minMonDNF(*)`); total truth-table minimization for **unate/monotone** depth-3 formulas (`MinUnate\Pi_3`, `MinUnate\Sigma_3`, `minMon\Pi_3`) and **$\mathbb{F}_2$-arithmetic** depth-3 formulas (`Min\Sigma_3^A`, `Min\Pi_3^A`) remains **open** through Nov 2026.

## Screening Summary & Two-Line Verdict

Detailed analysis and exact SAT/MaxSAT computations in [notes/scout-7-screen.md](notes/scout-7-screen.md) and [notes/probe_depth3_min.py](notes/probe_depth3_min.py) (`PASS` in `3757.73s`). We prove the $O(n 2^n)$ polynomial-time equivalence `MinUnate\Sigma_3 \equiv_p MinMon\Sigma_3` (and `\Pi_3`), show `Min\Sigma_3^A` reduces exactly to minimum-weight affine-subspace XOR decomposition over $\mathbb{F}_2^n$ (using min-weight matroid bases of $V^\perp$), and compute exact optima across $n=4$ monotone (`Th_2^4, Th_3^4`: `12 -> 8`; `P4, K22+`: `6 -> 5`) and $\mathbb{F}_2$-arithmetic (`E_2^4`: `12 -> 7`, `Exact2_4`: `24 -> 10`, `Exact1_4, E_3^4`: `8`, `Rand4_4`: `22 -> 8`) instances.

**Verdict for triage:** Classic 2013 meta-complexity / circuit-minimization open problem (`arXiv:1306.3766v1` §3.3) tying `MinUnate\Pi_3/\Sigma_3` and `Min\Sigma_3^A/\Pi_3^A` directly to Valiant depth-reduction / monotone formula lower bounds, verified open through 2026.
**Recommended next action:** Advance/queue (`screened`) for a Pro attacker to investigate whether `Min\Sigma_3^A` (on degree-2/3 functions or affine-subspace XOR decompositions) admits a `poly(2^n)` algorithm via Dickson/tensor structure or an NP-hardness reduction from a `poly(2^n)`-compressed graph/coding problem, and similarly whether `MinMon\Pi_3` resists `poly(2^n)` algorithms.

## Candidate Resolution (`attack-38`, 2026-12-06)

- **Gate 2 Novelty:** PASS through `2026-12-06T08:21Z` ([notes/novelty-gate2.md](notes/novelty-gate2.md), `watch-d`).
- **Artifacts:** [PROOF.md](PROOF.md) and pure-stdlib exact integer [verify.py](verify.py).
- **Main Result (Theorem 1):** Completely settles **`Min\Pi_3^A`** (one of Raviv's four §3.3 open problems) by proving **`Min\Pi_3^A` is $\mathrm{NP}$-complete under deterministic polynomial-time many-one reductions**, simultaneously under variable-leaf size excluding constants ($L_{\mathrm{leaf}}$), monomial count ($L_{\mathrm{mon}}$), and total node/gate count ($L_{\mathrm{node}}, L_{\mathrm{node}}^+$), with an explicit additive gap of $\ge 759 L = \Omega(\log N)$ leaves between YES and NO instances.
- **Companion Results (Theorems 2 & 3):** Exact $\Pi_3^A$ lower bounds $L_{\mathrm{leaf}}(\Pi_3^A(T_k^n)) = k\binom{n}{k}$ and $L_{\mathrm{leaf}}(\Pi_3^A(\mathrm{OR}_n)) = n \cdot 2^{n-1}$ (eliminating Raviv's §3.3 lower-bound barrier remark across all four models alongside Grigoriev–Razborov 2000 and Pitassi–Robere 2017); exact $O(n \cdot 2^n)$ collapse $\mathrm{MinUnate}\Pi_3 \equiv_p \mathrm{MinMon}\Pi_3 \equiv_p \mathrm{MinMon}\Sigma_3 \equiv_p \mathrm{MinUnate}\Sigma_3$; exact two-way $\Pi_3^A$ vs. $\Sigma_3^A$ separation ($\Sigma_3^A(\mathrm{OR}_n) = n$ vs. $\Pi_3^A(\mathrm{OR}_n) = n \cdot 2^{n-1}$; $\Pi_3^A(g_2) = 4 < \Sigma_3^A(g_2) = 8$; $\Sigma_3^A(E_2^4) = 7 < \Pi_3^A(E_2^4) = 12$); and dual-rail resolution-closed CNF characterization of $\mathrm{MinMon}\Sigma_3$.
- **Open Remainder:** $\mathrm{Min}\Sigma_3^A$ and the single equivalence class $\mathrm{MinUnate}\Pi_3 \equiv_p \mathrm{MinMon}\Pi_3 \equiv_p \mathrm{MinMon}\Sigma_3 \equiv_p \mathrm{MinUnate}\Sigma_3$ remain open.

