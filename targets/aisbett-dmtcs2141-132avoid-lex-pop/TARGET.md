# Aisbett (2015) — Lexicographic Spine-Structure Order and Popularity of 132-Avoiding Patterns

- **Status:** reported
- **Reported (UTC):** 2026-12-29T04:22:27Z
- **Outcome:** disproved
- **Age:** `11.03y` (`VoR` 2015-12-15; `arXiv:1305.5128v1` 2013-05-22, `13.60y`; received 2013-06-09, `13.55y`; `arXiv:1305.5128v3` 2014-01-08, `12.97y`)
- **Source:** Natalie Aisbett, *"A relation on 132-avoiding permutation patterns"*, *Discrete Mathematics & Theoretical Computer Science* (*DMTCS*) **17**(2):285–302 (Combinatorics section; published 2015-12-15; received 2013-06-09; revised 2014-01-14, 2014-02-16, 2015-03-24, 2015-05-15; accepted 2015-11-12; Episciences landing `dateModified`: 2026-11-20), §5, p. 300 (PDF p. 16); preprint `arXiv:1305.5128v3` (2014-01-08; `v1` 2013-05-22, `v2` 2013-06-08), **Question 4.3** (with `≤_{RL}`, *"reverse lexicographic ordering"*).
- **Owner:** scout-1
- **Updated:** 2026-12-27T18:57:41Z
- **Identifiers:** `doi:10.46298/dmtcs.2141`, `dmtcs:2141`, `hal-01349056v1`, `arXiv:1305.5128v3`, `ISSN 1365-8050`

> **Disclaimer:** The disproof and exact closed-form proof in `COUNTEREXAMPLE.md` are **not externally peer-reviewed** and **not formalized in Lean 4**. The accompanying pure-integer script `verify.py` is a **finite sanity check only**, not a proof of the universal statements (Theorem 1 and Corollary 2).

## Source Verification & Metadata

- **VoR PDF:** `https://dmtcs.episciences.org/2141/pdf` (`18` pp. == printed pp. `285–302`, `307,548` B, `39,369` UTF-8 text B, `37,271` chars, SHA-256 `b552a8307c0c6e0841e4bafbf24767a7367f0b8da98c685d04c5127b3fdfc7d6`).
- **Preprint PDF:** `arXiv:1305.5128v3` (2014-01-08, `15` pp., `185,328` B, SHA-256 `274e373655675c4fe5bf5bdbd1f4092f4aa9f1f08b4bb138bb3e39c7e3b6dafc`), which labels the same question **Question 4.3** with symbol `≤_{RL}` (*"reverse lexicographic ordering"*).
- **Header/landing discrepancy & license:** PDF p. 1 prints an uninstantiated template string `vol. VOL, 2015, 285–302` and footer `1365–8050 © 2015 Discrete Mathematics and Theoretical Computer Science (DMTCS), Nancy, France`; the Episciences landing gives `vol. 17:2` (Combinatorics), `DC.date = 2015/12/15`, `dateModified = 2026-11-20 11:14:40`, `hal-01349056v1`, and links `https://about.hal.science/hal-authorisation-v1` as `license`.
- **Errata:** `0` errata, corrigenda, or retractions on the Episciences landing.

## Verbatim Problem Statement

From §5, p. 300 (PDF p. 16):

> For all $n$, define the partial order $\le_L$, called the lexicographic order, on the set of partitions of $n$, as follows. For any partitions $\langle a_1, \dots, a_s \rangle$ and $\langle b_1, \dots, b_t \rangle$, where the parts are listed in descending order, we have $\langle a_1, \dots, a_s \rangle \ge_L \langle b_1, \dots, b_t \rangle$ if there exists $j \in [s]$ such that $a_1 = b_1, a_2 = b_2, \dots, a_{j-1} = b_{j-1}$ and $a_j > b_j$. Note that if $\langle a_1, \dots, a_s \rangle \ge_R \langle b_1, \dots, b_t \rangle$ then it follows that $\langle a_1, \dots, a_s \rangle \ge_L \langle b_1, \dots, b_t \rangle$.
>
> **Question 5.3.** Let $\tau$ and $\mu$ be permutations in $S_k(132)$. Is it true that if $S(T(\tau)) \le_L S(T(\mu))$, then for all $n \ge k$ we have $A_n(\tau) \le A_n(\mu)$? If this is true, do we have equality only when $n = k$?

*(Definitions from §2 pp. 286–287 and §4 p. 294: $A_n(\tau) := \sum_{\sigma \in S_n(132)} f(\sigma, \tau)$ counts total occurrences of $\tau$ in all $132$-avoiding permutations of length $n$, with $A_n(\emptyset) = |S_n(132)| = C_n$; $T(\tau)$ is the unique $k$-vertex binary plane tree with pre-order labels $k, k-1, \dots, 1$ and in-order readout $\tau$; $S(T(\tau))$ lists in descending order the sizes of connected components after deleting all left-child edges.)*

## Summary of Complete Disproof (`COUNTEREXAMPLE.md`)

