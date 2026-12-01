# Refutation of the Hansel–Krob One-Letter Factorization Question

## Summary

We refute the 1992 question / conjecture of Hansel and Krob (*Bull. EATCS* **48**, 1992, pp. 412–424), quoted verbatim in De Felice (`arXiv:1205.2310v2`, `main.tex` lines 166–169, 811–815, and 2008–2011; *Acta Informatica* **50**, 2013, pp. 381–402):

1. **Polynomial formulation (`L2008–2011`):** There exist $n \in \mathbb{N}$ and polynomials $P, Q \in \mathbb{Z}[a]$ with $P Q = 1 + a + \dots + a^n$ such that $P$ has all coefficients in $\{0, 1\}$, yet $Q$ does **not** have all coefficients in $\{0, 1\}$.
2. **One-letter code-factorization formulation (`L166–169`, `L811–815`):** For the finite maximal code $C = \{a^{12}\}$ over the one-letter alphabet $A = \{a\}$, there exists a factorization $(P_{\mathrm{code}}, S_{\mathrm{code}}) \in \mathbb{Z}[a]^2$ (i.e., $\underline{C} - 1 = a^{12} - 1 = P_{\mathrm{code}}(a - 1) S_{\mathrm{code}}$) in which $S_{\mathrm{code}}$ has coefficients in $\{0, 1\}$, yet $(P_{\mathrm{code}}, S_{\mathrm{code}})$ is **not** positive.

Moreover, $n = 11$ is the **unique smallest** counterexample, and it extends to an infinite family for all $n = 12m - 1$ ($m \ge 1$).

---

## 1. Explicit Minimal Counterexample ($n = 11$, $N = 12$)

Let $n = 11$ ($N = n + 1 = 12$) and define

$$
P(a) = 1 + a^2 + a^3 + a^5 \in \mathbb{Z}[a], \qquad
Q(a) = 1 + a - a^3 + a^5 + a^6 \in \mathbb{Z}[a].
$$

In cyclotomic factors ($\Phi_d$ denoting the $d$-th cyclotomic polynomial),

$$
P(a) = (1 + a^2)(1 + a^3) = \Phi_2(a)\,\Phi_4(a)\,\Phi_6(a), \qquad
Q(a) = (1 + a + a^2)(1 - a^2 + a^4) = \Phi_3(a)\,\Phi_{12}(a).
$$

### Verification of Conditions

1. **$P$ has coefficients in $\{0, 1\}$:** Its coefficient vector in degrees $0, \dots, 5$ is $(1, 0, 1, 1, 0, 1) \in \{0, 1\}^6$.
2. **Product identity:** Direct expansion gives
   $$
   \begin{aligned}
   P(a) Q(a)
   &= (1 + a^2 + a^3 + a^5)(1 + a - a^3 + a^5 + a^6) \\
   &= (1 + a - a^3 + a^5 + a^6)
      + (a^2 + a^3 - a^5 + a^7 + a^8) \\
   &\quad + (a^3 + a^4 - a^6 + a^8 + a^9)
      + (a^5 + a^6 - a^8 + a^{10} + a^{11}) \\
   &= 1 + a + a^2 + (1+1-1)a^3 + a^4 + (1-1+1)a^5 + (1-1+1)a^6 \\
   &\quad + a^7 + (1+1-1)a^8 + a^9 + a^{10} + a^{11} \\
   &= 1 + a + a^2 + a^3 + a^4 + a^5 + a^6 + a^7 + a^8 + a^9 + a^{10} + a^{11}.
   \end{aligned}
   $$
   Equivalently, $\Phi_2 \Phi_3 \Phi_4 \Phi_6 \Phi_{12} = (a^{12} - 1)/\Phi_1(a) = \sum_{i=0}^{11} a^i$.
3. **$Q$ fails the $\{0,1\}$ condition:** $[a^3]Q = -1 \notin \{0, 1\}$.
4. **Code-factorization formulation:** Over $A = \{a\}$, $C = \{a^{12}\}$ is a finite maximal code with characteristic polynomial $\underline{C} = a^{12}$ (`1205.2310v2`, lines 125–133, 151–156). Setting $P_{\mathrm{code}} = Q(a)$ and $S_{\mathrm{code}} = P(a)$ gives
   $$
   P_{\mathrm{code}}(a - 1) S_{\mathrm{code}} = Q(a)P(a)(a - 1) = (1 + a + \dots + a^{11})(a - 1) = a^{12} - 1 = \underline{C} - 1.
   $$
   Thus $(P_{\mathrm{code}}, S_{\mathrm{code}})$ is a factorization of $C$ in which $S_{\mathrm{code}}$ has coefficients in $\{0, 1\}$. Since $[1]P_{\mathrm{code}} = +1$ and $[a^3]P_{\mathrm{code}} = -1$, neither $P_{\mathrm{code}}$ nor $-P_{\mathrm{code}}$ has coefficients in $\{0, 1\}$, so $(P_{\mathrm{code}}, S_{\mathrm{code}})$ is not a positive factorization.

---

## 2. Structural Explanation & Relation to Krasner–Ranulac and Hajós Factorizations

