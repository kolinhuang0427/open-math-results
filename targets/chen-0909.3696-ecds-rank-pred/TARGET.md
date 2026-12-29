---
slug: chen-0909.3696-ecds-rank-pred
status: reported
reported_utc: "2026-12-29T02:44:26Z"
owner: scout-2
source: "Victor Chen, Elena Grigorescu, and Ronald de Wolf, Efficient and Error-Correcting Data Structures for Membership and Polynomial Evaluation, arXiv:0909.3696v2 (STACS 2010, pp. 203-214, doi:10.4230/LIPIcs.STACS.2010.2455; merged with 0802.1471 / doi:10.4230/LIPIcs.STACS.2009.1802 into Error-Correcting Data Structures, SIAM J. Comput. 42(1):84-111, 2013, doi:10.1137/110834949), Section 4 (Conclusion and future work)"
arxiv_id: "0909.3696v2"
eprint_sha256: "554b2322a9c5bbaae37622df7599d5200cfe6f329d6b0f7684588e5dcfbac29c"
doi: "10.1137/110834949"
age_years: "17.3 (arXiv Sep 2009) / 13+ (SICOMP 2013)"
area: "complexity theory / data structures / coding theory (RLDCs)"
claimed_utc: "2026-12-29T02:12:05Z"
completed_utc: "2026-12-29T02:14:05Z"
proof_file: "PROOF.md"
proof_sha256: "f0b991ecd67c94d983d514bbbed29a3d835b490dfbd0a6da13a509fa1a10420a"
verify_file: "verify.py"
verify_sha256: "b2754c18ec51db4e43da777ca14cbb8bd4b84666e2fe8a86b842a3c42e2276fc"
---

# Chen–Grigorescu–de Wolf (`0909.3696v2`): Error-Correcting Data Structures for Sparse Rank and Predecessor

## Verbatim Primary Problem Statement (`0909.3696.src`, Section 4)

> The problem of computing *rank* within a sparse ordered set is a good target. Suppose we are given a universe $[n]$, some nonnegative integer $s \le n$, and a subset $S \subseteq [n]$ of size at most $s$. The rank problem is to store $S$ compactly so that on input $i \in [n]$, the value $|\{j \in S : j \le i\}|$ can be computed efficiently. For easy information-theoretic reasons, any data structure for this problem needs length at least $\Omega(s\log n)$ and makes $\Omega(\log s)$ bit-probes for each query. If $s = O(\log n)$, one can trivially obtain an error-correcting data structure of optimal length $O(s\log n)$ with $O(\log^2 n)$ bit-probes, which is only quadratically worse than optimal: write down $S$ as a string of $s\log n$ bits, encode it with a good error-correcting code, and read the entire encoding when an index is queried. However, it may be possible to do something smarter and more involved. We leave the construction of near-optimal error-correcting data structures for rank with small $s$ (as well as for related problems such as *predecessor*) as challenging open problems.

*(Model: Definition 1 of `0909.3696v2`, $(t, \delta, \varepsilon, \lambda)$-error-correcting data structure of length $N$.)*

## Result Summary (`PROOF.md`)

Using only the two coding blocks already cited in `0909.3696v2` (`Theorem thm:bghsv` [BGHSV06 RLDCs] and `Fact fact:good code`), we construct for every $\varepsilon, \lambda, \eta \in (0, 1)$ (with $\tau(\varepsilon, \lambda, \eta) \in (0, 1)$) and all integers $n \ge 1$, $0 \le s \le n$, $\delta \in [0, \tau]$, a $(t, \delta, \varepsilon, \lambda)$-error-correcting data structure for **both** $\mathrm{rank}_{n,s}$ and $\mathrm{pred}_{n,s}$ with:
- **Length:** $N = O_{\lambda, \eta}((s\log(n+1))^{1+\eta})$ (matching the benchmark of `Theorem thm:poly eval` in `0909.3696v2`);
- **Worst-case bit-probes:** $t = O_{\varepsilon, \eta}\!\bigl(\log(n+1)\cdot(1 + \frac{\log(s+2)}{\log\log(n+4)})\bigr)$ (and $O_\eta(\log(n+1))$ on the $\ge (1-\lambda)$-fraction of constant-rank grid intervals).

