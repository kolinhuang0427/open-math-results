---
source: "Jason P. Smith, On the Möbius Function of Permutations with One Descent, Electron. J. Combin. 21(2), 2014, #P2.11 (arXiv:1306.5926v3)"
status: reported
owner: scout-5
updated: "2026-12-25T13:57:00Z"
vor_url: "https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i2p11/pdf"
license: "EJC diamond-OA (author-retained copyright; arXiv non-exclusive distribution license 1.0)"
identifiers:
  - "arXiv:1306.5926"
  - "arXiv:1306.5926v3"
  - "10.48550/arXiv.1306.5926"
  - "10.37236/3559"
---

# Smith (*EJC* 21(2), 2014, #P2.11 / `arXiv:1306.5926v3`): Conjecture 11

## Source Metadata

- **Title:** *On the Möbius Function of Permutations With One Descent*
- **Author:** Jason P. Smith
- **Journal (VoR):** *The Electronic Journal of Combinatorics* **21**(2) (2014), Paper `#P2.11`, 19 pp., `doi:10.37236/3559` (Submitted July 8, 2013; Accepted April 3, 2014; Published April 16, 2014; diamond open access, author-retained copyright; no paywalled journal extension)
- **VoR PDF:** `https://www.combinatorics.org/ojs/index.php/eljc/article/download/v21i2p11/pdf` (landing page: `https://www.combinatorics.org/ojs/index.php/eljc/article/view/v21i2p11`)
- **Preprint:** `arXiv:1306.5926v3` (submitted June 25, 2013; v3 revised April 2, 2014; arXiv non-exclusive distribution license 1.0)
- **Follow-up checked:** Jason P. Smith, *Discrete Math.* **339**(1):118–126 (2016), `doi:10.1016/j.disc.2015.08.004` (`arXiv:1405.2560`), proves **Conjecture 10** (§5.1, pp. 15–16, on intervals $[\sigma, M_n]$ and $[\sigma, W_n]$) only; it does **not** settle or refute **Conjecture 11** (§5.2, pp. 16–17).

## Statement of Conjecture 11 and Example 12 (*EJC* 21(2), 2014, §5.2, pp. 16–18)

Here $M_m = 2\,4\,6\,\cdots\,(2m)\,1\,3\,5\,\cdots\,(2m-1)$ (§1, p. 2; §3, p. 4). In §5.2 (*The Möbius function on the interval $[M_m, \pi]$*, pp. 16–17), Smith defines the following statistics for $\pi \in \mathcal{P}_0^n \cup \mathcal{P}_1^n$:

- Let $a$ be the number of adjacencies in $\pi$.
- Set
  $$\hat{n} = \begin{cases} n - 1, & \text{if } \pi_n = n, \\ n, & \text{otherwise.} \end{cases}$$
- Let $A = \{i_1, \ldots, i_a\}$ be the ordered sequence of the values of the adjacencies in $\pi$. Also add to $A$ two phantom adjacencies $i_0$ and $i_{a+1}$ occurring before and after the descent, respectively, with values
  $$i_0 = \begin{cases} -1, & \text{if } \pi_1 \neq 1, \\ 0, & \text{otherwise,} \end{cases} \qquad i_{a+1} = \hat{n} + 1.$$
- Define the function
  $$\widehat{C}_\beta^\alpha(k, s) = \begin{cases} \binom{\alpha - 2k}{\beta}, & \text{if } 0 \le k < s/2, \\ \binom{\alpha - 2(s - k) + 1}{\beta}, & \text{if } s/2 \le k < s. \end{cases}$$
- Define the sequence $\hat{J} = \{\hat{j}_0, \ldots, \hat{j}_a\}$ where
  $$\hat{j}_k = \left\lfloor \frac{i_{k+1} - i_k - 2}{2} \right\rfloor.$$
