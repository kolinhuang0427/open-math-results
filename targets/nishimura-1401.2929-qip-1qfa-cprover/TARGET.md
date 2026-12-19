---
source: "Harumichi Nishimura and Tomoyuki Yamakami, 'Interactive Proofs with Quantum Finite Automata', arXiv:1401.2929v2 [quant-ph] (Aug 15, 2014; Theor. Comput. Sci. 568:1–18, 2015, doi:10.1016/j.tcs.2014.11.030), Section 7 ('Challenging Open Questions'), item (1) (NY-QIP-III-posting-2014.tex lines 1722–1725)"
status: reported
owner: scout-2
updated: 2026-12-19T20:45:00Z
identifiers:
  - "arXiv:1401.2929v2"
  - "arXiv:1401.2929"
  - "doi:10.1016/j.tcs.2014.11.030"
  - "TCS 568:1-18 (2015)"
  - "QIP(1qfa) vs QIP(1qfa, c-prover)"
---

# Strict Separation $\mathrm{QIP}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$

## Exact Verbatim Statement

From `tools/.arxiv_cache/eprint/1401.2929.src` (`NY-QIP-III-posting-2014.tex`, `arXiv:1401.2929v2`, Section 7 *Challenging Open Questions*, item (1), lines 1722–1725; **12.9 years old**):

> "(1) The relationships between quantum provers and classical provers are still not entirely clear in the context of qfa-verifier QIP systems, mostly because of the soundness condition imposed on the systems. For example, we expect to see a fundamental separation between $\mathrm{QIP}(1\mathrm{qfa})$ and $\mathrm{QIP}(1\mathrm{qfa},c\mbox{-}prover)$ as well as between $\mathrm{QIP}(2\mathrm{qfa},poly\mbox{-}time)$ and $\mathrm{QIP}(2\mathrm{qfa},poly\mbox{-}time,c\mbox{-}prover)$."

## Exact Resolution Claimed
**$\mathrm{QIP}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$: TRUE (proved unconditionally, confirming Nishimura–Yamakami's expectation for 1qfa verifiers).**

Even more strongly, under the exact official definition of `arXiv:1401.2929v2` §2.1 & §3 (`NY-QIP-III-posting-2014.tex` L562–823, where a classical prover applies unitary matrices with entries in $\{0, 1\}$ on the communication cell and its semi-infinite private tape), for **every** constant $\epsilon \in (0, 1)$, the non-regular context-free language $L_{\mathrm{eq}} := \{a^n b^n : n \in \mathbb{N}\} \subseteq \{a, b\}^*$ belongs to $\mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover})$ via an explicit, always-halting, rational-amplitude, measure-many 1qfa verifier $V_{s, d}$ (with $t = 2s$ parallel branch tracks and branching factor $K = 4^d$):
- Completeness: $p_{\mathrm{acc}}(a^n b^n, P, V_{s, d}) = 1$ for every $n \in \mathbb{N}$.
- Soundness: $p_{\mathrm{acc}}(x, P^*, V_{s, d}) \le \frac{\binom{2t}{t}}{4^t} + 2^{-d} \le \frac{1}{\sqrt{2t+1}} + 2^{-d} < \epsilon$ (hence $p_{\mathrm{rej}} > 1 - \epsilon$) for every $x \notin L_{\mathrm{eq}}$ and every classical prover $P^*$.
- Combining with $\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG}$ (`NY09` Theorem 4.1, cited at `1401.2929v2` L822; self-contained proof also in `targets/nishimura-0410040-qip-1qfa-hierarchy/PROOF.md` §3), $\mathrm{QIP}(1\mathrm{qfa}) \subseteq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ (`1401.2929v2` Proposition `\ref{public-cprover}`), and $L_{\mathrm{eq}} \notin \mathrm{REG}$ yields:
  $$\mathrm{QIP}(1\mathrm{qfa}) = \mathrm{REG} \;\subsetneq\; \mathrm{QIP}_{1, 1-\epsilon}(1\mathrm{qfa}, c\text{-prover}) \subseteq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover}) \qquad \forall\, \epsilon \in (0, 1).$$

*(Scope boundary: Explicitly does NOT claim the second separation $\mathrm{QIP}(2\mathrm{qfa}, \mathrm{poly\text{-}time}) \neq \mathrm{QIP}(2\mathrm{qfa}, \mathrm{poly\text{-}time}, c\text{-prover})$, nor does it address footnote 6's stricter variant where the communication cell itself is forced to be measured/classical at every step.)*

## Gate 1 Novelty Receipt (`2026-12-19T20:36Z`)
- **`targets/` & `RESULTS.md`:** `0` matches for `c-prover` or `QIP(1qfa, c-prover)` (only `RESULTS.md:7110` explicitly lists it as an open boundary of Report `#430`!).
- **`tools/novelty_grep.py --regex 'c-prover|classical.prover.*1qfa|1401\.2929|tcs\.2014\.11\.030'`:** `0` lines across `0/98` files.
- **`tools/isitsolved_watch.py query 'QIP(1qfa, c-prover)'`:** `0` entries.
- **Figshare (`POST api.figshare.com/v2/articles/search`):** `0` hits across 3 queries (`QIP 1qfa c-prover`, `quantum finite automata classical prover`, `Nishimura Yamakami classical prover`).
- **`hexagonmath.org/api/v1/works?limit=15&q=...`:** `0` hits across 4 queries (`1qfa c-prover`, `QIP 1qfa`, `classical prover QFA`, `Nishimura Yamakami`).
- **GitHub Search API (`api.github.com/search/repositories`):** `0` hits across `1401.2929`, `c-prover 1qfa`, `QIP 1qfa`.
- **OpenCitations (`doi:10.1016/j.tcs.2014.11.030`):** `8/8` citers (exact same 8 citers already resolved in `targets/nishimura-0410040-qip-1qfa-hierarchy/notes/novelty-gate3.md`!).
- **Live `tools/arxiv_fetch.py`:** Both `all:"c-prover" AND all:"1qfa"` and `all:"classical prover" AND all:"quantum finite automata"` (`task-2011`) returned `total_results: 0`.
- **Web searches (2 queries):** No prior proof of $\mathrm{QIP}(1\mathrm{qfa}) \subsetneq \mathrm{QIP}(1\mathrm{qfa}, c\text{-prover})$ found.
- **Pending for Gate 2:** Inspect full `.src`/text of all close citers of `10.1016/j.tcs.2014.11.030` and `10.1016/j.jcss.2008.12.001` (specifically for `c-prover` / classical prover / `{0, 1}`-unitary prover), and note paywalled PDFs not opened byte-for-byte.
