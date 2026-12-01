# Proof of Kullmann–Zhao Conjecture `con:S2exact`: $\mathrm{FCH}(k) = S_2(k)$ for All $k \in \mathbb{N}$

This document proves **Conjecture `con:S2exact`** from Oliver Kullmann and Xishun Zhao, *Parameters for minimal unsatisfiability: Smarandache primitive numbers and full clauses* (`arXiv:1505.02318v2`, Section 8, `L2449–2451`):
$$\forall\, k \in \mathbb{N}, \qquad \mathrm{FCH}(k) = S_2(k).$$

Since Kullmann and Zhao already proved the lower bound $S_2(k) \le \mathrm{FCH}(k)$ for all $k \in \mathbb{N}$ in `Theorem thm:smalbfccon` (`arXiv:1505.02318v2`, `L2290–2297`), it suffices to prove the matching upper bound $\mathrm{FCH}(k) \le S_2(k)$ for all $k \in \mathbb{N}$.

---

## 1. Self-Contained Number-Theoretic Preliminaries

For every integer $m \in \mathbb{N}_0$, let $s_2(m)$ denote the binary digit sum (popcount) of $m$ (number of $1$-bits in the base-$2$ representation of $m$), and let $v_2(m!)$ be the $2$-adic valuation of $m!$ (largest $e \in \mathbb{N}_0$ such that $2^e \mid m!$).

1. **Minimal power-of-$2$ representation:** *If $M \in \mathbb{N}$ is written as a sum $M = \sum_{j=1}^t 2^{e_j}$ of $t$ non-negative integer powers of $2$, then $t \ge s_2(M)$.*
   *Proof.* While any two summands have equal exponent $e_i = e_j$, replace $2^{e_i} + 2^{e_j}$ by $2^{e_i + 1}$. Each step preserves the sum $M$ and strictly reduces the number of summands by $1$, so the process terminates at a representation of $M$ as a sum of distinct powers of $2$. By uniqueness of binary expansion, the terminal representation has $s_2(M)$ summands, whence $t \ge s_2(M)$. $\square$

2. **Bitwise complement popcount:** *For every $n \in \mathbb{N}$ and $1 \le f \le 2^n - 1$, $s_2(2^n - f) = n - s_2(f - 1)$.*
   *Proof.* Since $0 \le f - 1 \le 2^n - 2$, write $f - 1 = \sum_{b=0}^{n-1} c_b 2^b$ with $c_b \in \{0, 1\}$. Then
   $$2^n - f = (2^n - 1) - (f - 1) = \sum_{b=0}^{n-1} (1 - c_b) 2^b,$$
   so $s_2(2^n - f) = \sum_{b=0}^{n-1} (1 - c_b) = n - s_2(f - 1)$. $\square$

3. **Legendre's formula:** *For every $m \in \mathbb{N}_0$, $v_2(m!) = m - s_2(m)$.*
   *Proof.* Writing $m = \sum_{b \ge 0} c_b 2^b$ ($c_b \in \{0,1\}$),
   $$v_2(m!) = \sum_{j \ge 1} \left\lfloor \frac{m}{2^j} \right\rfloor = \sum_{j \ge 1} \sum_{b \ge j} c_b 2^{b - j} = \sum_{b \ge 1} c_b \sum_{j=1}^b 2^{b - j} = \sum_{b \ge 0} c_b (2^b - 1) = m - s_2(m). \quad \square$$

---

## 2. Proof of $\mathrm{FCH}(k) \le S_2(k)$

**Theorem 1.** *For every $k \in \mathbb{N}$ and every $F \in \mathcal{UHIT}_{\delta=k}$, we have $\mathrm{fc}(F) \le S_2(k)$. Consequently, $\mathrm{FCH}(k) \le S_2(k)$, and combined with Theorem `thm:smalbfccon` of `arXiv:1505.02318v2`, $\mathrm{FCH}(k) = S_2(k)$ for all $k \in \mathbb{N}$.*

*Proof.* Let $k \in \mathbb{N}$ and $F \in \mathcal{UHIT}_{\delta=k}$. Put $n := n(F) = |\mathrm{var}(F)| \in \mathbb{N}_0$, $c := c(F) = |F| = n + k$, and $f := \mathrm{fc}(F) = |F \cap A(\mathrm{var}(F))|$. Since $S_2(k) \ge k + 1 \ge 2$ (`Lemma lem:lbS'`, `L2321`, or directly $v_2(1!) = 0 < 1 \le k$ so $S_2(k) \ge 2$):

- **Trivial cases ($f = 0$ or $n = 0$):** If $f = 0$, then $f = 0 < S_2(k)$. If $n = 0$, then $F = \{\bot\}$, $k = 1$, and $f = 1 < 2 = S_2(1)$.

- **Full hypercube case ($n \ge 1$ and $f = 2^n$):** Since $|A(\mathrm{var}(F))| = 2^n$ and $\sum_{C \in F} 2^{-|C|} = 1$ (`L1891`), $F$ cannot contain any non-full clauses; hence $F = A(\mathrm{var}(F))$, $c = 2^n$, and $k = 2^n - n$. By Legendre's formula,
  $$v_2\big((2^n - 1)!\big) = (2^n - 1) - s_2(2^n - 1) = 2^n - 1 - n = k - 1 < k,$$
  while $v_2((2^n)!) = 2^n - 1 = k + n - 1 \ge k$. Thus $S_2(k) = 2^n = f$.

- **Main case ($n \ge 1$ and $1 \le f \le 2^n - 1$):** By the Kraft identity for unsatisfiable hitting clause-sets (`L1891`), $\sum_{C \in F} 2^{-|C|} = 1$. Multiplying through by $2^n$ and separating the $f$ full clauses (each of length $n$, contributing $2^{n-n} = 1$) from the $c - f = n + k - f$ non-full clauses (each of length $|C| \le n - 1$, contributing $2^{n - |C|}$ with $n - |C| \ge 1$) gives:
  $$\sum_{C \in F \setminus A(\mathrm{var}(F))} 2^{n - |C|} = 2^n - f.$$
  Since $2^n - f \ge 1$ is expressed as a sum of $t = n + k - f$ powers of $2$, applying (1) and (2) yields:
  $$n + k - f \ge s_2(2^n - f) = n - s_2(f - 1).$$
  Canceling $n$ and applying Legendre's formula (3) with $m = f - 1 \ge 0$, we obtain
  $$k \ge f - s_2(f - 1) = \big((f - 1) - s_2(f - 1)\big) + 1 = v_2\big((f - 1)!\big) + 1,$$
  and therefore
  $$v_2\big((f - 1)!\big) \le k - 1 < k.$$
  By `Definition def:smafac` (`L1980`), $S_2(k)$ is the **least** $m \in \mathbb{N}_0$ with $v_2(m!) \ge k$. Since $v_2((f - 1)!) < k$, it follows that $f - 1 < S_2(k)$, i.e., $f \le S_2(k)$.

Taking the maximum over all $F \in \mathcal{UHIT}_{\delta=k}$ gives $\mathrm{FCH}(k) \le S_2(k)$. Combined with `Theorem thm:smalbfccon` ($S_2(k) \le \mathrm{FCH}(k)$), we conclude $\mathrm{FCH}(k) = S_2(k)$ for all $k \in \mathbb{N}$. $\quad \blacksquare$
