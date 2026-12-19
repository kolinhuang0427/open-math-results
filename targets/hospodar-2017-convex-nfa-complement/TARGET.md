---
source: "M. Hospodár, G. Jirásková, and P. Mlynárčik, 'Nondeterministic complexity in subclasses of convex languages', Theoretical Computer Science 787 (2019), 89–110 (doi:10.1016/j.tcs.2018.12.027; prelim. CIAA 2017, LNCS 10329, pp. 138–150), §5 / Conclusion open conjecture (whether nsc(L^c) = 2^n can be met by a factor-convex or subword-convex regular language)"
status: reported
owner: sc-3
updated: 2026-12-14T18:43:00Z
identifiers:
  - doi:10.1016/j.tcs.2018.12.027
  - CIAA 2017
  - TCS 787 (2019)
  - factor-convex
  - subword-convex
  - prefix-convex
  - suffix-convex
  - nondeterministic state complexity
  - complementation
---

# Target: `hospodar-2017-convex-nfa-complement`

## Problem (Verbatim from TCS 787 (2019), p. 20)

> *"Hence, we found the exact complexity of each operation in each of the considered classes, except for complementation on factor- and subword-convex languages, where a lower bound is $2^{n-1} + 1$ and a trivial upper bound is $2^n$. The exact complexity of complementation in these two classes remains open, and **we conjecture that the upper bound $2^n$ cannot be met by any factor-convex language.**"*

*(Note: `n` is the number of states in a single-initial-state NFA $N$ accepting $L$, matching HM19 §2. Every subword-convex language is factor-convex, and every factor-convex language is both prefix-convex and suffix-convex.)*

## Claimed Resolution (`PROOF.md`)

1. **Main Theorem (proves HM19's conjecture for all $n \ge 3$ and all finite alphabets $\Sigma$):**
   For every integer $n \ge 3$ and every finite alphabet $\Sigma$, if $L \subseteq \Sigma^*$ is **both prefix-convex and suffix-convex** (in particular, any **factor-convex** or **subword-convex** language) and is accepted by an $n$-state NFA, then
   $$\mathrm{nsc}(L^c) \le 2^n - 1.$$
   *(The proof is completely self-contained, ~1 page, and needs no case-splitting on $|\Sigma|$: it derives a dichotomy Lemma 1 from $\mathrm{sc}(L^c) = 2^n$ and a Universal Dichotomy Lemma 2 from $\mathrm{sc}((L^c)^R) \ge 2^n - 1$, then rules out reachability of non-empty subsets of $M = Q \setminus (\{s\} \cup F)$ when $|F| \le n - 2$ and of proper non-empty subsets of $F$ in $\mathcal{D}(N^R)$ when $|F| = n - 1$.)*
2. **Boundary case $n = 2$ (tight):** $\mathrm{nsc}(L^c) = 2^2 = 4$ IS attained by the ternary **subword-convex** (hence factor-convex) language $L = c^* a c^* \cup c^+$ over $\{a, b, c\}$ (2-state NFA, explicit 4-pair fooling set for $L^c$).
3. **Improved small-$n$ factor-convex lower bounds (strictly beating HM19's $2^{n-1} + 1$):**
   - $n = 3$, $|\Sigma| = 3$: explicit factor-convex witness with $\mathrm{nsc}(L^c) \ge 6 > 5 = 2^{3-1} + 1$ and $\mathrm{sc}(L^c) = 7 = 2^3 - 1$.
   - $n = 4$, $|\Sigma| = 5$: explicit factor-convex witness with $\mathrm{nsc}(L^c) \ge 10 > 9 = 2^{4-1} + 1$ and $\mathrm{sc}(L^c) = 11$.
4. **Remaining open question (explicitly noted, NOT claimed):** Determining the exact maximum value of $\mathrm{nsc}(L^c)$ for factor-convex and subword-convex languages between $2^{n-1} + 1$ (resp. $6$ at $n=3$, $10$ at $n=4$) and $2^n - 1$ for $n \ge 3$. (Also note: for $n = 3$, `verify.py` additionally proves $\max_{L \text{ prefix+suffix-convex}} |\{S : S \text{ reachable}, S^c \text{ co-reachable}\}| = 6$.)

## Gate 1 Freshness Log (`2026-12-14T18:03Z`)

- Local repo & `watch/snapshots/`: 0 matching targets (`targets/*convex*` are `brzozowski-*` and `vcdimconvex-*`).
- `tools/isitsolved_watch.py`: `factor-convex` (0 relevant claims), `subword-convex` (0 hits).
- OpenCitations `doi:10.1016/j.tcs.2018.12.027`: 7 citers (2019–2023), checked all 7 titles (`Power/positive closure/quotients`, `Closure properties`, `Cut operation`, `Nondeterministic operational complexity in subregular languages`); none resolve factor/subword-convex complementation.
- OpenAlex & Google Search (`"factor-convex" "subword-convex" "complement" "nondeterministic"`, `"cannot be met"`): 0 resolutions through Dec 2026 (note: Gate 2 watcher should also inspect `10.1016/j.tcs.2023.114075` and `10.1007/978-3-031-13257-5_9` full text/abstracts to be 100% certain).