**Both parts of Question 5.3 are false**, using strictly unequal partitions $S(T(\tau)) <_L S(T(\mu))$ (so the omitted reflexive clause in Aisbett's phrasing of $\ge_L$ is irrelevant) and under the exact universal quantifier *"for all $n \ge k$"*:

1. **Minimal-length counterexamples at $k = 6$ ($n = 7$ and $n = 8$):**
   - Take $\tau = 543621$ ($S(T(\tau)) = \langle 3, 3 \rangle$) and $\mu = 456321$ ($S(T(\mu)) = \langle 4, 1, 1 \rangle$): $\langle 3, 3 \rangle <_L \langle 4, 1, 1 \rangle$.
   - At $n = 7$: $A_7(\tau) = A_7(\mu) = 25$ (disproves Part 2: equality for $n > k$).
   - At $n = 8$: $A_8(\tau) = 360 > 357 = A_8(\mu)$ (disproves Part 1).
   - Second $k = 6$ pair: $\tau' = 435261$ ($\langle 2, 2, 2 \rangle <_L \langle 3, 1, 1, 1 \rangle$, $\mu' = 345621$) gives $A_7 = 22 = 22$ and $A_8 = 284 > 283$.
2. **Exact closed form for $A_{k+1}(\tau)$ (proved by strong induction on $k$):** For every $k \ge 0$ and every $\tau \in S_k(132)$ with $S(T(\tau)) = \langle a_1, \dots, a_s \rangle$,
   $$A_{k+1}(\tau) = 1 + 2k + \sum_{i=1}^s \binom{a_i + 1}{2} = \frac{1}{2}\!\left(\sum_{i=1}^s a_i^2 + 5k + 2\right).$$
3. **Infinite family already at $n = k + 1$ for every $k \ge 8$:** For even $k = 2r$ ($r \ge 4$), $\langle r, r \rangle <_L \langle r+1, 2, 1^{r-3} \rangle$ yields $2(A_{k+1}(\tau) - A_{k+1}(\mu)) = r^2 - 3r - 2 \ge 2$ (smallest explicit example: $k = 8, n = 9$, $\tau = 76548321$ vs. $\mu = 67584321$, $A_9 = 37 > 36$). For odd $k = 2r + 1$ ($r \ge 4$), appending $1$ to both gives the same positive gap. For $k \le 5$, $\sum a_i^2$ strictly decreases in descending lex order, so $k = 6$ is sharp for ties/failures at $n = k + 1$.
4. **Non-claims:** For $k = 6$, DP evaluations at $n = 9..14$ also give $A_n(\tau) > A_n(\mu)$, and no universal claim for all $n \ge 8$ is made without proof; nor do we classify all popularity inequalities across all $n \ge k$.

## Novelty & Literature Audit Summary

- **Citation graphs & registries:** `OpenCitations v2` returned `0` citers for both `doi:10.46298/dmtcs.2141` and `doi:10.37236/3675` (Chua–Sankar 2014). `Semantic Scholar` (`DOI:10.46298/dmtcs.2141`) returned `2` entries: Chua & Sankar (2014), *E-JC* **21**(1) `#P1.59` (already VoR Ref. `[3]`, preceding the 2015 VoR), and `arXiv:2007.09816v1` (a BFS energy paper; spurious citation edge, full-text scanned with `0` hits for `aisbett`, `132-avoid`, `popularity`, `dmtcs`). `HAL`: `1` (self `hal-01349056v1`); `DataCite`: `1` (self `10.48550/arxiv.1305.5128`); `Figshare`: `15` unrelated; `GitHub` repo search: `13` unrelated; `lefttosolve.com`: `0`; `hexagonmath.org` (`6/6` sitemaps): `0` relevant; local dedup across target entries and results log: `0` same-paper siblings (`0/963` for `aisbett`, `2/963` unrelated for `132-avoiding`).
- **Web literature search (`33` queries covering both `Question 5.3`/`≤_L` and preprint `Question 4.3`/`≤_{RL}`):** `0` prior resolutions of Question 5.3, `0` hits for the $A_{k+1}$ closed form, and `0` hits for the counterexample pairs (`543621`/`456321`, `435261`/`345621`, `76548321`/`67584321`).
- **Disclosed unretrieved residuals:** Chua & Sankar (2014) *E-JC* **21**(1) `#P1.59` (precedes the 2015 VoR; already VoR Ref. `[3]`) and Rudolph (2013) *E-JC* **20**(1) `#P8` (precedes the 2015 VoR; already VoR Ref. `[6]`) were not directly downloaded as PDFs; several citation/repository endpoints were unavailable or skipped during lookup.

## Exact Finite Verification (`verify.py`)

- **Script:** `verify.py` (`407` L, `14,084` B, SHA-256 `9e913aa40885907634f01dbab1353f0f9b549c9758387a18033b8f921f860e1b`).
- **Static keyword hits (`KW_HITS`, exact word-boundary scan):** `eval:1, exec:1, compile:1, float:3, complex:3, pow:1, divmod:1, round:1, abs:1, __import__:1, input:1, globals:1, locals:1, vars:1, __subclasses__:1, __globals__:1, __builtins__:1, __code__:1, open:3` — all inside the AST self-audit denylist, docstrings, or comments except the single `open(path, "r", ...)` reading `sys.argv[0]`.
- **Command & runtime:** `.venv/bin/python -B -W error -u targets/aisbett-dmtcs2141-132avoid-lex-pop/verify.py` (exit `0`, `real 0.09s`, `user 0.09s`, `sys 0.00s`).
- **Verbatim stdout:**
  ```text
  AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=['Add'] unops=['Not', 'USub'] fconsts=0 cconsts=0 open_calls=1 bad_names=0 bad_attrs=0 nodes=3513
  DMTCS2141_PUSH_OK all_perms_k1_6=196 parts_k1_10=138 k6_n7_eq=(25,25),(22,22) k6_n8_rev=(360,357),(284,283) k8_n9_rev=(37,36) inf_family_r=4..12 ALL_CHECKS_PASSED
  ```