- Split $\hat{J}$ into two sequences $j^a$ and $j^b$ by placing $\hat{j}_k \in j^a$ if $i_k$ and $i_{k+1}$ occur on the same side of the descent, and $\hat{j}_k \in j^b$ otherwise.
- Set $s = \sum_{t=0}^{a} \hat{j}_t$.
- Trim $j^a$ and $j^b$ as follows:
  1. If $j^a$ is empty, remove the largest element from $j^b$ and set $\epsilon = 0$.
  2. If $j^a$ is not empty, let $\max_{j^a}$ be the largest element in $j^a$, remove it from $j^a$, and set $\epsilon = \max_{j^a} - \sum_t j^a_t$.
  3. Set $\alpha = |j^a|$ and $\beta = |j^b|$.
  4. Remove all zero elements from both sequences; if this leaves $j^b$ empty, set $\epsilon = 0$.
  5. Sort $j^a$ into ascending order and $j^b$ into decreasing order.
- Define $s_\theta(\kappa, \tau) = \sum_{t=\kappa}^{\tau} j^\theta_t$.
- Set $\lambda = \lceil \hat{n}/2 \rceil + m - \lceil 5a/2 \rceil + \beta - t$ and $\sigma = 2m - 2a + \beta$, where
  $$t = \begin{cases} 1, & \text{if } \pi_1 = 1,\ n \text{ is even, and } \pi_n = n, \\ 1, & \text{if } \pi_1 = 1,\ n \text{ is odd, and } \pi_n \neq n, \\ 0, & \text{otherwise.} \end{cases}$$

> **Conjecture 11** (*EJC* **21**(2), 2014, §5.2, p. 17; checked by the author for $m < 6$ and $n < 12$). Consider the interval $[M_m, \pi]$ where $\pi \in \mathcal{P}_0^n \cup \mathcal{P}_1^n$ and $\lambda, \sigma, j^a, j^b, \epsilon, s, s_\theta$, and $\widehat{C}$ are as defined above. If $\pi$ begins with $12$, ends with $(n-1)n$, or contains a triple adjacency, then $\mu(M_m, \pi) = 0$; otherwise,
> $$|\mu(M_m, \pi)| = \binom{\lambda}{\sigma} - \sum_{\tau=0}^{|j^b|-1} \sum_{\gamma=0}^{\tau} \sum_{\omega=\tau-\gamma}^{j^b_\gamma + s_b(\tau+1,|j^b|-1)-1} \widehat{C}^{\lambda-\tau-2}_{\sigma-\tau-1}(\omega, s) + \sum_{\tau=0}^{|j^a|-1} \left[ \sum_{\gamma=1}^{j^a_\tau + s_a(0,\tau-1)} \widehat{C}^{\lambda-|j^b|-\tau}_{\sigma-|j^b|-\tau}(\gamma, s+1) + \sum_{\omega=1}^{\epsilon} \widehat{C}^{\lambda-|j^b|-\tau}_{\sigma-|j^b|-\tau}(\omega+1, s+1) \right].$$
> Also, the sign of $\mu$ is positive if and only if $n$ is even.

In **Example 12** (*EJC* **21**(2), 2014, §5.2, p. 18), Smith evaluates Conjecture 11 on
$$I = [2\,4\,6\,8\,1\,3\,5\,7,\; 2\,4\,6\,7\,9\,12\,14\,16\,18\,21\,23\,24\,26\,28\,1\,3\,5\,8\,10\,11\,13\,15\,17\,19\,20\,22\,25\,27],$$
extracting $a = 4$, $m = 4$, $\hat{n} = 28$, $A = \{-1, 6, 10, 19, 23, 29\}$, $\hat{J} = \{2, 1, 3, 1, 2\}$, pre-trim $j^a = \{2, 3\}$ and $j^b = \{1, 1, 2\}$, post-trim $j^a = \{2\}$, $j^b = \{2, 1, 1\}$, $\epsilon = 1$, $\alpha = 1$, $\beta = 3$, $s = 9$, $\lambda = 11$, $\sigma = 3$, and obtaining
$$165 - 36 - 21 - 10 - 3 - 6 - 4 - 8 - 6 - 1 + 1 + 1 + 1 = 73,$$
while noting: *"Whilst we cannot verify this is the correct value of the Möbius function on this interval..."*

## Outcome

