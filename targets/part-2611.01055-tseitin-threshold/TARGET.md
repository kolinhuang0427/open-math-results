---
source: https://arxiv.org/abs/2611.01055v1
status: reported
owner: attack-6
created: 2026-11-28T18:22:00Z
attack_started_utc: 2026-11-28T18:22:00Z
updated: 2026-11-29T02:49:00Z
identifiers:
  - arXiv:2611.01055v1
  - ECCC:TR26-305
  - sec:conclusion
  - tseitin-threshold
---

# Part (2026), arXiv:2611.01055v1 / ECCC TR26-305 — The Tseitin $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^{\epsilon}$ Threshold (Section 5, Open Problem 3)

## Primary Source & Verbatim Statement

From Fedor Part, *"Nonnegative Rank Bounds for the Algebraic Monotone Calculus"*, `arXiv:2611.01055v1` [`cs.CC`] (submitted `2026-10-31`, sole version `[v1]`; also `ECCC TR26-305`, Nov 2026), **Section 5** (`\section{Conclusion and open problems}\label{sec:conclusion}`, `main.tex` L3845), **Open Problem 3** (*The Tseitin threshold*, `main.tex` L3873–3880, quoted verbatim):

> \paragraph{3. The Tseitin threshold.} For a constant-degree expander,
> Theorem~\ref{thm:tseitin-lb-arbitrary} gives $\rkt(T^{\epsilon})\geq2^{\Omega(\epsilon n)}$
> when $\epsilon=\omega(\log n/n)$, hence an exponential bound at constant shift and a
> superpolynomial bound throughout that range. The rank is $O(n^{3})$ at
> $\epsilon=2^{-\Theta(n\log n)}$ by Theorem~\ref{thm:tseitin-tiny-shift}. Where
> between the two the transition occurs is open, as is whether the quadratic product rank of
> Lemma~\ref{lem:weak-parity} is optimal for a weakly biased parity.

Exact compiled environment numbers in `arXiv:2611.01055v1` (`main.tex`, shared `[theorem]` counter numbered by section):
- **Section 2.3** (`L808`): **Definition 2.4** (`def:SHAMC`, L749), **Definition 2.5** (`def:AMCb`, L825), **Lemma 2.6** (`lem:pm-rank-one`, L890), **Corollary 2.9** (`lem:autosml`, L984).
- **Section 3.1 & 3.3** (`L1288`, `L1742`): **Corollary 3.7** (`cor:all-eps-amcb`, L1577), **Lemma 3.9** (`lem:strata`, L1805), **Definition 3.15** (`def:pruning`, L2061), **Lemma 3.16** (`lem:pruning`, L2079), **Lemma 3.17** (`lem:cutcost`, L2120), **Lemma 3.22** (`lem:refinement`, L2382), **Lemma 3.23** (`lem:modal-domination`, L2418), **Theorem 3.24** (`thm:tseitin-lb-arbitrary`, L2439), **Corollary 3.26** (`cor:tseitin-depth-three-regimes`, L2572), **Lemma 3.27** (`lem:telescope`, L2658), **Lemma 3.28** (`lem:weak-parity`, L2677), **Theorem 3.29** (`thm:tseitin-tiny-shift`, L2729), **Corollary 3.30** (`cor:tiny-shift-separation`, L2759), **Remark 3.31** (`rem:tseitin-not-all-eps`, L2767).
- **Section 5** (`L3845`): **Open Problem 3** (*The Tseitin threshold*, L3873–3880). *(Disjoint from sibling parked target `targets/part-2611.01055-amc-sep-const/`, which addresses Section 5 Open Problem 7 at L3900–3904.)*

## Summary of Resolution (`PROOF.md` & `verify.py`)

We completely pinpoint the Tseitin $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ threshold on constant-degree expanders from **both** sides at the exact exponential scale **$\epsilon = 2^{-\Theta(n)}$**, closing the entire $\omega(\log n / n)$ vs. $2^{-\Theta(n \log n)}$ gap of Open Problem 3, and establish tight threshold and linear rank lower bounds for weakly biased parity:

1. **Theorem 1 (Exponential Lower Bound Down to $\epsilon = 2^{-\Omega(n)}$):** For every simple, connected, bridgeless, $d$-regular graph $G = (V, E)$ ($d \ge 3$, $n = |V|$) with edge expansion $h > 0$, girth $g > 4/h$, and odd total Tseitin charge, setting $\bar{h} := \min\{h, 2\}$ and $D := \lfloor \bar{h}^2 n / 256 \rfloor$, whenever $n \ge 17{,}408 / \bar{h}^4$ and for **every** $\epsilon \in (0, 1]$,
   $$\mathrm{rk}^\otimes_+\bigl(\chi(\mathsf{TS}_G) - \epsilon \cdot \chi(1)\bigr) \;\ge\; \frac{\epsilon}{16 n D^4}\exp\!\left(\frac{\bar{h}}{12}\, D\right) \;=\; \epsilon \cdot 2^{\Omega(\bar{h}^3 n)}.$$
   Hence every $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proof of $\mathsf{TS}_G$ on a constant-degree expander family (e.g., LPS Ramanujan graphs) has size $2^{\Omega(n)}$ all the way down to $\epsilon = 2^{-c_1(h) n}$, eliminating the $\epsilon = \omega(\log n / n)$ limitation of Theorem 3.24 (`thm:tseitin-lb-arbitrary`). The proof constructs an explicit degree-$D$ **Quadratic-Lagrange Extrapolation Witness** across $D + 1$ quadratically spaced odd defect strata $k_j = 2(j + \lfloor j^2 / B \rfloor) + 1$.
2. **Theorem 2 (Quadratic-Rank Weak Parity at $|\theta| = 2^{-\Theta(s)}$ and $O(n^3)$ Tseitin Upper Bound at $\epsilon = 2^{-\Theta(n)}$):** Using discrete orthogonality on Chebyshev extrema $t_j = \cos(j\pi/(s-1)) \in [-1, 1]$ paired with an exact $(s-1)$-term binary telescoping identity, for every $s \ge 2$ and every $|\theta| \le 4^{-(s-2)} = 16 \cdot 4^{-s}$, $1 + \theta \prod_{i=1}^s z_i$ is a sum of at most $s^2$ nonnegative rank-$1$ products (improving Lemma 3.28 from $2^{-\Theta(s\log s)}$ to $2^{-\Theta(s)}$). Consequently, for every graph $G$ of maximum degree $d$, odd total charge, and cutwidth $\mathrm{cw}(G) \le |E|$, $\mathrm{rk}^\otimes_+(\chi(\mathsf{TS}_G) - \epsilon\chi(1)) \le 2^{d-1}|V|\max\{1, \mathrm{cw}(G)^2\}$ for all $0 < \epsilon \le \min\{1, 4^{-(\mathrm{cw}(G)-2)}\}$ — giving $O(n^3)$-size $\Sigma\Pi\Sigma\text{-}\mathsf{AMC}^\epsilon$ proofs on constant-degree expanders at $\epsilon = 2^{-\Theta(n)}$ (improving Theorem 3.29 and Corollary 3.30 from $2^{-\Theta(n\log n)}$ to $2^{-\Theta(n)}$).
3. **Theorem 3 (Tight Weak-Parity Lower Bounds & Honest Scope):** For $f_{s,\theta}(z) = 1 + \theta \prod_{i=1}^s z_i$ ($0 < |\theta| \le 1$): (a) modal domination gives $\mathrm{rk}^\otimes_+(f_{s,\theta}) \ge \frac{|\theta|}{1 + |\theta|} 2^s$ (exact at $|\theta| = 1$, proving the $\theta = 2^{-\Theta(s)}$ threshold of Theorem 2 is tight); (b) degree-$2$ orthogonality gives $\mathrm{rk}^\otimes_+(f_{s,\theta}) \ge s + 1$ unconditionally for all $s \ge 3$ and all $\theta \ne 0$ (and exact rank $2$ for $s = 2$). Honest scope: closing the remaining polynomial gap between $s + 1$ and $s^2$ for $\lim_{\theta \to 0^+} \mathrm{rk}^\otimes_+(f_{s,\theta})$ in the secondary clause of Open Problem 3 remains open.

## Step 0 Live Novelty Receipt

Checked UTC `2026-11-28T18:33:09Z` (`notes/novelty-attack.md`): **OPEN** — `arXiv:2611.01055v1` (`2026-10-31`) / `ECCC TR26-305` is the sole version; zero settlements across `RESULTS.md`, `INDEX.md`, `watch/snapshots/**`, live arXiv (`v2` 404), Zenodo, Crossref, `airr.science`, GitHub (`1337isnot1337`, `trureturing`, `aftd-platform` §2.2–2.3 only), and prior nonnegative tensor rank literature.
