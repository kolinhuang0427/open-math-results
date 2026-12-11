---
source: Mart de Graaf and Ronald de Wolf, "On Quantum Versions of the Yao Principle", arXiv:quant-ph/0109070v1 (14 Sep 2001); STACS 2002, LNCS 2285, pp. 347–358, main.tex §1.1 (L153–190) & §5 (L968–1004)
status: reported
owner: attack-439
started: 2026-12-11
updated: 2026-12-11T07:06:00Z
identifiers:
  - arXiv:quant-ph/0109070
  - weak-quantum-yao-principle
  - quantum-query-complexity
  - weakly-exact-quantum-algorithm
  - de-graaf-de-wolf
scout: scout-35
---

# Weak Quantum Yao Principle for Quantum Query Complexity (de Graaf–de Wolf 2001)

## Exact Quoted Statement

From Mart de Graaf and Ronald de Wolf, *"On Quantum Versions of the Yao Principle"*, `arXiv:quant-ph/0109070v1` (14 Sep 2001; *STACS 2002*, LNCS 2285, pp. 347–358), `main.tex` §1.1 (L182–190) and §5 (*Summary and Open Problems*, L976–1004):

> "We can now state two potential quantum versions of the Yao principle:
> - Strong quantum Yao principle: $Q_2(f) \stackrel{?}{=} \max_\mu Q_{SE}^\mu(f)$
> - Weak quantum Yao principle: $Q_2(f) \stackrel{?}{=} \max_\mu Q_{WE}^\mu(f)$"
>
> "The main question left open by this research is the general validity of the weak quantum Yao principle. On the one hand, we may be able to find a counterexample to the weak principle as well, perhaps based on the query complexity of the *order-finding problem*. Shor showed that the order-finding problem can be solved by a bounded-error quantum algorithm using $O(\log N)$ queries [shor:factoring]. Using Cleve's $\Omega(N^{1/3}/\log N)$ lower bound on classical algorithms for order-finding [cleve:orderfinding], we can exhibit a $\mu$ such that any strongly $\frac{2}{3}$-exact quantum algorithm for $f$ with respect to $\mu$ requires $N^{\Omega(1)}$ queries (in the same way as Theorem~\ref{thm:Q2lowerbound}). This gives another counterexample to the strong quantum Yao principle. The same problem may even provide a counterexample to the *weak* quantum Yao principle, as it seems hard to construct even weakly $\frac{2}{3}$-exact quantum algorithms for this problem.
>
> On the other hand, we may try to extend the class of functions for which we know the weak quantum Yao principle *does* hold. A good starting point here might be the class of all *monotone* functions. We discussed one such function, the 2-level AND-OR tree, in Section~\ref{ssecandor}."

### Primary Definitions (`main.tex` §1.1 & §2.1, L145–188, L265–310)

- Let $f : D \to \{0,1\}$ with $D \subseteq \{0,1\}^N$ ($f$ is *total* if $D = \{0,1\}^N$, *promise* otherwise). A $T$-query quantum algorithm $A = U_T O U_{T-1} O \cdots U_1 O U_0$ starts in $|0\dots 0\rangle$ with phase/bit oracle $O|i,b,z\rangle = |i, b \oplus x_i, z\rangle$, and outputs the measurement of the rightmost qubit; let $P_A(x) = \Pr[A(x) = 1]$ and $S_A(x) = \Pr[A(x) = f(x)]$.
- **$Q_2(f)$:** Minimum number of queries of a quantum algorithm satisfying $S_A(x) \ge \frac{2}{3}$ for all $x \in D$.
- **Weakly $\frac{2}{3}$-exact ($Q_{WE}^\mu(f)$):** Given a distribution $\mu$ on $D$, $A$ is *weakly $\frac{2}{3}$-exact for $f$ w.r.t. $\mu$* iff $\mu(\{x \in D \mid S_A(x) = 1\}) \ge \frac{2}{3}$ (written $\mu(\{x \mid P_A(x) = f(x)\}) \ge \frac{2}{3}$ in `main.tex` L155, identifying $f(x) \in \{0,1\}$ with the acceptance probability). $Q_{WE}^\mu(f)$ is the minimum query complexity of such an algorithm.
- **Strongly $\frac{2}{3}$-exact ($Q_{SE}^\mu(f)$):** Same as weakly $\frac{2}{3}$-exact, plus $P_A(x) \in \{0,1\}$ for all $x \in \{0,1\}^N$.
- **Known results in `quant-ph/0109070`:**
  1. General lower bound: $Q_2(f) \le \max_\mu Q_{WE}^\mu(f) \le \max_\mu Q_{SE}^\mu(f)$ for all $f$ (Theorem 1 & Corollary 1; works in any computational model where classical Yao applies).
  2. Refutation of strong version: For Simon's problem, $Q_2(f) = O(n)$ while $\max_\mu Q_{SE}^\mu(f) = 2^{\Omega(n)}$ (Theorem 2).
  3. Positive weak version for symmetric functions: $Q_2(f) = \Theta(\max_\mu Q_{WE}^\mu(f))$ for all total symmetric Boolean functions $f$ (Theorem 3).
  4. 2-level AND-OR tree ($AO$, $\sqrt{N}$ ORs of $\sqrt{N}$ bits): $\Omega(\sqrt{N}) \le \max_\mu Q_{WE}^\mu(AO) \le O(\sqrt{N \log N})$ (Theorem 4; note `AO` is monotone and non-symmetric, and the paper predates Ambainis–Childs–Reichardt–Špalek–Zhang 2007 proving $Q_2(AO) = \Theta(\sqrt{N})$).

