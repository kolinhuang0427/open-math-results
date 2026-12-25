# Counterexample to Conjecture 11 of Smith (*EJC* 21(2), 2014, #P2.11)

**Claim refuted:** Conjecture 11 of Jason P. Smith, *On the Möbius Function of Permutations With One Descent*, *The Electronic Journal of Combinatorics* **21**(2) (2014), Paper `#P2.11` (`doi:10.37236/3559`; `arXiv:1306.5926v3`), §5.2, pp. 16–17, proposes a closed-form formula for $\mu(M_m, \pi)$ in the permutation pattern poset for every $\pi \in \mathcal{P}_0^n \cup \mathcal{P}_1^n$ and $M_m = 2\,4\,\cdots\,(2m)\,1\,3\,\cdots\,(2m-1)$.

**Summary:** Under the literal statement of Conjecture 11 (VoR §5.2, pp. 16–17), the formula agrees on all $98{,}256$ intervals $[M_m, \pi]$ with $\pi \in \mathcal{P}_1^n$ and $6 \le n \le 14$ (explaining why Smith's computer check for $m < 6, n < 12$ passed), and **first fails at $n = 15, m = 3$** ($48$ failures out of $114{,}688$ intervals). In addition, **the author's own worked Example 12 (VoR p. 18, $(m, n) = (4, 28)$) is itself false**: Conjecture 11 outputs **$+73$**, whereas the true Möbius value is **$+106$**.

All claims below are verified in exact pure-integer arithmetic by [verify.py](verify.py).

---

## 1. Primary Witness 1: Example 12 (`(m, n) = (4, 28)`, VoR p. 18)

Let $m = 4$, $n = 28$, $M_4 = 2\,4\,6\,8\,1\,3\,5\,7$, and
$$\pi = 2\,4\,6\,7\,9\,12\,14\,16\,18\,21\,23\,24\,26\,28\,1\,3\,5\,8\,10\,11\,13\,15\,17\,19\,20\,22\,25\,27.$$

- $\pi$ has exactly one descent ($28 > 1$, between positions $14$ and $15$), so $\pi \in \mathcal{P}_1^{28}$.
- $\pi_1 = 2 \neq 1$, $\pi_{28} = 27 \neq 28$, so $\pi$ does not begin with $12$ or end with $27\,28$; its adjacencies are $(6,7)$, $(23,24)$ (left of descent) and $(10,11)$, $(19,20)$ (right of descent), so there is no triple adjacency and $a = 4$.
- Notice there are **no zero entries** anywhere in $\hat{J}$, $\pi_1 \neq 1$, $\pi_{28} \neq 28$, $t = 0$, $\hat{n} = 28$, and $i_0 = -1$ matches both the definition in §5.2 (p. 16) and the worked calculation in Example 12 (p. 18).

### 1a. Value predicted by Conjecture 11 (`+73`)

Reproducing Example 12 (*EJC* **21**(2), 2014, §5.2, p. 18):
- $A = \{-1, 6, 10, 19, 23, 29\}$ (sides `L, L, R, R, L, R`), $\hat{J} = \{2, 1, 3, 1, 2\}$, $s = 9$.
- Before trimming: $j^a = \{2, 3\}$, $j^b = \{1, 1, 2\}$.
- After trimming: $\max_{j^a} = 3$ removed, $j^a = \{2\}$, $j^b = \{2, 1, 1\}$, $\epsilon = 3 - 2 = 1$, $\alpha = 1$, $\beta = 3$.
- $\lambda = \lceil 28/2 \rceil + 4 - \lceil 20/2 \rceil + 3 - 0 = 11$, $\sigma = 8 - 8 + 3 = 3$.
- Formula (VoR p. 18):
  $$165 - 36 - 21 - 10 - 3 - 6 - 4 - 8 - 6 - 1 + 1 + 1 + 1 = 73,$$
  and $n = 28$ is even, so Conjecture 11 predicts **$\mu(M_4, \pi) = +73$**.

### 1b. Exact proof that $\mu(M_4, \pi) = +106$

**Lemma (Order isomorphism on $\mathcal{P}_1$).** For any $\tau \in \mathcal{P}_1^k$ with unique descent at position $d$, let $L(\tau) = \{\tau_1, \ldots, \tau_d\}$, $R(\tau) = \{\tau_{d+1}, \ldots, \tau_k\}$, and define $w(\tau) \in \{0,1\}^k$ by $w(\tau)_v = 0$ if $v \in L(\tau)$ and $1$ if $v \in R(\tau)$. Then $w$ is a poset isomorphism from $(\mathcal{P}_1, \le)$ (pattern containment) onto $\{w \in \{0,1\}^* : w \text{ contains } 10\}$ (subword order).

*Proof.* Every $\tau \in \mathcal{P}_1$ is the concatenation of the sorted set $L(\tau)$ followed by the sorted set $R(\tau)$, with $\max L(\tau) > \min R(\tau)$ (equivalently, some $1$ precedes some $0$ in $w(\tau)$). The unique descent uniquely determines $(L(\tau), R(\tau))$, so $w$ is a bijection. If $S \subseteq \{1, \ldots, k\}$ induces a pattern $\sigma \in \mathcal{P}_1$ in $\tau$, then the induced permutation concatenates $S \cap L(\tau)$ (increasing) and $S \cap R(\tau)$ (increasing); since $\sigma$ has a descent, both parts are nonempty and the unique descent of $\sigma$ separates them, so the standardized pattern equals $\sigma$ iff $w(\tau)|_S = w(\sigma)$. $\square$

In particular, for any $m \ge 1$ and $\pi \in \mathcal{P}_1^n$, every $\tau \in [M_m, \pi]$ lies in $\mathcal{P}_1$ (it has at least one descent since $M_m \le \tau$ and at most one since $\tau \le \pi$), so
$$\mu_{\mathcal{P}}(M_m, \pi) = \mu_{\mathrm{sub}}\!\bigl((10)^m,\, w(\pi)\bigr).$$

**Theorem (Björner 1990).** In the subword order on $\{0,1\}^*$, $\mu_{\mathrm{sub}}(u, w) = (-1)^{|w|-|u|} \cdot N(u, w)$, where $N(u, w)$ is the number of *normal embeddings* of $u$ into $w$, i.e., subsets $S \subseteq \{1, \ldots, |w|\}$ with $w|_S = u$ such that every skipped index $i \notin S$ is the first index of a maximal constant run of $w$ ($i = 1$ or $w_{i-1} \neq w_i$). *(Equivalently, requiring every skipped index to be the last index of a maximal constant run — obtained by reversing both words — yields the same count $N(u, w)$.)*

*Reference:* A. Björner, *The Möbius function of subword order*, in *Invariant Theory and Tableaux* (D. Stanton, ed.), *IMA Vol. Math. Appl.* **19**, Springer, New York, 1990, pp. 118–124.

*(Independently verified in [verify.py](verify.py) against full-interval Möbius inversion on all $2{,}058$ pairs with $|w| \le 6$, all $382$ intervals with $u = 1010, |w| = 9$, and directly on the raw permutation-pattern poset for all three $n = 15$ witnesses below.)*

**Exact 5-case hand count for Example 12:**
- $w(M_4) = (10)^4$ (length $8$), and
  $$w(\pi) = 1\,0\,1\,0\,1\,00\,1\,0\,11\,0\,1\,0\,1\,0\,1\,0\,11\,0\,1\,00\,1\,0\,1\,0$$
  consists of $24$ maximal runs indexed $r \in \{0, 1, \ldots, 23\}$ (even $r$ are runs of $1$, odd $r$ are runs of $0$).
- The four runs of length $2$ are at indices $r \in \{5, 8, 16, 19\}$ (values `00, 11, 11, 00`).
- A normal embedding keeps either all copies or all-but-one copy of each run. Because $u = (10)^4$ contains no `00` or `11`, **every** run of length $2$ must skip its first copy and emit exactly $1$ letter, while each run of length $1$ emits $0$ or $1$ letter.
- Thus $N((10)^4, w(\pi))$ equals the number of $8$-element subsets $S \subseteq \{0, \ldots, 23\}$ that contain $\{5, 8, 16, 19\}$ and have strictly alternating parities `E, O, E, O, E, O, E, O`.
- The four forced indices `5(O), 8(E), 16(E), 19(O)` partition the remaining indices into five regions, choosing $(k_0, k_1, k_2, k_3, k_4)$ elements summing to $4$:
  - $R_0 = \{0,1,2,3,4\}$ (before `5(O)`): since $u_0 = 1$ (even parity), $k_0$ must be odd, starting and ending at `E`: $k_0 = 1$ ($\{0,2,4\}$: $3$ ways), $k_0 = 3$ ($\{012,014,034,234\}$: $4$ ways). ($k_0 = 0$ is impossible since the first forced index `5` is odd.)
  - $R_1 = \{6,7\}$ (between `5(O)` and `8(E)`): $k_1 = 0$ ($1$ way) or $k_1 = 2$ ($\{6,7\}$: $1$ way).
  - $R_2 = \{9,10,11,12,13,14,15\}$ (between `8(E)` and `16(E)`): odd $k_2$ starting and ending at `O`: $k_2 = 1$ ($\{9,11,13,15\}$: $4$ ways), $k_2 = 3$ ($\binom{3+3-1}{3} = 10$ ways, via $(a, b, c) \mapsto (a, b-1, c-2)$ into nondecreasing triples from $\{9, 11, 13\}$).
  - $R_3 = \{17,18\}$ (between `16(E)` and `19(O)`): $k_3 = 0$ ($1$ way) or $k_3 = 2$ ($\{17,18\}$: $1$ way).
  - $R_4 = \{20,21,22,23\}$ (after `19(O)`): $k_4 = 0$ ($1$ way), or even $k_4$ starting at `E` and ending at `O`: $k_4 = 2$ ($\{20\,21, 20\,23, 22\,23\}$: $3$ ways), $k_4 = 4$ ($1$ way).
- Summing all valid tuples $(k_0, k_1, k_2, k_3, k_4)$ with $\sum k_i = 4$:
  - $(1,0,1,0,2)$: $3 \cdot 1 \cdot 4 \cdot 1 \cdot 3 = 36$
  - $(1,0,1,2,0)$: $3 \cdot 1 \cdot 4 \cdot 1 \cdot 1 = 12$
  - $(1,0,3,0,0)$: $3 \cdot 1 \cdot 10 \cdot 1 \cdot 1 = 30$
  - $(1,2,1,0,0)$: $3 \cdot 1 \cdot 4 \cdot 1 \cdot 1 = 12$
  - $(3,0,1,0,0)$: $4 \cdot 1 \cdot 4 \cdot 1 \cdot 1 = 16$
- Total: $N((10)^4, w(\pi)) = 36 + 12 + 30 + 12 + 16 = 106$.
- Sign: $(-1)^{28 - 8} = +1$. Therefore **$\mu(M_4, \pi) = +106 \neq +73$**.

---

## 2. Primary Witness 2: Minimal-$n$ Counterexamples at $(m, n) = (3, 15)$

Exhaustive enumeration over all $\pi \in \mathcal{P}_1^n$ and all $m \ge 1$ with $M_m \le \pi$ gives $0$ mismatches for $6 \le n \le 14$ ($98{,}256$ intervals) and **$48$ mismatches at $n = 15$** ($114{,}688$ intervals). All three witnesses below are computed directly on the **raw permutation-pattern poset** (using standardization, without invoking Björner's theorem) and satisfy $\pi_1 = 2 \neq 1$, $\pi_{15} \neq 15$, no triple adjacency, $t = 0$, $\hat{n} = 15$, $a = 3$, $s = 4$, $j^a = \emptyset$ (after trimming), $\alpha = 0$, $\beta = 3$, $\epsilon = 0$, $\lambda = 6$, $\sigma = 3$:

| Witness | $\pi \in \mathcal{P}_1^{15}$ ($M_3 = 246135$) | $|[M_3, \pi]|$ | $j^b$ | Exact $\mu(M_3, \pi)$ | Conjecture 11 prediction |
|---|---|---|---|---|---|
| $\pi_A$ | `2 4 7 8 10 12 15 1 3 5 6 9 11 13 14` | $1036$ | $\{2, 2\}$ | **$-6$** | **$-5$** |
| $\pi_B$ | `2 4 7 9 11 12 14 15 1 3 5 6 8 10 13` | $958$ | $\{2, 2\}$ | **$-6$** | **$-5$** |
| $\pi_C$ | `2 5 7 9 11 12 14 15 1 3 4 6 8 10 13` | $958$ | $\{3, 1\}$ | **$-7$** | **$-6$** |

For $\pi_A, \pi_B$ ($j^b = \{2, 2\}$), Conjecture 11 evaluates $\binom{6}{3} - \bigl(\widehat{C}_2^4(0,4) + \widehat{C}_2^4(1,4) + \widehat{C}_2^4(2,4) + \widehat{C}_2^4(3,4)\bigr) - \widehat{C}_1^3(1,4) - \bigl(\widehat{C}_1^3(0,4) + \widehat{C}_1^3(1,4)\bigr) = 20 - (6+1+0+3) - 1 - (3+1) = 5$, predicting $-5$.
For $\pi_C$ ($j^b = \{3, 1\}$), Conjecture 11 evaluates $\binom{6}{3} - (6+1+0+3) - \bigl(\widehat{C}_1^3(1,4) + \widehat{C}_1^3(2,4)\bigr) - \widehat{C}_1^3(0,4) = 20 - 10 - (1+0) - 3 = 6$, predicting $-6$.

---

## 3. Robustness Against Alternative Readings of Minor Conventions

Every plausible alternative reading of the boundary conventions in §5.2 (pp. 16–17) — $i_0$, $\beta$ / $\epsilon$ relative to zero removal, and $k < s/2$ vs. $k \le s/2$ in $\widehat{C}$ — is independently refuted:

| Variant | Witness | Exact $\mu$ | Variant prediction |
|---|---|---|---|
| Literal (VoR §5.2, pp. 16–17) | Example 12 ($n=28, m=4$) | $+106$ | $+73$ |
| Flipped $i_0$ ($-1$ iff $\pi_1=1$) | $M_2 \le (2,5,7,1,3,4,6)$ ($n=7, m=2$, $|I|=14$) | $-3$ | $-4$ |
| Flipped $i_0$ | Example 12 ($n=28, m=4$) | $+106$ | $+73$ |
| $\beta$ after zero removal | $M_2 \le (2,3,6,7,1,4,5)$ ($n=7, m=2$, $|I|=8$) | $-1$ | $0$ |
| $\epsilon$ not zeroed when $j^b=\emptyset$ | $M_2 \le (3,5,8,10,12,1,2,4,6,7,9,11)$ ($n=12, m=2$, $|I|=330$) | $+6$ | $+7$ |
| $k \le s/2$ in $\widehat{C}$ | Example 12 ($n=28, m=4$) | $+106$ | $+73$ |
| $k \le s/2$ in $\widehat{C}$ | $\pi_A$ ($n=15, m=3$, $|I|=1036$) | $-6$ | $-5$ |

*(Note: on Example 12, **all five** variants produce $+73$, because $a=4$, there are no zeros in $\hat{J}$, $\pi_1 = 2 \neq 1$, $\pi_{28} = 27 \neq 28$, $s = 9$ is odd, and every term matches VoR p. 18 verbatim.)*

## Scope and Non-Claims

- **Disproved:** Conjecture 11 of *EJC* **21**(2) (2014), `#P2.11`, §5.2, p. 17 (along with the computed value in Example 12 on p. 18), for intervals $[M_m, \pi]$ in the permutation pattern poset.
- **Not affected:** Theorem 5 / Corollary 9 on $[1, \pi]$ and Conjecture 10 of §5.1 (pp. 15–16, proved in Smith's 2016 *Discrete Math.* follow-up) are unaffected.
- **Not claimed:** No corrected closed-form replacement formula for $\mu(M_m, \pi)$ is claimed here.

## 4. Verification

Run from this directory:
```bash
python3 -B -W error -u verify.py
```
Zero external dependencies; pure integer arithmetic (zero `float`, `complex`, `Decimal`, `Fraction`, `Div`, `FloorDiv`, `math`, or exponentiation; AST self-audited). Exits `0` and prints `AST_SELF_AUDIT=PASS` and `PASS`.
