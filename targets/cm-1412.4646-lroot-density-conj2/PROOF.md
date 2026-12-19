# Counterexample to Crochemore–Mercas Conjecture 2 (`arXiv:1412.4646v3`, L838–843)

**Target:** Maxime Crochemore and Robert Mercaş, *"On the density of Lyndon roots in factors"*, `arXiv:1412.4646v1` (15 Dec 2014) / `arXiv:1412.4646v3` (23 Dec 2015) / *Theoretical Computer Science* **656**, Part B (2016), pp. 234–240 (`doi:10.1016/j.tcs.2016.02.015`, `hal-01806282`), **Conjecture 2** (`runs_Lroots_arxiv.tex` L838–843; informal claim L562–564).

---

## 1. Definitions (following `arXiv:1412.4646v3`)

Fix a totally ordered alphabet $(\Sigma, <)$ and a finite word $w = w[0 \dd n - 1] \in \Sigma^n$.

1. **Period:** A positive integer $p$ is a *period* of a factor $w[l \dd r]$ if $w[k] = w[k + p]$ for all $l \le k \le r - p$. Its *smallest period* is $\operatorname{per}(w[l \dd r])$.
2. **Run:** A *run* (maximal periodicity) in $w$ is an interval $[l \dd r] \subseteq [0 \dd n - 1]$ with smallest period $p = \operatorname{per}(w[l \dd r])$ such that:
   - $r - l + 1 \ge 2p$ (at least two full periods),
   - *(left maximality)* $l = 0$ or $w[l - 1] \neq w[l - 1 + p]$,
   - *(right maximality)* $r = n - 1$ or $w[r + 1] \neq w[r + 1 - p]$.
   *(Equivalently, $w[l \dd l + p - 1]$ is primitive, $w[l \dd r]$ has period $p$ and length $\ge 2p$, and neither boundary can be extended with period $p$.)*
3. **Lyndon word:** A non-empty word $u$ is a *Lyndon word* (under $<$) if $u$ is strictly lexicographically smaller than all its proper non-empty cyclic rotations (equivalently, strictly smaller than all its proper non-empty suffixes).
4. **$\mathrm{Lroot}$ of a run:** For a run $R = [l \dd r]$ with smallest period $p$, since $r - l + 1 \ge 2p$, the factor $w[l \dd r]$ contains every cyclic rotation of the primitive word $w[l \dd l + p - 1]$; since a primitive word has a unique rotation that is Lyndon, there is a unique smallest index $a \in [l \dd l + p - 1]$ such that $w[a \dd a + p - 1]$ is a Lyndon word. The interval $[a \dd a + p - 1]$ is the **$\mathrm{Lroot}$** associated with $R$.
   - We say an $\mathrm{Lroot}$ $[a \dd b]$ is *included in* an interval $[i \dd j]$ if $i \le a \le b \le j$.

*(Note on `Conjecture 2`: `runs_Lroots_arxiv.tex` L838–843 states that for any word and any interval of length $\ell > 0$, the number of run $\mathrm{Lroot}$s included in the interval is at most $\ell$, and the maximum $\ell$ is obtained **only** when the factor is of the form $a(ab)^{(\ell-2)/2}b$ for $\ell > 3$ and letters $a < b$. The same uniqueness claim appears informally at L562–564: "factors associated with intervals of length at least $4$ containing the maximal number of $\mathrm{Lroot}$s are of the form $a(ab)^+b$ for two different letters $a$ and $b$.")*

---

## 2. Explicit Counterexample

Take the binary alphabet $\Sigma = \{a, b\}$ with $a < b$ (equivalently $\{0, 1\}$ with $0 < 1$), and define the **$23$-letter word**

$$w \;=\; \texttt{ababbabaababbababbababb} \;=\; \texttt{0101101\,00101101\,01101011}.$$

Indexed from $0$ to $22$:

| Index | 0 | 1 | 2 | 3 | 4 | 5 | 6 | **7** | **8** | **9** | **10** | **11** | **12** | **13** | **14** | 15 | 16 | 17 | 18 | 19 | 20 | 21 | 22 |
|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|:---:|
| $w$ (`0/1`) | 0 | 1 | 0 | 1 | 1 | 0 | 1 | **0** | **0** | **1** | **0** | **1** | **1** | **0** | **1** | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 1 |
| $w$ (`a/b`) | a | b | a | b | b | a | b | **a** | **a** | **b** | **a** | **b** | **b** | **a** | **b** | a | b | b | a | b | a | b | b |

Consider the interval $[i \dd j] = [7 \dd 14]$ of length $\ell = 14 - 7 + 1 = 8 > 3$. Its factor is:

$$w[7 \dd 14] \;=\; \texttt{aababbab} \;=\; \texttt{00101101}.$$

---

## 3. Theorem (Disproof of Conjecture 2)

