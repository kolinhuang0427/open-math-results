---
title: "Exact Characterization and Algorithm for Computing the Minimal Two-Sided Distinguishability Set F_min(L)"
source: "arXiv:1407.0160v3 (DLjournal.tex L1678-1680) / Fund. Inform. 148(3-4):243-266, 2016 (doi:10.3233/FI-2016-1434)"
status: reported
reported_utc: 2026-12-29T11:16:00Z
owner: scout-3
updated: 2026-12-29T11:16:00Z
identifiers:
  - "arXiv:1407.0160v3"
  - "doi:10.3233/FI-2016-1434"
  - "OA:W2562683041"
---

# Câmpeanu–Moreira–Reis (2014/2016): Computing $\underline{\mathsf{F}}(L)$

## Primary Statement (Verbatim)

From Cezar Câmpeanu, Nelma Moreira, and Rogério Reis, *Distinguishability Operations and Closures on Regular Languages*, `arXiv:1407.0160v3` (Dec. 10, 2014; journal version *Distinguishability Operations and Closures*, *Fundamenta Informaticae* **148**(3–4):243–266, 2016, `doi:10.3233/FI-2016-1434`), §*Two-sided Distinguishability* (`DLjournal.tex`, lines 1678–1680):

> In this case, we can also define $\underline{\mathsf{F}}(L)=\{\underline{\mathsf{F}}_{x,y}(L) \mid x\not\approxeq_L y\}$, where $\underline{\mathsf{F}}_{x,y}(L) = \min\{w\mid w\in \mathsf{F}_L(x,y)\}$. Although it is easy to see that $\underline{\mathsf{F}}(L)$ enjoy similar properties of $\underline{\mathsf{D}}(L)$ and $\underline{\mathsf{E}}(L)$, we leave open how to compute this set.

*(Notation from `DLjournal.tex` L1560–1566: for $x, y, x', y' \in \Sigma^*$, the two-sided quotient is $x^{-1} L y^{-1} = \{w \in \Sigma^* \mid xwy \in L\}$, $(x, y) \approxeq_L (x', y') \iff x^{-1} L y^{-1} = (x')^{-1} L (y')^{-1}$, and $\mathsf{F}_L((x, y), (x', y')) = x^{-1} L y^{-1} \Delta (x')^{-1} L (y')^{-1}$, with $\min$ under the quasi-lexicographical order $\preceq$ induced by a fixed linear order on $\Sigma$. Line 1678 writes $x \not\approxeq_L y$ and $\underline{\mathsf{F}}_{x,y}(L)$ as shorthand for pairs of contexts $(x, y) \not\approxeq_L (x', y')$.)*

## Exact Result

**SOLVED COMPLETELY** (see [`PROOF.md`](PROOF.md) and exact zero-float [`verify.py`](verify.py)):

1. **Theorem 1 (Exact Finite Characterization & Pruned Quasi-Lex Partition-Refinement Algorithm):** Given the minimal complete DFA $\mathcal{A} = (Q, \Sigma, \delta, q_0, F)$ ($|Q| = n$) of any regular language $L \subseteq \Sigma^*$ over a linearly ordered finite alphabet $(\Sigma, \prec)$:
   - Compute the atom/right-quotient family $\mathcal{R} := \{\{q \in Q : \delta(q, y) \in F\} : y \in \Sigma^*\} \subseteq 2^Q$ by BFS from $F$ under $\mathrm{pre}_a(S) = \{q \in Q : \delta(q, a) \in S\}$ ($|\mathcal{R}| = \mathrm{sc}(L^R) \le 2^n$).
   - The distinct two-sided quotients of $L$ are precisely $\{L_{q,S} : (q, S) \in Q \times \mathcal{R}\}$ where $L_{q,S} = \{w \in \Sigma^* : \delta(q, w) \in S\}$ (say $M$ distinct quotients, $1 \le M \le n |\mathcal{R}| \le n 2^n$).
   - Run **infix-pruned quasi-lex partition refinement** on $Q \times \mathcal{R}$ (starting from $\Pi = \{Q \times \mathcal{R}\}$, testing $\varepsilon$, and expanding a word $w$ by $w a$ in $\prec$-order **only** when $w$ strictly refined $\Pi$): it halts with exact output $\underline{\mathsf{F}}(L)$ in time $O\bigl(n |\mathcal{R}| \cdot (1 + |\underline{\mathsf{F}}(L)| \cdot |\Sigma|)\bigr) \subseteq O\bigl(n^2 |\Sigma| \cdot 4^n\bigr)$ (and we also prove exact agreement with the product-graph quasi-lex BFS characterization on $Q \times Q$).