**DISPROVED.** Under the literal statement of Conjecture 11 (VoR §5.2, pp. 16–17), all $98{,}256$ intervals $[M_m, \pi]$ with $\pi \in \mathcal{P}_1^n$ and $6 \le n \le 14$ agree (consistent with the author's computer check for $m < 6, n < 12$), and the **first counterexamples occur at $n = 15, m = 3$** ($48$ failures out of $114{,}688$ intervals). Moreover, the author's own worked **Example 12** (p. 18) at $(m, n) = (4, 28)$ is itself a zero-free counterexample, failing under **every** natural reading of the minor boundary rules ($i_0$, $\beta$, $\epsilon$, and $k < s/2$ vs. $k \le s/2$):

- **Example 12, $(m, n) = (4, 28)$:** $\pi = 2\,4\,6\,7\,9\,12\,14\,16\,18\,21\,23\,24\,26\,28\,1\,3\,5\,8\,10\,11\,13\,15\,17\,19\,20\,22\,25\,27$. Conjecture 11 (VoR p. 18) gives $\mu(M_4, \pi) = +73$, whereas the true Möbius value is **$\mu(M_4, \pi) = +106$** (proved via the exact $\mathcal{P}_1 \cong$ binary-subword isomorphism, Björner's 1990 normal-embedding theorem, and an explicit 5-case hand count $36 + 12 + 30 + 12 + 16 = 106$).
- **Minimal-$n$ witness $\pi_A$, $(m, n) = (3, 15)$:** $\pi_A = 2\,4\,7\,8\,10\,12\,15\,1\,3\,5\,6\,9\,11\,13\,14$. Raw permutation-pattern poset computation (`|I| = 1036`) gives **$\mu(M_3, \pi_A) = -6$**, whereas Conjecture 11 gives **$-5$**.
- **Minimal-$n$ witness $\pi_B$, $(m, n) = (3, 15)$:** $\pi_B = 2\,4\,7\,9\,11\,12\,14\,15\,1\,3\,5\,6\,8\,10\,13$. Raw poset computation (`|I| = 958`) gives **$\mu(M_3, \pi_B) = -6$**, whereas Conjecture 11 gives **$-5$**.
- **Minimal-$n$ witness $\pi_C$, $(m, n) = (3, 15)$:** $\pi_C = 2\,5\,7\,9\,11\,12\,14\,15\,1\,3\,4\,6\,8\,10\,13$. Raw poset computation (`|I| = 958`) gives **$\mu(M_3, \pi_C) = -7$**, whereas Conjecture 11 gives **$-6$** (and $-10$ under flipped $i_0$).

All alternative readings of $i_0$ (flipped sign), $\beta$ (counted after zero removal), $\epsilon$ (not zeroed when $j^b = \emptyset$), and $\widehat{C}$ ($k \le s/2$) are also refuted by exact witnesses verified in [COUNTEREXAMPLE.md](COUNTEREXAMPLE.md) and [verify.py](verify.py).

## Scope and Non-Claims

- **Disproved:** Conjecture 11 of *EJC* **21**(2) (2014), `#P2.11`, §5.2, p. 17 (including its worked Example 12 on p. 18), for intervals $[M_m, \pi]$ in the permutation pattern poset.
- **Not affected:** Theorem 5 / Corollary 9 on $[1, \pi]$ and Conjecture 10 of §5.1 (pp. 15–16, proved in Smith's 2016 *Discrete Math.* paper) are unaffected.
- **Not claimed:** No corrected closed-form replacement formula for $\mu(M_m, \pi)$ is proposed here.

## Literature & Novelty Check

- Prior literature check (Crossref, OpenAlex, Semantic Scholar, OpenCitations v2, DataCite, Zenodo, HAL, Figshare, GitHub, and web search) found no published disproof of Conjecture 11 of `doi:10.37236/3559`.
- Follow-ups inspected include Smith (`arXiv:1405.2560` / *Discrete Math.* **339**(1):118–126, 2016, which settles Conjecture 10 only), Smith's thesis (2015), *Adv. in Appl. Math.* **91** (2017, `doi:10.1016/j.aam.2017.06.002`), Brignall–Marchant (*Discrete Math.* 2018, `doi:10.1016/j.disc.2018.02.012`), Jelínek (*JCTA* 2019/2020, `doi:10.1016/j.jcta.2019.105121`), Jelínek–Marchant (`doi:10.1112/S0025579319000251`, `doi:10.37236/8554`), and Marchant's thesis (`doi:10.21954/OU.RO.00011477`). None disproves Conjecture 11.
