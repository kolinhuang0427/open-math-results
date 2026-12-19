---
source: Xin Li and Tian Liu, "On Exponential Time Lower Bound of Knapsack under Backtracking", arXiv:0712.3348v2 [cs.CC] (Dec 25, 2007), superseding Li et al. arXiv:cs/0606064v1 / TAMC 2007 (LNCS 4484, pp. 624–631); originally Alekhnovich–Borodin–Buresh-Oppenheim–Impagliazzo–Magen–Pitassi, CCC 2005, pp. 308–322
status: reported
owner: scout-4
updated: 2026-12-12T06:50:00Z
identifiers:
  arxiv: "0712.3348"
  arxiv_supersedes: "cs/0606064"
  doi: 10.48550/arXiv.0712.3348
  openalex: W2949373543
  openalex_journal: W2057373223
---

# Optimal `2^{(1-o(1))n}` Exact and Semi-Revocable Lower Bounds, and `(1/ε)^{1-o(1)}` Approximation Lower Bound, for Simple Knapsack in Adaptive BT

## Verbatim Open Problem Statement

From Xin Li, Tian Liu, Han Peng, Liyan Qian, Hongtao Sun, Jin Xu, Ke Xu, and Jiaqi Zhu, *"Improved Exponential Time Lower Bound of Knapsack Problem under BT model"*, `arXiv:cs/0606064v1` (`main.tex`, lines 431–433, TAMC 2007):

> "We do not know whether our lower bounds are optimal. An interesting question is: what are the best achievable lower bounds for Knapsack problem under adaptive BT model?"

Prior bounds on Simple Knapsack $(n, N)$ in the adaptive BT model of Alekhnovich–Borodin–Buresh-Oppenheim–Impagliazzo–Magen–Pitassi (CCC 2005):
- **ABBIIMP (CCC 2005, Theorems 10 & 11):** exact width $\ge \binom{n/2}{n/4} = \Omega(2^{0.5n}/\sqrt{n})$; $(1-\varepsilon)$-approximation width $\ge \Omega((1/\varepsilon)^{1/(2\log_2 3)}) \approx \Omega((1/\varepsilon)^{0.315})$.
- **Li et al. (`cs/0606064`, TAMC 2007):** exact width $\ge \Omega(2^{(2-\varepsilon)n/3}/\sqrt{n}) \approx \Omega(2^{0.66n}/\sqrt{n})$; $(1-\varepsilon)$-approximation width $\ge \Omega((1/\varepsilon)^{0.420})$.
- **Li–Liu (`0712.3348v2`, Dec 2007; *J. Comb. Optim.* 2010 `W2057373223`):** exact width $\ge \Omega(2^{(0.694-\varepsilon)n}/\sqrt{n})$ (optimizing $\binom{\beta n}{\gamma n}$ with $\beta + \gamma \le 1$, giving golden ratio $\varphi^n = 2^{0.69424\dots n}$).

## Candidate Solution (`PROOF.md`, verified by `verify.py`)

**Main Results (self-contained, elementary, unconditional):**
1. **Theorem 1 (Exact Simple Knapsack — optimal asymptotic exponent `1`):** For every integer $n \ge 2^{16} = 65{,}536$ and every integer $N \ge 4 n^{7/6} \cdot 3^n$, every adaptive BT algorithm solving Simple Knapsack $(n, N)$ has width (and hence running time) at least
   $$2^{\,n - 11 n^{2/3}} = 2^{(1 - o(1)) n},$$
   matching the trivial $2^n$ brute-force upper bound up to a $2^{O(n^{2/3})}$ factor (settling the optimal asymptotic exponential rate $\lim_{n\to\infty}\frac{1}{n}\log_2 W_{\mathrm{opt}}(n) = 1$, beating $\varphi^n \approx 2^{0.6942n}$).