**Theorem.** In the $23$-letter binary word $w = \texttt{01011010010110101101011}$ over $\{0, 1\}$ with $0 < 1$:
1. The interval $[7 \dd 14]$ of length $\ell = 8$ contains **exactly $8$** run $\mathrm{Lroot}$s of $w$.
2. The factor $w[7 \dd 14] = \texttt{00101101}$ is **not** of the form $c(cd)^{(\ell-2)/2}d = c(cd)^3d$ for any letters $c, d$ with $c < d$ (in fact, not for any $c, d$ at all).
3. Consequently, **Conjecture 2** of Crochemore and Mercaş (`arXiv:1412.4646v3`, L838–843) and its informal counterpart (L562–564) are **false**.

### Proof

**Part 1 (All $8$ runs and their $\mathrm{Lroot}$s inside $[7 \dd 14]$).**

The table below lists $8$ distinct runs $R_1, \dots, R_8$ in $w$:

| # | Run $[l \dd r]$ | Len | $p$ | Factor $w[l \dd r]$ | Left max. | Right max. | $\mathrm{Lroot}$ $[a \dd b]$ | $w[a \dd b]$ | Earlier copies in $[l \dd a - 1]$ |
|:---:|:---:|:---:|:---:|---|---|---|---|---|---|
| $R_1$ | $[7 \dd 8]$ | $2$ | $1$ | `00` | $w[6]=1 \neq 0=w[7]$ | $w[9]=1 \neq 0=w[8]$ | $[7 \dd 7]$ | `0` | none ($l=a$) |
| $R_2$ | $[11 \dd 12]$ | $2$ | $1$ | `11` | $w[10]=0 \neq 1=w[11]$ | $w[13]=0 \neq 1=w[12]$ | $[11 \dd 11]$ | `1` | none ($l=a$) |
| $R_3$ | $[8 \dd 11]$ | $4$ | $2$ | `0101` | $w[7]=0 \neq 1=w[9]$ | $w[12]=1 \neq 0=w[10]$ | $[8 \dd 9]$ | `01` | none ($l=a$) |
| $R_4$ | $[12 \dd 16]$ | $5$ | $2$ | `10101` | $w[11]=1 \neq 0=w[13]$ | $w[17]=1 \neq 0=w[15]$ | $[13 \dd 14]$ | `01` | $w[12..13]=\texttt{10}\neq\texttt{01}$ |
| $R_5$ | $[5 \dd 10]$ | $6$ | $3$ | `010010` | $w[4]=1 \neq 0=w[7]$ | $w[11]=1 \neq 0=w[8]$ | $[7 \dd 9]$ | `001` | `010`, `100` $\neq\texttt{001}$ |
| $R_6$ | $[9 \dd 14]$ | $6$ | $3$ | `101101` | $w[8]=0 \neq 1=w[11]$ | $w[15]=0 \neq 1=w[12]$ | $[10 \dd 12]$ | `011` | `101` $\neq\texttt{011}$ |
| $R_7$ | $[8 \dd 22]$ | $15$ | $5$ | `(01011)^3` | $w[7]=0 \neq 1=w[12]$ | $r=22=n-1$ | $[8 \dd 12]$ | `01011` | none ($l=a$) |
| $R_8$ | $[0 \dd 15]$ | $16$ | $8$ | `(01011010)^2` | $l=0$ | $w[16]=1 \neq 0=w[8]$ | $[7 \dd 14]$ | `00101101` | see below |

We verify each requirement explicitly by hand:

1. **Periodicity & length $\ge 2p$:**
   - $R_1$: $w[7..8] = \texttt{0}^2$ (len $2 = 2\cdot 1$).
   - $R_2$: $w[11..12] = \texttt{1}^2$ (len $2 = 2\cdot 1$).
   - $R_3$: $w[8..11] = (\texttt{01})^2$ (len $4 = 2\cdot 2$).
   - $R_4$: $w[12..16] = (\texttt{10})^2\texttt{1}$ (len $5 \ge 4 = 2\cdot 2$).
   - $R_5$: $w[5..10] = (\texttt{010})^2$ (len $6 = 2\cdot 3$).
   - $R_6$: $w[9..14] = (\texttt{101})^2$ (len $6 = 2\cdot 3$).
   - $R_7$: $w[8..22] = (\texttt{01011})^3$ (len $15 \ge 10 = 2\cdot 5$).
   - $R_8$: $w[0..15] = (\texttt{01011010})^2$ (len $16 = 2\cdot 8$).

2. **Primitivity (hence $p$ is the *smallest* period of each run):**
   - $R_1, R_2$: $p = 1$ (always primitive).
   - $R_3, R_4$: $p = 2$, unit `01`/`10` has distinct letters, hence primitive.
   - $R_5, R_6$: $p = 3$ is prime and units `010`/`101` contain both `0` and `1`, hence primitive.
   - $R_7$: $p = 5$ is prime and unit `01011` contains both `0` and `1`, hence primitive.
   - $R_8$: $p = 8 = 2^3$, so the only maximal proper divisor is $4$; the unit `01011010` has first half `0101` $\neq$ second half `1010`, hence primitive.
   - Since each run has length $\ge 2p$, any smaller period $q < p$ would imply by the Fine–Wilf periodicity lemma (since $p + q < 2p \le r - l + 1$) that $\gcd(p, q) < p$ is a period, contradicting primitivity of the length-$p$ unit.

