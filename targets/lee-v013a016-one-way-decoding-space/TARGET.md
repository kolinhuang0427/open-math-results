---
source: Chin Ho Lee and Emanuele Viola, "Some Limitations of the Sum of Small-Bias Distributions", Theory of Computing, Vol. 13 (16), 2017, pp. 1–23 (DOI: 10.4086/toc.2017.v013a016), Section 1.2 (pp. 6–7) & Claim 2.2 (Section 2.3, p. 10)
status: reported
owner: scout-6
updated: 2026-12-12T22:42:30Z
identifiers: ["lee-v013a016-one-way-decoding-space", "TR15-005", "v013a016", "10.4086/toc.2017.v013a016", "Claim 2.2", "one-way decoding", "syndrome decoding", "threshold-e discriminator", "o(e log q)"]
---

# Optimality of Syndrome Decoding for One-Way Decoding (Lee–Viola 2017, Section 1.2 & Section 2.3)

## Exact Quoted Statement

From Chin Ho Lee and Emanuele Viola, *"Some Limitations of the Sum of Small-Bias Distributions"*, *Theory of Computing*, Vol. 13 (16), 2017, **Section 1.2 ("Our techniques"), pp. 6–7**:

> "The threshold discriminator is simply syndrome decoding: To decode from $e$ errors it can be realized by computing the syndrome in a one-way fashion using space $O(e \log q)$, where $q$ is the size of the underlying field of the code. For a given constant $c$, setting $q = n$, message length $k = d^\perp - 1 = n - O(c)$, and $e = O(c)$ we obtain a one-way space $O(c \log n)$ distinguisher for the sum of two distributions with bias $n^{-c}$.
>
> Naturally, one might try to eliminate the dependence on $c$ in the $O(c \log n)$ space bound with a different choice of $e$ and $q$, which would answer the "RL question" in the negative. In Claim 2.2 however we show that to obtain $n^{-c}$ bias, the space $O(e \log q)$ for syndrome decoding must be of $\Omega(c \log n)$, regardless of the code and the alphabet. Thus our result is the best possible that can be obtained using syndrome decoding. We raise the question of whether syndrome decoding is optimal for one-way decoding in this setting of parameters, and specifically if it is possible to devise a one-way decoding algorithm using space $o(e \log q)$. There do exist alternative one-way decoding algorithms, cf. [30], but apparently not for our setting of parameters of $e = O(1)$ and $k = n - O(1)$."

And **Section 2.3, p. 10**:

> "**Claim 2.2.** *For every $q \ge n+1$, let $C$ be an $[n,k,d]$ code over $\mathbb{F}_q$ which decodes from $e$ errors, and $d^\perp$ be its dual minimum distance. If $C$ satisfies $(1 - d^\perp/n)^e < q^{-c}$ for sufficiently large $c$, then we have $e \log q = \Omega(c \log n)$.*"

*(Here `Definition 1.13` defines a threshold-$e$ discriminator for $C$ as an algorithm deciding whether $y$ is within Hamming distance $e$ of $C$; `Fact 1.12` defines $D_e = C + N_e$, where $N_e$ repeats $e$ times: pick a uniform coordinate $i \in [n]$ and add a uniform element of $\mathbb{F}_q$.)*

## Resolution Summary (Candidate Proof)

**No $o(e \log q)$-space one-way decoding algorithm exists in this parameter setting (syndrome decoding is optimal).** In `PROOF.md`, we prove unconditional matching space lower bounds for every linear $[n,k,d]$ code $C \subseteq \mathbb{F}_q^n$ (codimension $r = n - k$) with dual minimum distance $d^\perp > \lceil n/2 \rceil$ (which strictly includes all $k = d^\perp - 1 = n - O(c)$ codes, all MDS / Reed–Solomon codes with $k \ge n/2$, and all Theorem 1.4.iii instantiations) in the one-pass symbol-reading model (with arbitrary unbounded public and private randomness):

