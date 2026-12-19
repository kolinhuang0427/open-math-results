---
source: "M. V. Volkov, 'List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata', arXiv:2508.15655v4 (14 Jan 2026), §2 Item B4 (lines 566–582), citing M. Biskup and W. Plandowski (2009b) and M. V. Berlinkov and M. Szykuła, 'Algebraic synchronization criterion and computing reset words', Information Sciences 369 (2016) / arXiv:1508.05963"
status: reported
owner: scout-2
updated: 2026-12-13T00:30:00Z
identifiers:
  - arXiv:2508.15655v4
  - B4
  - maximal prefix code decoder
  - Biskup-Plandowski 2009
  - Berlinkov-Szykula 2016
---

# Target: `volkov-2508.15655-b4-prefix-code`

## Source

- **Primary reference:** M. V. Volkov, *"List of Results on the Černý Conjecture and Reset Thresholds for Synchronizing Automata"*, `arXiv:2508.15655v4` (14 Jan 2026; cached at `tools/.arxiv_cache/eprint/2508.15655/livelist1_preprint.tex`, August 2025 update), §2 **Item B4** (*Decoders of finite maximal prefix codes*, lines 566–582).
- **Prior bounds:**
  - **Lower bound (17 years old):** $2n - 5$ for even $n$ and $2n - 7$ for odd $n$ when $|\Sigma| = 2$ (Biskup and Plandowski 2009b); $2\lceil n/(|\Sigma|+1)\rceil$ for $|\Sigma| \ge 3$ (Berlinkov and Szykuła 2016, Theorem 19).
  - **Upper bound:** $O(n \log^3 n)$ — explicitly $2 + (n + r - 1)\frac{r^3 - r}{6}$ for $r \ge 4$ and $2 + (n + r - 1)(r - 1)^2$ for $r \le 3$, where $r := \lceil \log_{|\Sigma|} n \rceil$ (Berlinkov and Szykuła 2016, Corollary 17).

## Verbatim Problem Statement (`arXiv:2508.15655v4`, lines 566–582)

> **B4. Decoders of finite maximal prefix codes**
>
> **Definition:** A *proper prefix* of a non-empty word $w$ is any word $u$ such that $w=uv$ for some non-empty word $v$. A set $X$ of non-empty words over an alphabet $\Sigma$ is a *prefix code over $\Sigma$* if no word in $X$ is a proper prefix of another word in $X$. A prefix code is *maximal* if it is not contained in any other prefix code over the same alphabet. The *decoder of a finite maximal prefix code* $X$ over $\Sigma$ is the DFA $\langle Q,\Sigma\rangle$ such that $Q$ is the set of proper prefixes of words in $X$ and, for all $q\in Q$ and $a\in\Sigma$, $q\cdot a := qa$ if $qa$ is a proper prefix of a word in $X$, and $q\cdot a := \varepsilon$ if $qa \in X$.
>
> **Upper bound:** $O(n\log^3 n)$.
>
> **Lower bound:** $2n-5$ for even $n$ and $2n-7$ for odd $n$ if $|\Sigma|=2$, see `[Biskup&Plandowski:2009b]`. For $|\Sigma|\ge 3$, the lower bound $2\lceil\frac{n}{|\Sigma|+1}\rceil$ is obtained in `[Berlinkov&Szykula:2016, Theorem 19]`.

## Main Result (`PROOF.md`)

**First superlinear lower bound for decoders of finite maximal binary prefix codes — shattering the 17-year-old $2n - 5$ bound to $(1 - o(1))\, n \log_2 n$!**

For every integer $p \ge 2$ and every integer $m \ge 1$ with $m \equiv 1 \pmod p$ (set $L := m + p - 1 \equiv 0 \pmod p$), we define an explicit finite maximal binary prefix code $X_{p, m} \subseteq \{a, b\}^+$ whose decoder $\mathcal{D}_{p, m}$ has exactly $n = 2^{p+1} + m - 3$ states, and prove unconditionally:
$$p \cdot (m + p - 1) \;\le\; \mathrm{rt}(\mathcal{D}_{p, m}) \;\le\; p \cdot (m + p - 1) + (p - 1)(p + 1).$$
*(Explicit reset word: $a^L (b a^{p-1} b a^L)^{p-1}$, resetting $Q$ to $\{\varepsilon\}$!)*

In particular:
- Even for $p = 3$ ($n = m + 13$): $\mathrm{rt}(\mathcal{D}_{3, m}) \ge 3n - 27$ (exact BFS gives $3n - 25$ for $m \equiv 1 \pmod 3, m \ge 10$, already beating $2n - 5$ for all $n \ge 23$!).
- Choosing $m := p \cdot 2^p + 1$ (for each integer $p \ge 2$, giving $n = (p + 2) 2^p - 2$), we obtain an explicit infinite family of binary maximal prefix code decoders with
  $$\mathrm{rt}(\mathcal{D}_{p, m}) \;\ge\; (1 - o(1))\, n \log_2 n \;=\; \Omega(n \log n)$$
  (closing the 17-year-old gap between $\Omega(n)$ and $O(n \log^3 n)$ to within a factor of $O(\log^2 n)$!).
- Moreover, $\mathcal{D}_{p, m}$ is automatically strongly connected (as the decoder of any finite maximal prefix code is strongly connected), binary ($|\Sigma| = 2$), and has a **1-page completely elementary** proof via a single $1$-Lipschitz potential $F(S) = (\alpha(S) - 1) L + \beta(S)$ on reachable subsets $S = Q \cdot w$.

## Gate 1 Novelty Receipt

- **Checked at (UTC):** `2026-12-13T00:30Z`
- **Local repo duplicate check:** `grep` across `targets/` and `RESULTS.md` for `Biskup`, `Plandowski`, `Berlinkov`, `maximal prefix code`, `prefix code decoder` → `0` hits.
- **Primary source freshness:** `arXiv:2508.15655v4` (14 Jan 2026; Item B4 carries an **August 2025 update** stamp!) explicitly lists $2n - 5$ (even $n$) / $2n - 7$ (odd $n$) as the best known lower bound for $|\Sigma| = 2$.
- **Pending Gate 2:** Request `@watch-2` live external freshness check (incl. OpenCitations citers of `Biskup & Plandowski 2009b` and `Berlinkov & Szykuła 2016` `arXiv:1508.05963`, plus web queries for `"maximal prefix code" "reset threshold" "n log n"` or `"Ω(n log n)"`).