3. **Left and right maximality:** Verified character-by-character in the table above.

4. **Distinctness:** The $8$ runs are pairwise distinct intervals (in fact pairwise distinct pairs $([l \dd r], p)$, and pairwise distinct $\mathrm{Lroot}$ intervals $[a \dd b]$).

5. **Lyndon property of each $w[a \dd b]$ (under $0 < 1$):**
   - `0`, `1`: length $1$, trivially Lyndon.
   - `01`: only nontrivial rotation is `10 > 01`.
   - `001`: rotations are `010 > 001`, `100 > 001`.
   - `011`: rotations are `110 > 011`, `101 > 011`.
   - `01011`: rotations are `10110`, `01101`, `11010`, `10101`, all strictly $> \texttt{01011}$.
   - `00101101`: the unique rotation starting with `00` is itself (`00101101`); the other rotations are `01011010`, `10110100`, `01101001`, `11010010`, `10100101`, `01001011`, `10010110`, all strictly $> \texttt{00101101}$.

6. **Leftmost occurrence in $[l \dd r]$:**
   - $R_1, R_2, R_3, R_7$ have $a = l$.
   - $R_4$: $w[12..13] = \texttt{10} \neq \texttt{01}$.
   - $R_5$: $w[5..7] = \texttt{010}$, $w[6..8] = \texttt{100}$, both $\neq \texttt{001}$.
   - $R_6$: $w[9..11] = \texttt{101} \neq \texttt{011}$.
   - $R_8$: the $7$ length-$8$ factors starting at $s \in \{0, 1, 2, 3, 4, 5, 6\}$ are the $7$ nontrivial rotations of `01011010` (`01011010`, `10110100`, `01101001`, `11010010`, `10100101`, `01001011`, `10010110`), none of which equals `00101101` (since `00101101` is primitive and starts at $s = 7$).

7. **Containment in $[7 \dd 14]$:** All $8$ $\mathrm{Lroot}$ intervals $[7..7]$, $[11..11]$, $[8..9]$, $[13..14]$, $[7..9]$, $[10..12]$, $[8..12]$, $[7..14]$ satisfy $7 \le a \le b \le 14$.

Moreover, exhaustive run enumeration of $w$ (verified by `verify.py`) confirms there are no additional runs with $\mathrm{Lroot}$ in $[7 \dd 14]$ (and no interval in $w$ has strictly more than its length in $\mathrm{Lroot}$s), so $[7 \dd 14]$ contains **exactly $8$** run $\mathrm{Lroot}$s.

**Part 2 (Non-canonical form).**

For $\ell = 8$, the unique pattern $c(cd)^{(\ell-2)/2}d = c(cd)^3 d = ccdcdcd d$ ends with two identical letters $dd$ (and for $c = 0 < d = 1$ equals `00101011`). Our factor $w[7 \dd 14] = \texttt{00101101}$ ends with two distinct letters `01`, so it is not of the form $c(cd)^3 d$ for **any** two letters $c, d$ (under either ordering $0 < 1$ or $1 < 0$).

Hence Conjecture 2 (`arXiv:1412.4646v3`, L838–843) and its informal counterpart (L562–564) are false. $\blacksquare$

---

## 4. Additional Remarks

1. **Lyndon property:** $w[7 \dd 14] = \texttt{00101101}$ is itself a Lyndon word (consistent with Remark `rem:interv` of `arXiv:1412.4646v3`).
2. **Comparison with the canonical length-$8$ word:** On the binary alphabet, the paper's canonical factor of length $8$ is `00101011` (`aabababb`), realized e.g. in `010101001010110101011` (from Proposition `prop:lower` with $k = 3$). Our witness `00101101` (`aababbab`) is a genuinely distinct equality witness (not a letter relabeling or reversal).
3. **Conjecture 1 unaffected:** Notice `00101101` achieves equality ($8 = 8$), not a strict violation ($> 8$). The weaker upper-bound conjecture (`\label{pr:rep}`, L469–473: every interval of length $\ell$ has $\le \ell$ run $\mathrm{Lroot}$s) remains open.
4. **Exhaustive check of smaller lengths (note):** Over binary $\{0, 1\}$, an exact Z3 SMT search found no non-canonical equality witnesses for $\ell \in \{5, 6, 7\}$ (and $\ell = 9, 10$), whereas `ell = 8` yielded $w$ above (`verify.py` independently verifies all binary words up to length $12$ have zero non-canonical equalities of length $\ell \ge 4$ and zero intervals exceeding $\ell$). Note we do **not** claim $\ell = 8$ is globally minimal over all alphabets or all lengths $n$ — only that $w$ is an explicit unconditional counterexample to Conjecture 2.
5. **Reproducibility:** Run `.venv/bin/python -B -W error -u targets/cm-1412.4646-lroot-density-conj2/verify.py`.
