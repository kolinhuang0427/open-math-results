# bazzi-nahas-tr13-034-modm-bias

- source: Louay Bazzi and Nagi Nahas, *"Small-bias is not enough to hit read-once CNF"*, `ECCC TR13-034` (March 3, 2013), §8 p. 18 (journal version: *Theory of Computing Systems* **60**(2):324–345, 2017, `doi:10.1007/s00224-016-9680-6`)
- status: reported
- owner: scout-4
- updated: 2026-12-12T02:32:30Z
- identifiers: ECCC TR13-034 §8; doi:10.1007/s00224-016-9680-6; Bazzi–Nahas; $(\delta, M)$-biased; read-once CNF; hitting set; $\pi$-symmetric $(d, \pi)$-wise independence

## Statement (quoted verbatim)

From `tools/.eccc_cache/TR13-034.txt` (ECCC TR13-034, 2013, §8, p. 18):

> *"A natural extension of the small bias property is from mod 2 to mod $M$ gates. Let $M \ge 2$ be an integer. Call a probability distribution $\mu$ on $\{0, 1\}^n$ $(\delta, M)$-biased [MZ09, LRTV09] if $|\mathbb{E}_{x \sim \mu} \xi_M^{\langle x, a \rangle} - \mathbb{E}_{x \in \{0, 1\}^n} \xi_M^{\langle x, a \rangle}| \le \delta$, for each nonzero $a \in \mathbb{Z}_M^n$, where $\mathbb{Z}_M$ is the additive group modulo $M$, $\xi_M = e^{2\pi i / M}$, and $\langle x, a \rangle = \sum_{i=1}^n x_i a_i$.*
>
> *Is the above extension of small bias enough to construct hitting sets for read-once CNF formulas? We believe that the answer is no.*
>
> *One way to verify this claim is to extend Corollary 5.3. Let $F$ be a read-once CNF formula with $m$ clauses each of size $c$. Consider the simple case when the probability of acceptance of the read-once CNF formula $F$ is $n^{-\Theta(1)}$, thus $c = \log m - \log \Theta(\log m)$. We established in Lemma 6.3 the existence of a $\pi$-symmetric $(d, \pi)$-wise independence distribution $\mu$ such that $d = \Theta(\log n)$ and no element in the support of $\mu$ satisfies $F$. In Corollary 5.3, we argued that since (i) $\mu$ is $\pi$-symmetric and (ii) $\mu$ is $(d, \pi)$-wise independent, then $\mu$ is $2^{-\Omega(\log^2 n)}$-biased.*
>
> *Conditions (i) and (ii) are not particularly related to mod 2 gates. Is $\mu$ a $(n^{-\omega(1)}, M)$-biased? for $M = O(1)$? for larger values of $M$? We believe that the answer is yes."*

## Resolution Summary

**Answer: `YES` to the bias question (for all $2 \le M \le 2^{0.20 c}$ across the entire `TR13-034` Theorem 1.4 parameter range $2^{-m^{0.3006}} \le p \le p_0$, and for all $2 \le M \le 2^{0.44 c} = n^{0.44 - o(1)}$ in the $p = n^{-\Theta(1)}$ regime) — and `NO` to constructing hitting sets for read-once CNFs from $(\delta, M)$-bias with $\delta = 1/\mathrm{poly}(n)$ (indeed even $\delta = 2^{-\Omega(\log^2 n)}$) across all such $M$.**