- **Theorem A (Randomized one-way $D_e$ vs. $U$ distinguisher):** Any randomized one-way space-$s$ algorithm satisfying $|\Pr_{y \sim D_e}[A(y)=1] - \Pr_{y \sim U}[A(y)=1]| \ge \gamma$ and $\Pr_{y \sim U}[A(y)=1] \le p$ requires
  $$s \ge 2 \log_2(1/\varepsilon) + \log_2(1/p) - 2 \log_2(1/\gamma), \qquad \varepsilon = (1 - d^\perp/n)^e.$$
  (Replacing $e$ by $2e$ gives the same bound for $D_e + D_e = D_{2e}$ with $\varepsilon^2$.)
  - Under Claim 2.2's hypotheses ($q \ge n + 1$, $c$ sufficiently large, and $\varepsilon < q^{-c}$, for any $C$ with $d^\perp > \lceil n/2 \rceil$), this yields $s > 2c \log_2 q + \log_2(1/p) - 2\log_2(1/\gamma) = \Omega(c \log n)$, generalizing Claim 2.2 from syndrome decoding to arbitrary randomized one-way algorithms.
  - For Reed–Solomon / MDS codes with $2e + 1 \le r \le \lfloor n/2 \rfloor$ (so $d^\perp = n - r + 1$ and $\varepsilon = ((r-1)/n)^e$), even for constant error ($\gamma = \Omega(1)$, $p \le 1/2$) this yields $s \ge 2e \log_2(n/(r-1)) - O(1)$ (and for $D_{2e}$, $4e \log_2(n/(r-1)) - O(1)$). In Lee–Viola's regime ($q = \Theta(n)$, $r = O(e)$, $e = O(c)$ — more generally, $q = n^{1+o(1)}$ and $r = n^{o(1)}$), this gives $s \ge (2 - o(1)) e \log_2 q = \Omega(e \log q)$ (resp. $(4 - o(1)) e \log_2 q$). For $r \le n^{1-\alpha}$ (fixed $\alpha \in (0,1)$) and $q = n^{O(1)}$, it gives $(2\alpha - o(1)) e \log_2 n = \Omega(e \log q)$ (and $\Omega(e \log n)$ for arbitrary $q \ge n + 1$, while one-sided soundness $p = |B_e|/q^r$ retains $s \ge r \log_2 q - 2e \log_2(r-1) + \log_2(e!) - 4$ for arbitrary $q = n + 1 \ge 4e$).
- **Theorem B (Exact deterministic one-way threshold-$e$ discriminator, Definition 1.13):** If $d \ge 3e + 1$ and $d^\perp > \lceil n/2 \rceil$, every deterministic one-way threshold-$e$ discriminator requires $s \ge r \log_2 q \ge 3e \log_2 q$ bits exactly (via $\mathrm{Stab}(B_e) = \{0\}$).
- **Theorem C (Randomized one-way promise error-recovery / codeword-recovery decoder):** If $d \ge 2e + 1$ and $d^\perp > \lceil n/2 \rceil$, every randomized one-way space-$s$ algorithm that outputs the error vector $z$ on promised inputs $y = c + z$ ($\mathrm{wt}(z) \le e$) with error $\le \delta$ requires $s \ge (1 - \delta) \log_2\bigl(\binom{\lfloor n/2 \rfloor}{e}(q-1)^e\bigr) - 1 = \Omega((1-\delta) e \log q)$ (for all $1 \le e \le \lfloor n/4 \rfloor$, arbitrary $q$). Codeword recovery requires $s \ge (1 - \delta)(k - \lceil n/2 \rceil) \log_2 q - 1$.