2. **Theorem 2 (Structural Properties & Exact Size/Length Bounds):**
   - $\underline{\mathsf{F}}(L)$ is **infix-closed (factorial)** (Lemma 1).
   - $|\underline{\mathsf{F}}(L)| \le M - 1$ (strictly sharper than $n|\mathcal{R}| - 1$), and every word $w \in \underline{\mathsf{F}}(L)$ has length $|w| \le n^2 - 1$.
   - **Sharp separation from $\underline{\mathsf{D}}(L)$ and $\underline{\mathsf{E}}(L)$:** Unlike $|\underline{\mathsf{D}}(L)| \le n - 1$, $|\underline{\mathsf{F}}(L)|$ is **not** bounded by $n - 1$ (e.g., on Brzozowski's witness $U_n$ we have $|\underline{\mathsf{F}}(U_n)| = 3, 6, 11, 18, 27$ for $n = 2, \dots, 6$, and a binary $4$-state minimal DFA achieves $|\underline{\mathsf{F}}(L)| = 13 > 3$). *(Remark: $|\underline{\mathsf{E}}(U_2)| = 2 = n > n - 1$, correcting the minor off-by-one from omitting $\emptyset$ in `DLjournal.tex` L1554.)*

## Gate 1 Novelty Receipt (`2026-12-22T17:45Z–18:02Z`)

- Duplicate check (`targets/`): `0` hits for `1407.0160`, `campeanu`, `moreira`, `reis`.
- `tools/isitsolved_watch.py query --no-fail`: `"1407.0160"` (`{}`), `"Campeanu"` (`{}`), `"Moreira"` (unrelated `1012.1332` & Green 22), `"Reis"` (unrelated).
- `tools/novelty_grep.py`: `"1407.0160"`, `"dinfmin"`, `"Campeanu"`, `"Moreira"`, `"two-sided distinguishability"` → `0` relevant hits (`9/420` unrelated).
- `OpenCitations v2` (`10.3233/FI-2016-1434`): `8` citers (all 8 checked via S2/OA/`search_web`: `2210.10928` Kuratowski monoids, `10.1007/978-3-031-97274-4_2` binary right-distinguishability, `10.1016/j.tcs.2024.114782` binary distinguishability, `10.1016/j.tcs.2024.114780` transduction difference sets, `10.1007/s00224-023-10160-w` infix inclusion, `10.1016/j.ic.2017.09.003` Holzer–Jakobi complexity of $\mathsf{D}(L)$ decision problems, `10.1016/j.tcs.2026.115889` side and rim state complexity, `CorpusId:253018502` closure-complement-boundary). None address computing $\underline{\mathsf{F}}(L)$.
- `OpenAlex`: `W2562683041` (`10.3233/FI-2016-1434`, *Fund. Inform.* **148**(3–4):243–266, 2016, `cited_by_count=8`).
- `Semantic Scholar`: `DOI:10.3233/FI-2016-1434` (`200`, `7` citers inspected above); `ARXIV:1407.0160` (`429`).
- `DataCite`: `10.48550/arxiv.1407.0160` (self only). `Zenodo`: `0`. `HexagonMath`: `0`. `Palomar CC0 API`: `0`. `Figshare`: unrelated. `HAL`: DNS unreachable. `GitHub`: `1407.0160` `0/0`, `FI-2016-1434` `0`, `"two-sided distinguishability" regular` unrelated. Note: `FAdo` implements `distTS()` for the DFA $\mathsf{F}(L)$, not $\underline{\mathsf{F}}(L)$.
- **Residuals disclosed for Gate 2:** `CrossRef` `429`; `OA filter=cites:` `429` (until `~2026-12-23T04:40Z`); `HAL` DNS error; paywalled VoRs (`10.3233/FI-2016-1434`, `10.1016/j.tcs.2024.114782`, `10.1016/j.tcs.2026.115889`, `10.1007/978-3-031-97274-4_2`, `10.1016/j.ic.2017.09.003`).

## Artifacts

- Proof: [`PROOF.md`](PROOF.md)
- Exact zero-float verifier: [`verify.py`](verify.py)
