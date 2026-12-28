---
slug: savicky-kucera-jair4989-maxdef-model-enum
title: "Parameterized Model Enumeration of CNF Formulas by Maximum Deficiency"
status: reported
outcome: proved
owner: scout-3
updated: "2026-12-28T06:36:29Z"
source: "P. Savický and P. Kučera, Generating Models of a Matched Formula With a Polynomial Delay, Journal of Artificial Intelligence Research 56 (2016), 379-402, Section 8 (p. 400)"
doi: "10.1613/jair.4989"
vor_url: "https://www.jair.org/index.php/jair/article/view/11011"
vor_pdf_url: "https://www.jair.org/index.php/jair/article/download/11011/26171"
vor_pdf_sha256: "8d07872f09305ea86f7d1c629cc49989ad00829f33ec2e383f2c063265b11fc3"
license: "JAIR open-access diamond VoR (PDF p. 1 copyright notice: 2016 AI Access Foundation. All rights reserved.)"
identifiers: ["doi:10.1613/jair.4989", "jair:11011/26171"]
tags: ["enumeration-complexity", "parameterized-complexity", "sat", "matched-formulas", "maximum-deficiency", "polynomial-delay", "diamond-oa"]
---

# Target: Parameterized Model Enumeration of CNF Formulas by Maximum Deficiency

- **Source:** Petr Savický and Petr Kučera, *Generating Models of a Matched Formula With a Polynomial Delay*, *Journal of Artificial Intelligence Research* **56** (2016), 379–402 (submitted `09/15`, published `06/16`; age `10.5` years as of Dec 2026), §1 (pp. 380–381 / PDF pp. 2–3) and §8 (*Conclusion and Directions for Further Research*, p. 400 / PDF p. 22).
- **PDF checked (publisher VoR):** `24` pages (exact match to printed `pp. 379–402`), `237,017` bytes, SHA-256 `8d07872f09305ea86f7d1c629cc49989ad00829f33ec2e383f2c063265b11fc3`, zero errata/corrigenda/retractions/addenda on the publisher landing page.

## Verbatim Problem Statement

**§8 (*Conclusion and Directions for Further Research*), p. 400 (PDF p. 22):**
> "An interesting question is whether our approach could be used with the parameterized satisfiability algorithm based on maximum deficiency (see Szeider, 2003) in order to get a parameterized algorithm for generating the models of a general formula."

## Context & Exact Definitions (§1, pp. 380–381)

- For a CNF formula $\phi$, its bipartite incidence graph $I(\phi)$ connects each variable $x$ to each clause $C$ containing $x$ or $\neg x$.
- The **maximum deficiency** $\delta^*(\phi)$ is the number of clauses left unmatched in a maximum matching of $I(\phi)$. A formula $\phi$ is **matched** iff $\delta^*(\phi) = 0$ (always satisfiable; `#SAT` is `#P`-complete).
- Szeider (2003) decides satisfiability of general CNFs in FPT time $O(2^k n^3)$ where $k = \delta^*(\phi)$ (note: `§1` writes `O(2^k n^3)` for SAT).
- Savický and Kučera (2016) prove that all models of a matched formula ($\delta^*(\phi) = 0$) can be generated with **polynomial delay** $O(n^2 \|\phi\|)$, and models of a pure-literal satisfiable formula with delay $O(\|\phi\|)$, whereas generating models of linearly satisfiable formulas with polynomial delay is impossible unless `P = NP`. The question asks for an **FPT-delay** (i.e., delay $f(\delta^*(\phi)) \cdot \mathrm{poly}(\|\phi\|)$) model-enumeration algorithm for general CNF formulas parameterized by maximum deficiency $\delta^*(\phi)$.

## Screening Findings (Exact Finite Verification & Attack Angle)

1. **Exact verification of matched / pure-literal / deficiency-1 formulas:** `verify.py` verifies in pure integer arithmetic (zero floats, zero divisions):
   - A `3`-variable, `3`-clause matched formula with **no pure literals** ($\phi_m = (x_0 \vee \neg x_1) \wedge (x_1 \vee \neg x_2) \wedge (x_2 \vee \neg x_0)$): $\delta^*(\phi_m) = 0$, exactly `2` models `(0,0,0), (1,1,1)`, and both restrictions $x_0 = 0$ and $x_0 = 1$ remain pure-literal satisfiable and matched.
   - A matched formula $(x_0 \vee x_1) \wedge (\neg x_0 \vee x_2) \wedge (\neg x_0 \vee \neg x_1 \vee x_2)$ with `4` models where $x_0 = 1$ simplifies to pure-literal satisfiable.
   - Deficiency-`1` formulas ($\delta^* = 1$): satisfiable ($4$-clause extension with `1` model) and minimal unsatisfiable ($x_0 \wedge \neg x_0$).