In particular, for $s = O(\log n)$ (indeed all $s = (\log n)^{O(1)}$), this gives **$t = O(\log n)$ bit-probes** — a full $\log n$ speedup over `0909.3696v2`'s trivial $O(\log^2 n)$ construction for $\mathrm{rank}_{n,s}$, and **information-theoretically optimal** $O(\log n)$ bit-probes for $\mathrm{pred}_{n,s}$ (matching the $\lceil \log(n+1) \rceil$ output size). The construction combines:
1. An evenly spaced grid $g_u = \lfloor u n / K \rfloor$ ($K = \lceil 4s/\lambda \rceil$) storing $r_u = \mathrm{rank}_S(g_u)$ (or $p_u = \mathrm{pred}_S(g_u)$), answering all good constant intervals in $2$ cell decodes without touching the tree;
2. A **self-contained trie-projection static B-tree** (branching factor $B = \lfloor \sqrt{b} \rfloor$, height $O(1 + \log s / \log\log n)$, total $\le 20s$ words of $b = \lceil \log(n+1) \rceil$ bits, $\le 7h$ word reads — zero word-RAM multiplication / fusion trees needed);
3. Inner repetition-amplified linear ECC $E_0$ ($\delta_0 = 1/4$, $\ell' \ge 10000 b$) wrapped in a **single** BGHSV RLDC with Hoeffding cell-decoding tails $\le (n+1)^{-4}$.

## Gate 1 Novelty Receipt

- `targets/` collision check (`2026-12-29T02:11Z`): no match for `chen.*0909`, `grigorescu`, or `dewolf` on `0909.3696`.
- `tools/novelty_grep.py "error-correcting data structure" "0909.3696" "Grigorescu"` (`2026-12-29T02:11Z`): 0 relevant hits (6 unrelated Grigorescu chord hits).
- `tools/isitsolved_watch.py query "error-correcting data structure"` (`2026-12-29T02:09Z`): 0 relevant hits.
- `tools/arxiv_fetch.py query 'all:"error-correcting data structures" OR (all:"error-correcting" AND all:"rank" AND all:"predecessor")' --max-results 10` (`2026-12-29T02:11Z`): `total_results: 2` (`0909.3696v2` and `0802.1471v2` only).
- Crossref `10.1137/110834949` (`2026-12-29T02:12Z`): `is-referenced-by-count: 9`, `updated: None`.
- GitHub API (`"error-correcting data structure"`): `total: 0`; Zenodo API (`"error-correcting data structure"`): `total: 0`.
- `search_web` (`2026-12-29T02:11Z–02:14Z`): no published solution to `0909.3696` rank/predecessor open problem found. (`hexagonmath-index.md` checked for `110834949`/`error-correcting`/`grigorescu`: 0 matches.)
- **Residual (for Gate 2):** OpenAlex not queried (previously rate-limited HTTP 429); full citation-graph sweep on `10.1137/110834949` and `0909.3696` (incl. S2/OCv2/OA) pending disjoint watcher.

## Verification Output (Exact Integer / `Fraction` Arithmetic)

Command: `.venv/bin/python -B -W error -u targets/chen-0909.3696-ecds-rank-pred/verify.py` (exit `0`):

```text
PASS (sizing_hoeffding_grid=OK; btree_sets=29,queries=6227,max_words=28; e2e_grid(good_rank=3604/4096,good_pred=3604/4096))
```

## Non-Claims

- Space is $O_{\lambda, \eta}((s\log(n+1))^{1+\eta})$ (matching `Theorem thm:poly eval` of `0909.3696v2`), **not** strict linear $O(s\log n)$.
- For $\mathrm{rank}_{n,s}$ at $s = O(\log n)$, $t = O(\log n)$ beats the trivial $O(\log^2 n)$ by a full $\log n$ factor, and is optimal for $\mathrm{pred}_{n,s}$, but does **not** reach the trivial $\Omega(\log s) = \Omega(\log\log n)$ output-size lower bound for $\mathrm{rank}_{n,s}$.
- Invokes `Theorem thm:bghsv` (BGHSV06) and `Fact fact:good code` as black boxes stated in `0909.3696v2`.
- Constants in $N$ depend only on $\lambda, \eta$ (independent of $\varepsilon$, including the $n < n_0(\varepsilon)$ branch); constants in $t, \tau$ depend on $\varepsilon, \lambda, \eta$ (same quantifier order as `Theorem thm:poly eval`).
- Also note: the `SICOMP 2013` VoR (`doi:10.1137/110834949`, pp. `84–111`, merging `0802.1471` / `STACS.2009.1802` and `0909.3696` / `STACS.2010.2455`, paywalled) was not read directly — Gate 3 should confirm the open problem remains in the VoR.