Our proof is completely elementary and avoids Krawtchouk polynomials entirely:
1. **Theorem 1 (General $\pi$-symmetric $(d, \pi)$-wise independent $\implies$ $(\delta, M)$-biased):** For any integers $m, c, d \ge 1$ with $2^c \ge 2$, any $\pi$-symmetric, $(d, \pi)$-wise independent distribution $\mu$ on $\{0, 1\}^{mc}$, any $t_0 \in [d + 1, m]$, any $m_0 \in [d + 1, \lfloor (t_0 - 1)/2 \rfloor]$, and any integer $M \ge 2$ with $M^2 \le (2^c - 1)/2$,
   $$\mathrm{bias}_M(\mu) \le \max\!\left\{\, 12 e t_0 \left(\frac{9 e t_0}{2^c}\right)^d,\;\; \left(\frac{m}{(m_0 - d)\, 2^c}\right)^d + 2 e^{-t_0 / M^2} \,\right\}.$$
   The proof splits the number $t = |\{i \in [m] : a^{(i)} \ne 0^c\}|$ of active clauses into three regimes:
   - $1 \le t \le d$: exact cancellation ($0$) by $(d, \pi)$-wise independence.
   - $d + 1 \le t \le t_0$: degree-$d$ inclusion-exclusion truncation in clause-unsatisfiedness indicators $I_i = \mathbf{1}[x|_{B_i} = 0^c]$, using $\mathbb{E}_\nu[\prod_{i \in S} I_i] \le \mathbb{E}_\nu[\prod_{i \in S'} I_i] = 2^{-cd}$ (valid for **all** $M \ge 2$ without any upper bound on $M$!).
   - $t > t_0$: direct single-coordinate cosine bound $\cos(\pi/M) \le 1 - 3/M^2$, Markov's inequality on $\binom{v}{d}$ for $v > m_0$, and $t - q > t/2$ with probability $1$ for $v \le m_0$.
2. **Corollary 2 (Full `TR13-034` §8 instantiation):**
   - For the entire `TR13-034` Lemma 6.3 / Corollary 7.1 range ($\beta = 0.43$, $200 \le m/2^c \le 2^{\beta c}$, $2^{c+1} \mid m$, $d = \lfloor m/(4 \cdot 2^c) \rfloor \ge 50$, sufficiently large $c$), setting $t_0 = \lfloor 2^{0.9 c} \rfloor$ and $m_0 = \lfloor (t_0 - 1)/2 \rfloor$ gives $\mathrm{bias}_M(\mu) \le 2^{-\Omega(c \cdot m / 2^c)} = 2^{-\Omega(\log m \log(1/p))}$ for **every** integer $2 \le M \le 2^{0.20 c}$ (which includes all $M = O(1)$ and polynomial $M$ up to $m^{0.13}$).
   - In the $p = n^{-\Theta(1)}$ regime ($m/2^c = K c$, $d = \lfloor K c / 4 \rfloor = \Theta(\log n)$), setting $t_0 = \lfloor 2^{0.9 c} \rfloor$ and $m_0 = \lfloor (t_0 - 1)/2 \rfloor$ gives $\mathrm{bias}_M(\mu) \le 2^{-\Omega(\log^2 n)}$ (hence $n^{-\omega(1)}$) for **every** integer $2 \le M \le 2^{0.44 c} = n^{0.44 - o(1)}$.
   - Combined with `TR13-034` Lemma 6.3 ($\mu(F_\pi = 1) = 0$), $(\delta, M)$-bias with $\delta = 2^{-\Omega(\log^2 n)}$ (and a fortiori $\delta = 1/\mathrm{poly}(n)$) does **not** suffice to hit read-once CNFs of acceptance probability $n^{-\Theta(1)}$, for any $2 \le M \le n^{0.44 - o(1)}$.

### What is not established

- Moduli $M > 2^{0.44 c}$ (for example, $M = \Theta(n)$ or $M = 2^n$) are not covered by Case 3 (note Case 2 still gives $2^{-\Omega(\log^2 n)}$ for all $a$ hitting at most $2^{0.9 c}$ clauses, for **arbitrary** $M \ge 2$).
- For existence of $\mu \in \mathcal{P}_d^{(m,c)}$ with $\mu(F_\pi = 1) = 0$, Corollary 2 cites `TR13-034` Lemma 6.3 directly (and assumes $2^{c+1} \mid m$ as in `TR13-034` footnote 5; the non-divisibility reduction follows `TR13-034` §7.2 + Appendix A).
- This proof is verified mathematically and numerically for finite instances; it does not check `TR13-034` Lemma 6.3 itself from scratch.
