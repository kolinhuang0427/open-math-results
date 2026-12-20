# Refutation of Guo–Zeng (2009/2010) Conjecture 7.7

**Target:** Victor J. W. Guo and Jiang Zeng, *"Factors of binomial sums from the Catalan triangle"*, `arXiv:0909.0307v2` (2009-09-30) / *J. Number Theory* **130**(1):172–186 (2010), `doi:10.1016/j.jnt.2009.07.005`, Section 7, **Conjecture 7.7** (L671–682, shared `[thm]` counter L19–27).

**Outcome:** **FALSE** unconditionally — disproved at $(n, r, s) = (6, 3, 4)$ and across the infinite family $n = 6$, all odd $r \ge 3$, and all even $s > r$.

---

## 1. Definitions and Predicted Congruence

For integers $n \ge 1$ and $1 \le k \le n$, the Catalan triangle entry (L83–84) is
$$B_{n,k} := \frac{k}{n}\binom{2n}{n-k} = \binom{2n-1}{n-k} - \binom{2n-1}{n-k-1} \in \mathbb{Z}_{>0}$$
(with $\binom{2n-1}{-1} := 0$). For integers $n, r, s \ge 1$, set
$$S(n, r, s) := \sum_{k=1}^n B_{n,k}^r\, B_{n+1,k}^s.$$

Conjecture 7.7 asserts that for all integers $n, r, s \ge 1$ with $r \not\equiv s \pmod 2$,
$$S(n, r, s) \equiv \begin{cases} \binom{2n}{n} 2^{\min\{r,s\}-1}, & \text{if } (r < s \text{ and } n = 2^a - 2^b \text{ for some } a > b \ge 1) \text{ or } (r > s \text{ and } n = 2^a - 1), \\ 0, & \text{otherwise,} \end{cases} \pmod{\binom{2n}{n} 2^{\min\{r,s\}}}.$$

---

## 2. Exact Values of $B_{6,k}$, $B_{7,k}$, and $\binom{12}{6}$

Direct computation gives, for $k = 1, \dots, 6$:

| $k$ | $B_{6,k} = \frac{k}{6}\binom{12}{6-k}$ | $2$-adic factorization of $B_{6,k}$ | $B_{7,k} = \frac{k}{7}\binom{14}{7-k}$ | $2$-adic factorization of $B_{7,k}$ |
|---:|---:|:---|---:|:---|
| $1$ | $132$ | $2^2 \cdot 33$ | $429$ | $2^0 \cdot 429$ |
| $2$ | $165$ | $2^0 \cdot 165$ | $572$ | $2^2 \cdot 143$ |
| $3$ | $110$ | $2^1 \cdot 55$ | $429$ | $2^0 \cdot 429$ |
| $4$ | $44$ | $2^2 \cdot 11$ | $208$ | $2^4 \cdot 13$ |
| $5$ | $10$ | $2^1 \cdot 5$ | $65$ | $2^0 \cdot 65$ |
| $6$ | $1$ | $2^0 \cdot 1$ | $12$ | $2^2 \cdot 3$ |

Moreover,
$$\binom{12}{6} = 924 = 2^2 \cdot 231.$$

---

## 3. Theorem: Infinite Family of Counterexamples at $n = 6$

**Theorem.** *For every odd integer $r \ge 3$ and every even integer $s > r$, the triple $(n, r, s) = (6, r, s)$ satisfies all hypotheses of Conjecture 7.7 (with $6 = 2^3 - 2^1$, $a = 3 > b = 1 \ge 1$, $r < s$, and $r \not\equiv s \pmod 2$), yet*
$$2^{r+2} \mid S(6, r, s),$$
*contradicting the conjectured congruence*
$$S(6, r, s) \equiv \binom{12}{6} 2^{r-1} \pmod{\binom{12}{6} 2^r}.$$

*Proof.* Let $r \ge 3$ be odd and $s > r$ be even (so $s \ge r + 1$). Note that $\min\{r, s\} = r$. We compute the $2$-adic valuation $v_2(T_k)$ of each summand $T_k := B_{6,k}^r B_{7,k}^s$ ($1 \le k \le 6$) from the table in §2:

- $k = 1$: $v_2(T_1) = 2r \ge r + 3 > r + 2$ (since $r \ge 3$).
- $k = 2$: $v_2(T_2) = 2s \ge 2(r + 1) = 2r + 2 \ge r + 5 > r + 2$.
- $k = 4$: $v_2(T_4) = 2r + 4s > r + 2$.
- $k = 6$: $v_2(T_6) = 2s \ge 2r + 2 \ge r + 5 > r + 2$.

Hence $T_1 + T_2 + T_4 + T_6 \equiv 0 \pmod{2^{r+2}}$.

For the remaining two terms $k = 3$ and $k = 5$, we have $v_2(T_3) = v_2(T_5) = r$, and
$$T_3 + T_5 = 2^r \bigl(55^r \cdot 429^s + 5^r \cdot 65^s\bigr).$$
Modulo $4$, we have $55 \equiv 3 \equiv -1$, $429 \equiv 1$, $5 \equiv 1$, and $65 \equiv 1$. Because $r$ is odd,
$$55^r \cdot 429^s + 5^r \cdot 65^s \equiv (-1)^r \cdot 1^s + 1^r \cdot 1^s = -1 + 1 = 0 \pmod{4}.$$
Therefore $2^{r+2} \mid (T_3 + T_5)$, and consequently
$$S(6, r, s) = (T_1 + T_2 + T_4 + T_6) + (T_3 + T_5) \equiv 0 \pmod{2^{r+2}}.$$

On the other hand, since $\binom{12}{6} = 2^2 \cdot 231$, the modulus in Conjecture 7.7 is $\binom{12}{6} 2^r = 2^{r+2} \cdot 231$, which is divisible by $2^{r+2}$, while the conjectured residue is $\binom{12}{6} 2^{r-1} = 2^{r+1} \cdot 231 \equiv 2^{r+1} \pmod{2^{r+2}}$. Thus Conjecture 7.7 would force $S(6, r, s) \equiv 2^{r+1} \pmod{2^{r+2}}$, contradicting $S(6, r, s) \equiv 0 \pmod{2^{r+2}}$. $\square$

---

## 4. Minimal Concrete Witness: $(n, r, s) = (6, 3, 4)$

At $(n, r, s) = (6, 3, 4)$:
- $T_1 = 132^3 \cdot 429^4 = 77{,}902{,}422{,}391{,}430{,}208$,
- $T_2 = 165^3 \cdot 572^4 = 480{,}879{,}150{,}564{,}384{,}000$,
- $T_3 = 110^3 \cdot 429^4 = 45{,}082{,}420{,}365{,}411{,}000$,
- $T_4 = 44^3 \cdot 208^4 = 159{,}445{,}170{,}520{,}064$,
- $T_5 = 10^3 \cdot 65^4 = 17{,}850{,}625{,}000$,
- $T_6 = 1^3 \cdot 12^4 = 20{,}736$.

Their sum is
$$S(6, 3, 4) = 604{,}023{,}456{,}342{,}391{,}008 = 81{,}713{,}129{,}916{,}449 \cdot 7392,$$
where $\binom{12}{6} 2^3 = 924 \cdot 8 = 7392$ and $\binom{12}{6} 2^2 = 924 \cdot 4 = 3696$. Thus
$$S(6, 3, 4) \equiv 0 \not\equiv 3696 \pmod{7392},$$
refuting Conjecture 7.7 unconditionally. (Remark: the same failure occurs at $(12, 3, 4)$ and $(14, 3, 4)$, both verified in `verify.py`.)

---

## 5. Non-Claims

- We do not claim a complete characterization of all counterexample triples $(n, r, s)$ to Conjecture 7.7, nor do we address the $r > s$ branch of Conjecture 7.7 or the $r = 1$ cases of the $r < s$ branch (note that for $r = 1$, $v_2(T_1) = 2 = r + 1 < r + 2$, so the cancellation between $T_3$ and $T_5$ does not kill the leading $2$-adic term).
- Other conjectures in `arXiv:0909.0307v2` Section 7 (`7.1`–`7.6`, `7.8`, `7.9`) are outside the scope of this target.
- This proof is verified programmatically in `verify.py` (pure stdlib, exact integer arithmetic, zero floats) and audited internally, not peer-reviewed or Lean 4 formalized.