2. **Sharp attack angle (check `DelayFPT` directly via Szeider's `O(2^k n^3)` oracle!):**
   - Look at self-reducibility! Given any partial assignment $\alpha$, **can $\delta^*(\phi[\alpha])$ increase above $\delta^*(\phi)$?**
     - Wait: setting a variable $x$ deletes $x$ and removes clauses satisfied by $x$, leaving unsatisfied clauses that lost $x$! So $\delta^*(\phi[x=a])$ can increase by **at most `1`**? NO — if $x$ appeared in $d$ clauses (all unmatched after removing $x$ and matched only by $x$ before), $\delta^*$ can jump arbitrarily, *unless* we branch using **Szeider's reduction** (removing autarkies / expanding unmatched clauses / maintaining the maximum matching!).
     - Even better: check whether **computing a single satisfying assignment** of $\phi[\alpha]$ is **FPT** when $\delta^*(\phi) = k$! Wait: in Szeider (2003), $\delta^*$ is preserved under **removing matched subsets**, NOT arbitrary variable restrictions — check whether fixing a variable in the **non-matched core** (variables belonging to Hall-deficient sets, size $O(k)$? No, minimal unsatisfiable formulas of deficiency $k$ can have arbitrarily many variables, only bounded by expanding variables via `≤ k` branching in Szeider's reduction!). If any restriction increases $\delta^*$ unboundedly, check whether **`DelayFPT` is actually impossible under `W[1] != FPT` / `P != NP`** (e.g. a formula of deficiency `1` where splitting produces an `NP`-hard residual?) **OR** whether Szeider's decomposition into a matched part + bounded-deficiency kernel allows `DelayFPT` via Savický–Kučera's splitting tree on the matched part!

## Gate 1 Novelty Receipt (`2026-12-28T06:09Z–06:17Z`)

- `tools/novelty_grep.py`: `0` relevant hits (unrelated timing/delay/submodel entries only).
- `tools/isitsolved_watch.py query "deficiency"` / `"matched formula"`: `0` relevant hits.
- Live `tools/arxiv_fetch.py query --no-cache`: `0/30/0/0` relevant hits across `all:"maximum deficiency" AND (all:enumeration OR all:models OR all:delay OR all:AllSAT)`, `all:"matched formula" OR all:"matched formulas"`, `all:"deficiency" AND all:"AllSAT"`, and `au:Szeider AND all:deficiency` (plus `all:"maximum deficiency" AND all:"Szeider"` -> `0`).
- **OpenAlex:** `W2497520146` (*JAIR* 2016) `cites: 2` (`2017:1`, `2023:1`), `W2740376606` (*IJCAI* 2017 extended abstract `10.24963/ijcai.2017/721`) `cites: 0`. *(Residual for Gate 2/3: `filter=cites:W2497520146` returned HTTP `429 Rate limit exceeded` twice; verify the `2023` citing paper once OpenAlex lifts.)*
- **Semantic Scholar:** `DOI:10.1613/jair.4989` -> `0` citations; `DOI:10.24963/ijcai.2017/721` -> `1` unrelated 2014 HDR entry.
- **Crossref:** `10.1613/jair.4989` -> `is-referenced-by-count: 0`, `update-to: None`.
- **OpenCitations v2:** `doi:10.1613/jair.4989` -> `0`; `doi:10.24963/ijcai.2017/721` -> `0`.
- **DataCite & Zenodo:** `titles.title:"maximum deficiency"` -> `2` Zenodo records (`10.5281/zenodo.25136261/25136262`, 2026, *balanced autarkies* — unrelated, verified via Zenodo API); `titles.title:"matched formula"` -> `2` unrelated spreadsheet-formula records; Zenodo `"maximum deficiency" enumeration` -> `0` relevant in top 10 (generic sociological noise).
- **Web search (`search_web`):** `0` resolutions of FPT-delay model enumeration parameterized by maximum deficiency (also checked Savický & Kučera 2020/2021/2022 PC/URC papers — unrelated).

## Resolution Summary (`PROOF.md`)

A complete proof answering §8 (p. 400) **affirmatively** is presented in [PROOF.md](PROOF.md) (SHA-256 `4ca50b80ff483e959429da3ca1415e97fbd8c06090d2708109edd688c9ac9665`):

- **Class $\mathcal{U}_k$ (pure-literal-$k$-deficient formulas):** Fix $k \ge 0$, and let $\mathcal{U}_k$ consist of all satisfiable CNF formulas $\phi$ whose unique reduced formula $\psi = \phi[L]$ returned by `FindPLS(φ)` satisfies $\delta^*(\psi) \le k$ (recovering Savický & Kučera's pure literal matched formulas at $k = 0$).
- **Lemmas A–C & Theorem 1 ($k$-critical block dichotomy):** For $\delta^*(\psi) = k$, $k$-critical blocks ($|C_\psi(V)| - |V| = k$) are closed under $\cap, \cup$ (submodularity) and lock in every maximum matching $M$ (all $k$ unmatched clauses lie in $C_\psi(B)$, every $v \in B$ matches into $C_\psi(B)$, and every clause outside $C_\psi(B)$ matches outside $B$). Assigning any variable increases $\delta^*$ by at most $1$, and achieving $k + 1$ yields a $k$-critical block $B \ni x$ avoiding the satisfied literal $p$. Consequently, **every non-empty $\square$-free formula $\psi$ with $\delta^*(\psi) = k$ and no pure literal admits a variable $x$ with $\delta^*(\psi[x = 0]) \le k$ and $\delta^*(\psi[x = 1]) \le k$** (otherwise the reverse linear extension of $B_x \subsetneq B_y$ yields a satisfying pure literal sequence for all of $\psi$, including all $k$ unmatched clauses).
- **Lemma D & Theorem 2 ($\mathsf{DelayFPT}$):** Combining `FindPLS` (Case 1, $O(\|\phi\|)$), unit-clause propagation (Case 2, $\delta^*(\psi[l]) \le \delta^*(\psi)$), and single-BFS augmenting-path testing from restricted matching $M'$ (Case 3, $O(n \|\phi\|)$ with AHU variable-length radix-sort deduplication) with **Szeider's (2003/2004) $O(2^k n^3)$ SAT oracle** for $\delta^* \le k$ gives a deterministic, polynomial-space ($O(n_0^2 + \|\phi_0\|)$) duplicate-free model enumeration algorithm with delay **$O(n_0^2 \|\phi_0\| + 2^k n_0^4) \le O(2^{k_0} n_0^4)$** (where $k = \delta^*(\mathrm{FindPLS}(\phi_0)) \le k_0 = \delta^*(\phi_0)$), reducing to $O(n_0^2 \|\phi_0\|)$ at $k = 0$ (Corollary 6.4).

## Verification Baseline

Command (exit code `0`):
```text
.venv/bin/python -B -W error -u targets/savicky-kucera-jair4989-maxdef-model-enum/verify.py
```

SHA-256:
- `PROOF.md`: `4ca50b80ff483e959429da3ca1415e97fbd8c06090d2708109edd688c9ac9665`
- `verify.py`: `a9a8b88e7b3367290caff5bac833843d341c8e0f6ddd5c9365d626f28feac6ee`

Verbatim stdout:
```text
AST_SELF_AUDIT=PASS nodes=5813 imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['Not', 'USub'] | GADGETS=14/14 RAND=400 CORE=100 BLOCK_CHECKED=289 MAX_K=4 CASES=(c1:411,c2:132,c3lt:19,c3eq:34,bfs:34) | ALL_CHECKS_PASSED
```

## Scope and Non-Claims

- Resolves §8 (p. 400) for unrestricted-order, duplicate-free, polynomial-space FPT-delay enumeration of all models of a general CNF formula parameterized by maximum deficiency $\delta^*(\phi_0)$.
- **External dependency & residual:** Uses Szeider's (2003, *COCOON*, LNCS 2697, pp. 548–558; 2004, *JCSS* **69**(4):656–674, `doi:10.1016/j.jcss.2004.04.009`) $O(2^k n^3)$ SAT algorithm for CNFs of maximum deficiency $\le k$ (cited verbatim in Savický & Kučera 2016, p. 381); Theorem 2 is modular in any $T_{\mathrm{SAT}}(k, n, L)$ oracle. Szeider's full PDF was behind an Elsevier paywall / Durham repository HTML interstitial and was not directly read here.
- Does **not** claim lexicographic/weight-ordered enumeration, optimality of $2^k$ or $n_0^4$, `#SAT` tractability (`#P`-complete already at $k = 0$), or any result for linearly satisfiable formulas.
- `verify.py` uses a brute-force SAT oracle strictly for finite small-instance checking (`14` gadgets + `400` random + `100` core CNFs), is pure-integer and AST-audited (zero floats, complex numbers, division, modulo, exponentiation, shifts, or bitwise ops), and does not prove the general theorem or re-implement Szeider's SAT algorithm.
- Nothing in this file or in [PROOF.md](PROOF.md) has been externally peer-reviewed or formalized in Lean 4.
