# Counterexample to Zan Pan (2010) Conjecture `conj:mu`

Conjecture `\label{conj:mu}` in Zan Pan, *"The Multiple Permutation Problem and Some Conjectures"*, `arXiv:1007.4663v1` (Section *Other Topics*, `multiple_permutation.tex` L288–299), is **FALSE** — already at $n = 7$ (the smallest order admitting any non-trivial Langford pairings beyond the 2 unique reversal pairs at $n = 3, 4$).

## Explicit Counterexample ($n = 7$)

Consider the length-$14$ sequence
$$\mathcal{S} = (7, 3, 1, 6, 1, 3, 4, 5, 7, 2, 6, 4, 2, 5).$$

### 1. Validity as a solution to $(2, 7)$
Each integer $k \in \{1, \dots, 7\}$ occurs exactly twice, at 1-indexed positions $\theta_k$ and $\theta_k + k + 1$:

| $k$ | $\theta_k$ | $\theta_k + k + 1$ | Span $[\theta_k, \theta_k + k + 1]$ |
|---:|---:|---:|---|
| 1 | 3 | 5 | $[3, 5]$ |
| 2 | 10 | 13 | $[10, 13]$ |
| 3 | 2 | 6 | $[2, 6]$ |
| 4 | 7 | 12 | $[7, 12]$ |
| 5 | 8 | 14 | $[8, 14]$ |
| 6 | 4 | 11 | $[4, 11]$ |
| 7 | 1 | 9 | $[1, 9]$ |

### 2. Its $\mu$-sequence
Counting $\mu_i = |\{k \in \{1, \dots, 7\} : \theta_k \le i \le \theta_k + k + 1\}|$ for $i = 1, \dots, 14$:

| $i$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $s_i$ | 7 | 3 | 1 | 6 | 1 | 3 | 4 | 5 | 7 | 2 | 6 | 4 | 2 | 5 |
| $\mu_i$ | **1** | **2** | **3** | **4** | **4** | **3** | **3** | **4** | **4** | **4** | **4** | **3** | **2** | **1** |

- Weight check: $\sum_{i=1}^{14} \mu_i = 1+2+3+4+4+3+3+4+4+4+4+3+2+1 = 42 = \frac{1}{2}(7^2 + 5 \cdot 7)$.
- **Fails unimodality:** $\mu_5 = 4 > 3 = \mu_6$ and $\mu_7 = 3 < 4 = \mu_8$ (strict dip between two plateaus of height $4$).
- **Fails claimed peak value:** $\max_{1 \le i \le 14} \mu_i = 4 \ne 5 = \lfloor (7 + 3)/2 \rfloor$ (so no $i \le 14$, let alone $i \le 7$, attains $\mu_i = 5$).

## Additional Counterexamples at $n = 8$ (showing peak can also exceed $\lfloor(n+3)/2\rfloor$)

- **Peak too large:** $\mathcal{S}' = (8, 4, 5, 7, 2, 6, 4, 2, 5, 8, 3, 7, 6, 1, 3, 1)$ has $\mu = (1, 2, 3, 4, 5, 6, 6, 5, 4, 3, 3, 3, 2, 2, 2, 1)$, so $\max_i \mu_i = 6 > 5 = \lfloor (8+3)/2 \rfloor$.
- **Non-unimodal:** $\mathcal{S}'' = (8, 3, 7, 2, 6, 3, 2, 4, 5, 8, 7, 6, 4, 1, 5, 1)$ has $\mu = (1, 2, 3, 4, 5, 5, 4, 4, 5, 5, 4, 3, 2, 2, 2, 1)$.

Verification script: [verify.py](file:///Users/kolin/Documents/open-math/targets/pan-1007.4663-langford-mu-unimodal/verify.py) (pure stdlib, exact integers, zero floats/true divisions `/`/exponentiations; 2 exact integer floor divisions `// 2` at L43/L49).