2. **Theorem 2 ($(1-\varepsilon)$-approximation, exponent `log_3 2 ≈ 0.6309`):** As a direct corollary of Theorem 1, for every $\varepsilon \in \bigl(0,\, \lceil 4 \cdot 65536^{7/6} \cdot 3^{65536}\rceil^{-1}\bigr)$ and every $n \ge u(\varepsilon)$, any adaptive BT algorithm achieving approximation ratio $1 - \varepsilon$ on Simple Knapsack instances of size $n$ requires width at least $(1/\varepsilon)^{\log_3 2} \cdot 2^{-12(\log_3(1/\varepsilon))^{2/3}} = (1/\varepsilon)^{\log_3 2 - o(1)}$.
3. **Theorem 3 (Sharpened $(1-\varepsilon)$-approximation, exponent `1`):** Replacing $3^n$-difference deletion by a Markov subset-sum doubling deletion rule ($\eta = 2^{-12n^{2/3}}$, $U' = 2^{n + 12 n^{2/3}}$) shows that for every $n \ge 65{,}536$ and $N \ge 4 n^{7/6} \cdot 2^{n + 12 n^{2/3}}$, exact width is at least $2^{n - 11 n^{2/3} - 1}$, and consequently for every $\varepsilon \in \bigl(0,\, \lceil 4 \cdot 65536^{7/6} \cdot 2^{65536 + 12 \cdot 65536^{2/3}} \rceil^{-1}\bigr)$ and every $n \ge u'(\varepsilon)$, any $(1 - \varepsilon)$-approximation adaptive BT algorithm for Simple Knapsack instances of size $n$ requires width at least
   $$\frac{1}{\varepsilon} \cdot 2^{-25(\log_2(1/\varepsilon))^{2/3}} = \left(\frac{1}{\varepsilon}\right)^{1 - O((\log(1/\varepsilon))^{-1/3})},$$
   improving $(1/\varepsilon)^{0.315}$ (CCC 2005) and $(1/\varepsilon)^{0.420}$ (TAMC 2007) to exponent $1$. **(Note: Marchetti-Spaccamela's upper bound in ABBIIMP05 Thm 11 is $(1/\varepsilon)^2$; closing the exponent gap $[1, 2]$ for $(1-\varepsilon)$-approximation remains open.)**
4. **Theorem 4 (Semi-revocable acceptances — optimal asymptotic exponent `1`):** Even in the semi-revocable adaptive BT model (ABBIIMP05, Remark 2), every exact algorithm for Simple Knapsack $(n, N)$ ($n \ge 65{,}536$, $N \ge 4 n^{7/6} \cdot 3^n$) requires width at least
   $$2^{\,(1 - H_2(2 n^{-1/6})) n - 11 n^{2/3}} = 2^{n - O(n^{5/6} \log n)} = 2^{(1 - o(1)) n}.$$

**What remains open:** (i) The $(1-\varepsilon)$-approximation width exponent between $1$ (Theorem 3) and $2$ (Marchetti-Spaccamela, ABBIIMP05 Thm 11); (ii) lower-order $2^{o(n)}$ factors (e.g., $2^{n - O(\sqrt{n})}$ or $\Omega(2^n / \mathrm{poly}(n))$); and (iii) optimal exponents for **fully adaptive** BT (ABBIIMP05 Thm 31 gives $2^{\Omega(n)}$) and memoized BT.

## Gate 1 Novelty Receipt

- **Checked UTC:** `2026-12-12T02:08:24Z` – `2026-12-12T02:12:00Z` (Gate 2 PASS at `2026-12-12T02:45:30Z`, `notes/novelty-gate2.md`).
- **Local `targets/` check:** `0` duplicates.
- **Snapshot grep / `isitsolved`:** `0` hits for `0712.3348`, `cs/0606064`, `adaptive BT`.
- **OpenAlex:** `0712.3348` (`W2949373543`, 0 cites), journal 2010 `W2057373223` (5 cites, all metaheuristics/SAT), TAMC 2007 `W1891730074` (3 cites).
- Detailed receipts in `notes/novelty-gate1.md` and `notes/novelty-gate2.md`.