By Krasner and Ranulac (1937, *C. R. Acad. Sci. Paris* **240**, 397–399), whenever $P(a) Q(a) = 1 + a + \dots + a^{N-1}$ with **both** $P, Q \in \mathbb{R}_{\ge 0}[a]$, both factors must belong to the *Krasner factorizations* associated with divisor chains $1 = k_0 \mid k_1 \mid \dots \mid k_s = N$. When only $P \in \{0,1\}[a]$ and $Q \in \mathbb{Z}[a]$ is assumed (without sign restriction on $Q$), $P(a)$ can instead arise as a **non-Krasner Hajós factor** of $\mathbb{Z}_N$: here $I = \{0, 2, 3, 5\}$ tiles $\mathbb{Z}_{12}$ via $I \oplus \{0, 4, 8\} = \mathbb{Z}_{12}$ (with polynomial congruence $P(a)(1 + a^4 + a^8) \equiv 1 + a + \dots + a^{11} \pmod{a^{12} - 1}$), so $P(a)$ divides $(a^{12}-1)/(a-1)$ in $\mathbb{Z}[a]$ without being a Krasner factor of $12$. By Krasner–Ranulac, its exact polynomial quotient $Q(a)$ cannot have nonnegative coefficients, forcing at least one negative coefficient.

---

## 3. Minimality ($n \le 10$) and Infinite Family ($n = 12m - 1$)

**Proposition 1 (Minimality).** *For every integer $1 \le n \le 10$ (equivalently $2 \le N \le 11$), if $P, Q \in \mathbb{Z}[a]$ satisfy $P Q = 1 + a + \dots + a^n$ and $P \in \{0,1\}[a]$, then $Q \in \{0,1\}[a]$. Thus $n = 11$ is the unique smallest counterexample.*

*Proof.* Since $P(0) Q(0) = 1$ in $\mathbb{Z}$ and $P(0) \in \{0, 1\}$, we must have $P(0) = 1$ and $\deg P \le N - 1$. Over the UFD $\mathbb{Z}[a]$, $1 + a + \dots + a^{N-1} = \prod_{d \mid N,\, d \ge 2} \Phi_d(a)$ is a product of distinct irreducible monic cyclotomic polynomials. For $2 \le N \le 11$, exhaustive enumeration of all $2^{N-1}$ polynomials $P(a) = 1 + \sum_{i=1}^{N-1} p_i a^i$ ($p_i \in \{0,1\}$) satisfying $P \mid (1 + \dots + a^{N-1})$ (executed in `verify.py`, Suite 3) verifies that $Q \in \{0,1\}[a]$ in every case, and that for $N = 12$, $(P, Q) = (1 + a^2 + a^3 + a^5, 1 + a - a^3 + a^5 + a^6)$ is the unique counterexample among all $2^{11} = 2048$ candidates. $\square$

**Proposition 2 (Infinite Family).** *For every integer $m \ge 1$, let $n = 12m - 1$, $P_m(a) = 1 + a^2 + a^3 + a^5$, and*

$$
Q_m(a) = Q(a) \sum_{j=0}^{m-1} a^{12j} = \sum_{j=0}^{m-1} a^{12j} (1 + a - a^3 + a^5 + a^6).
$$

*Then $P_m \in \{0,1\}[a]$, $Q_m \in \mathbb{Z}[a]$ has $[a^{12j+3}] Q_m = -1$ for every $0 \le j < m$, and $P_m(a) Q_m(a) = \sum_{i=0}^{12m-1} a^i$.*

*Proof.* Since $P(a) Q(a) = \sum_{i=0}^{11} a^i$,
$$
P_m(a) Q_m(a) = (P(a) Q(a)) \sum_{j=0}^{m-1} a^{12j} = \left(\sum_{i=0}^{11} a^i\right)\left(\sum_{j=0}^{m-1} a^{12j}\right) = \sum_{r=0}^{12m-1} a^r.
$$
Because $\deg Q = 6 < 12$, the supports $\{12j, 12j+1, 12j+3, 12j+5, 12j+6\}$ of the $m$ summands $a^{12j} Q(a)$ ($0 \le j < m$) are pairwise disjoint, so $[a^{12j+3}] Q_m = -1$ for each $0 \le j < m$. $\square$

---

## 4. Machine Verification

Run:

```bash
.venv/bin/python -u targets/hansel-1992-one-letter-factorization/verify.py
```

The standalone integer script [`verify.py`](verify.py) (zero floats, zero divisions, zero randomness) verifies:
- **Suite 1:** Exact coefficients and polynomial product $P(a) Q(a) = \sum_{i=0}^{11} a^i$ plus the code factorization equation $Q(a)(a - 1)P(a) = a^{12} - 1$.
- **Suite 2:** Infinite family $(P_m, Q_m)$ for $1 \le m \le 20$ ($n = 12m - 1 \le 239$).
- **Suite 3:** Exhaustive integer divisibility check over all $P \in \{0,1\}[a]$ with $P(0)=1$ and $\deg P \le N-1$ for every $2 \le N \le 12$, proving $N = 12$ ($n = 11$) is the unique minimal counterexample.
- **Suite 4:** Cyclotomic identities $P = \Phi_2 \Phi_4 \Phi_6$, $Q = \Phi_3 \Phi_{12}$, and the Hajós tiling $I \oplus T = \mathbb{Z}_{12}$ for $I = \{0,2,3,5\}, T = \{0,4,8\}$.