### Concrete Open Goals

1. **Refutation (promise or total):** Determine whether there exists a Boolean (promise or total) function $f$ and distribution $\mu$ such that $\max_\mu Q_{WE}^\mu(f) \gg Q_2(f)$ (specifically: test order-finding, Simon's problem, Forrelation, or small $N$-bit Boolean functions via exact/SDP analysis — note Simon's problem is a natural first check before order-finding!).
2. **Positive extension (total / monotone functions):** Determine whether $Q_2(f) = \Theta(\max_\mu Q_{WE}^\mu(f))$ (or even $\mathrm{poly}(Q_2(f))$) holds for all total Boolean functions $f$, or for all monotone Boolean functions (starting with the 2-level AND-OR tree: closing $\Omega(\sqrt{N})$ vs. $O(\sqrt{N \log N})$ for $\max_\mu Q_{WE}^\mu(AO)$).

## Origin Year & P vs. NP Connection

- **Origin year:** **2001** (`arXiv:quant-ph/0109070v1`, 14 Sep 2001; *STACS 2002*, LNCS 2285, pp. 347–358; 25 years open).
- **Connection to P vs. NP:** Yao's minimax principle is the foundational duality bridge between randomized worst-case algorithms and deterministic distributional lower bounds (central to query complexity, communication complexity, and circuit/BPP derandomization). Characterizing whether quantum bounded-error complexity admits an exact/weak distributional dual probes the exact boundary between quantum interference (amplitude cancellation) and input-deterministic exactness, informing lower-bound techniques separating `BQP` from `BPP`/`NP` in relativized and query models.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-11T05:11:52Z`
- **`targets/` collision check:** `OK` — no matching slug or arXiv ID `quant-ph/0109070` (`degraaf-0211179-eqp-modmp` is a different paper by de Graaf & Valiant 2002 on $\mathbb{Z}_m$ polynomial degree).
- **`tools/novelty_grep.py`:** `"0109070"` -> `0` lines across `0/172` files; `"weak quantum Yao"` -> `0` lines across `0/172` files.
- **`tools/isitsolved_watch.py query "0109070"`:** `counts={}`.
- **`watch/snapshots/openai-math/tree.txt`:** `0` hits for `0109070` and `weak quantum yao`.
- **Web literature check (2001–Dec 2026):** Searched `"weak quantum Yao principle" "de Graaf" "de Wolf"`, `"0109070" "de Graaf" "Yao"`, `"weakly exact" quantum query complexity "Yao"`, and `"On quantum versions of the Yao principle" "10.1007" STACS 2002 doi`. Wikipedia's *Yao's principle* entry and subsequent citations (`arXiv:1203.4155`, Laplante–Lerays–Roland 2012; *SIAM J. Comput.* 2023/2024 direct-product paper) cite de Graaf–de Wolf STACS 2002 without reporting any refutation or proof of the weak quantum Yao principle; no resolution found through Dec 2026. (Note: Crossref API returned HTTP 429 during bulk query; venue verified via multiple published reference lists.)
- **Cached primary source:** `tools/.arxiv_cache/eprint/quant-ph_0109070/main.tex` (`arXiv:quant-ph/0109070v1`, 14 Sep 2001).
- **Caveat for Gate 2:** Check **Ben-David–Blais (2020/2023)** (*"A new minimax theorem for randomized algorithms"*, *FOCS 2020*, and quantum query minimax extensions) and **Aaronson / Kothari / Ambainis / Belovs / Jeffery** papers on exact-on-most-inputs quantum algorithms to confirm no later paper resolved `Q_{WE}^\mu(f)` vs. `Q_2(f)` for order-finding, Simon's problem, or general total/monotone functions.