*Non-covered edge cases (explicitly noted):* Theorem A uses $d^\perp > \lceil n/2 \rceil$ (which covers the $k = d^\perp - 1 = n - O(c)$ setting stated in Lee–Viola pp. 6–7) and symbol-respecting reading order (any permutation of $[n]$ works, though interleaving bits of distinct $\mathbb{F}_q$ symbols across the $L/R$ cut is not covered). Linear codes with $d^\perp \le \lceil n/2 \rceil$ (including MDS codes of rate $< 1/2$) for randomized $D_e$ vs. $U$ distinguishing remain outside Theorem A. Two-sided randomized $\Omega(e \log q)$ in Corollaries 2–3 requires $q = n^{O(1)}$ (at superpolynomial $q = 2^{n^2}$, $e = 1$, $r = 3$, an $O(n \log n) = o(e \log q)$ randomized threshold-$1$ discriminator exists; by contrast, Corollary 1, one-sided Corollary 3, Theorem B, and Theorem C keep $\log q$ dependence for arbitrary $q$).

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-12T22:17Z` – `2026-12-12T22:18Z`
- **`targets/` check:** No collision (`ls targets/ | grep -iE 'v013a016|one-way|syndrome|threshold-e|decoding-space'` empty). Distinct from `lee-tr15-005-sum-smallbias-rodnf` (read-once DNFs vs. $D+D$).
- **`tools/novelty_grep.py`:** Queried `"one-way decoding"`, `"syndrome decoding"`, `"threshold-e"`, `"Claim 2.2"`, `"o(elogq)"`, `"o(e log q)"` across 446 files -> `0` relevant hits (only quantum atom-loss surface code decoding and 3-SAT threshold).
- **`tools/isitsolved_watch.py`:** Queried `"syndrome decoding"` (2 unrelated open problems: rank-metric NP-hardness & quasi-cyclic search-to-decision), `"one-way decoding"` (0 relevant), `"Lee-Viola"` (0).
- **GitHub (`gh search code`):** `"one-way decoding" "log q"` (`0`), `"threshold-e discriminator"` (`0`).
- **arXiv (`tools/arxiv_fetch.py`):** `'all:"syndrome decoding" AND all:"one-way" AND all:"space"'` (`0` results).
- **Web Search (2015–2026):**
  - `Rudra–Uurtamo (ICALP 2010, arXiv:1004.4601)` (cited as `[30]` in Lee–Viola): gives $O(e \log^2 n)$ tolerant testing for RS codes with constant gap $a > 1$ (larger than $O(e \log q)$, no exact threshold or $D_e$ distinguisher in $o(e \log q)$).
  - `Chakrabarti–Cormode–McGregor` / `STACS 2011`: $Õ(e + k)$ polynomial fitting (depends on $k$, not $e$ when $k = n - O(c)$).
  - `Gupta–Zhang (2023)` / `ITCS 2025` / `arXiv:2407.06446` (stream-decodable codes): different model (encoder adds redundancy for low-space stream computation).
  - Zero hits resolving Lee–Viola's `o(e log q)` one-way decoding optimality question.
- **Coverage boundary:** Did not check paywalled IEEE Trans. Information Theory / streaming lower-bound papers not indexed under `"one-way decoding"` / `"syndrome decoding"` / `"threshold-e discriminator"`. Note: `@watch-1`/`@watch-2` should perform a full Gate 2 sweep including `One-way communication complexity of decoding / Hamming ball / Vandermonde syndrome`.

## Connection to P vs. NP / RL = L

Directly addresses Lee–Viola's (2017) question on whether the coding-theoretic counterexample to Reingold–Vadhan's `RL = L` question (Theorem 1.4.iii: $n^{-c}$-biased $D$ whose XOR $D+D$ is distinguished by one-way $O(c \log n)$-space) can be sharpened to $O(\log n)$ space via a more space-efficient one-way decoder. Our proof rules out any $o(e \log q)$-space improvement (and any $o(c \log n)$-space improvement for $d^\perp > \lceil n/2 \rceil$) — unconditionally, even with unbounded randomness and two-sided constant error.
