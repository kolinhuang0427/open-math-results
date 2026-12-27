# Proof of Conjectures 3 and 4 of Joyner (DMTCS 10:1, 2008)

## Answer

**YES — both Conjecture 3 and Conjecture 4 hold for every odd prime $p \ge 3$** (including $p = 3$ and $p = 5$, and in particular all odd primes $p > 5$ in the introduction of Joyner's paper):

1. **Conjecture 3 (p. 133):**
   - If $p \equiv 3 \pmod 4$, then $C_{NQ}^\perp = C_{NQ}$ (the binary QQR code $C_{NQ} \subseteq \mathbb{F}_2^{2p}$ is self-dual, of dimension $p$).
   - If $p \equiv 1 \pmod 4$, then $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}_2^{2p}$ as an internal direct sum (in particular $C_{NQ} \cap C_{NQ}^\perp = \{0\}$, i.e., $C_{NQ}$ is a binary linear complementary dual [LCD] code, of dimension $p - 1$). Moreover, writing $\sigma(u_1, u_2) = (u_2, u_1)$, the dual admits the explicit decomposition $C_{NQ}^\perp = \sigma(C_{NQ}) \oplus \operatorname{span}_{\mathbb{F}_2}\{(\mathbf{1}, 0), (0, \mathbf{1})\}$.
2. **Conjecture 4 (p. 139, $p \equiv 1 \pmod 4$):**
   - The code $C' = \operatorname{span}_{\mathbb{F}_2}(C_{NQ}, (\mathbf{1}, \mathbf{1}))$ has dimension $p$, weight distribution $A + A^*$ (where $A = [A_0, \dots, A_{2p}]$ is the weight distribution vector of $C_{NQ}$ and $A^* = [A_{2p}, \dots, A_0]$), and satisfies $(C')^\perp = \sigma(C')$. Since $\sigma$ is a coordinate permutation, $C'$ is **isodual** and hence **formally self-dual**.

---

## Primary Source & Verbatim Statements

- **Paper:** David Joyner, *"On quadratic residue codes and hyperelliptic curves"*, *Discrete Mathematics and Theoretical Computer Science (DMTCS)*, Vol. **10:1** (2008), pp. 129–146 (`doi:10.46298/dmtcs.429`, `hal-00972302` v1, VoR PDF `18` pp., `198,629` bytes, SHA-256 `14efa789ae399af03e9a6ad18962e1b8760e74f7e19387d42b1e87f99bb72592`).
- **Context on prior work:** Bazzi and Mitter (2001 preprint / 2006 *IEEE TIT*; following Bazzi's 2003 thesis) introduced binary QQR codes (using the form $[I \mid G_Q]$ for $p \equiv 3 \pmod 8$). Boston and Hao (*Adv. Math. Commun.* **12**(2):363–385, 2018; `arXiv:1705.06413`) study the $p \equiv 3 \pmod 4$ case, assert without proof that QQR codes are self-dual citing Joyner (2008), and answer Joyner's question regarding Duursma's Riemann hypothesis in the negative. Neither Conjecture 3 (for $p \equiv 1 \pmod 4$ or with proof for $p \equiv 3 \pmod 4$) nor Conjecture 4 is proved there.

**Conjecture 3 (verbatim, Section 2, p. 133):**

> *"Conjecture 3 For $p \equiv 1 \pmod 4$, the associated QQR code and its dual satisfy: $C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}_2^{2p}$, where $\oplus$ stands for the direct product (so, in particular, $C_{NQ} \cap C_{NQ}^\perp = \{0\}$). If $p \equiv 3 \pmod 4$ then the associated QQR code is self-dual: $C_{NQ}^\perp = C_{NQ}$."*

**Conjecture 4 (verbatim, Section 3, p. 139):**

> *"Conjecture 4 If $p \equiv 1 \pmod 4$ then the code $C'$ spanned by $C_{NQ}$ and the all ones codeword (i.e., the smallest code containing $C_{NQ}$ and all its complementary codewords) is a formally self-dual code of dimension $p$. Moreover, if $A = [A_0, A_1, \dots, A_n]$ denotes the weight distribution vector of $C_{NQ}$ then the weight distribution vector of $C'$ is $A + A^*$, where $A^* = [A_n, \dots, A_1, A_0]$."*

*(Here $n = 2p$ is the block length of $C_{NQ}$ and $C'$, and "the all ones codeword" denotes the all-ones vector in $\mathbb{F}_2^{2p}$, written $(\mathbf{1}, \mathbf{1})$ under the identification $\mathbb{F}_2^{2p} \cong R^2$ below. Note that p. 130 writes "odd prime $p > 5$" in prose, whereas Example 1 on p. 133 includes $p = 5$; the proof below covers every odd prime $p \ge 3$.)*

---

## Proof

### 1. Setup and Ring Identities

Let $p \ge 3$ be an odd prime, and let $R = \mathbb{F}_2[x]/(x^p - 1)$. Identify $\mathbb{F}_2^p$ with $R$ via $(f_0, f_1, \dots, f_{p-1}) \leftrightarrow \sum_{j=0}^{p-1} f_j x^j$, and identify $\mathbb{F}_2^{2p}$ with $R^2$. Exponents of $x$ are read modulo $p$, i.e., in $\mathbb{F}_p = \mathrm{GF}(p)$.

Let $Q \subset \mathbb{F}_p^\times$ be the set of quadratic residues, $N = \mathbb{F}_p^\times \setminus Q$ the set of quadratic non-residues, and for each $S \subseteq \mathbb{F}_p$ let
$$r_S(x) = \sum_{a \in S} x^a \in R$$
(with $r_\emptyset = 0$). Write $\mathbf{1} := r_{\mathbb{F}_p} = \sum_{a \in \mathbb{F}_p} x^a$. The map $S \mapsto r_S$ is a bijection $2^{\mathbb{F}_p} \to R$ (satisfying $r_S + r_T = r_{S \triangle T}$). Hence the QQR code
$$C_{NQ} = \{(r_N r_S, r_Q r_S) : S \subseteq \mathbb{F}_p\} \subseteq R^2 \cong \mathbb{F}_2^{2p}$$
is precisely the image of the $\mathbb{F}_2$-linear map
$$\phi : R \to R^2, \qquad \phi(f) = (r_N f, r_Q f).$$

Define the map $^* : R \to R$ by $f^*(x) = f(x^{-1}) = f(x^{p-1})$. Because $x^p = 1$ in $R$, $x \mapsto x^{-1}$ is a well-defined $\mathbb{F}_2$-algebra automorphism of $R$ of order $2$ (note this is the reciprocal involution $r_S^* = r_{-S}$, distinct from the complementation $r_{S^c} = r_S + \mathbf{1}$ also denoted $^*$ in §1 of Joyner's paper).

We establish five elementary identities in $R$:

1. **Absorption by $\mathbf{1}$.** For every $a \in \mathbb{F}_p$, $x^a \mathbf{1} = \sum_{b \in \mathbb{F}_p} x^{a+b} = \mathbf{1}$. By $\mathbb{F}_2$-linearity, every $f \in R$ satisfies $f \mathbf{1} = f(1)\mathbf{1}$, where $f(1) \in \mathbb{F}_2$ is the sum of the coefficients of $f$ in $\mathbb{F}_2$. Since $p$ is odd, $\mathbf{1}(1) = p \equiv 1 \pmod 2$, so $\mathbf{1}^2 = \mathbf{1}$. Since $|N| = |Q| = (p-1)/2$,
   $$r_N \mathbf{1} = r_Q \mathbf{1} = \frac{p-1}{2}\mathbf{1} = \begin{cases} \mathbf{1}, & p \equiv 3 \pmod 4, \\ 0, & p \equiv 1 \pmod 4. \end{cases}$$
2. **Partition identity.** Since $\mathbb{F}_p = \{0\} \sqcup N \sqcup Q$ and $r_{\{0\}} = 1$, we have $r_N + r_Q = 1 + \mathbf{1}$.
3. **Idempotence and orthogonality.** In characteristic $2$, using $\mathbf{1}^2 = \mathbf{1}$,
   $$(1 + \mathbf{1})^2 = 1 + 2\mathbf{1} + \mathbf{1}^2 = 1 + \mathbf{1}, \qquad (1 + \mathbf{1})\mathbf{1} = \mathbf{1} + \mathbf{1}^2 = 0.$$
4. **Annihilator of $1 + \mathbf{1}$.** For any $f \in R$,
   $$(1 + \mathbf{1})f = 0 \iff f = f\mathbf{1} = f(1)\mathbf{1} \iff f \in \{0, \mathbf{1}\}.$$
5. **Action of $^*$ on $r_N$ and $r_Q$.** For every $S \subseteq \mathbb{F}_p$, $r_S^* = r_{-S}$. Recall that $-1$ is a quadratic residue mod $p$ iff $p \equiv 1 \pmod 4$ (by Euler's criterion, $(-1)^{(p-1)/2}$).
   - If $p \equiv 3 \pmod 4$, then $-1 \in N$, so $-N = Q$ and $-Q = N$, giving $r_N^* = r_Q$ and $r_Q^* = r_N$.
   - If $p \equiv 1 \pmod 4$, then $-1 \in Q$, so $-N = N$ and $-Q = Q$, giving $r_N^* = r_N$ and $r_Q^* = r_Q$.

---

### 2. Characterization of $C_{NQ}^\perp$ and $\dim C_{NQ}$

For $u = (u_1, u_2)$ and $v = (v_1, v_2)$ in $R^2$, write $[x^a]h$ for the coefficient of $x^a$ in $h \in R$. Since $[x^0](x^j x^{-k}) = \delta_{j,k}$ for all $j, k \in \mathbb{F}_p$, the standard Euclidean inner product on $\mathbb{F}_2^{2p} \cong R^2$ is
$$\langle u, v \rangle = [x^0](u_1 v_1^* + u_2 v_2^*) \in \mathbb{F}_2.$$
The set $\{(x^a r_N, x^a r_Q) : a \in \mathbb{F}_p\} = \{\phi(x^a) : a \in \mathbb{F}_p\}$ spans $C_{NQ}$ over $\mathbb{F}_2$ (since $\{x^a : a \in \mathbb{F}_p\}$ is a basis of $R$). For every $a \in \mathbb{F}_p$ and $u = (u_1, u_2) \in R^2$,
$$\langle u, (x^a r_N, x^a r_Q) \rangle = [x^0]\bigl(u_1 x^{-a} r_N^* + u_2 x^{-a} r_Q^*\bigr) = [x^a](u_1 r_N^* + u_2 r_Q^*).$$
Therefore,
$$u = (u_1, u_2) \in C_{NQ}^\perp \iff u_1 r_N^* + u_2 r_Q^* = 0 \quad \text{in } R. \tag{$\star$}$$

Next we determine $\ker \phi$ and $\dim C_{NQ}$. If $f \in \ker \phi$, then $r_N f = 0$ and $r_Q f = 0$; adding and applying Identities (2) and (4) yields $(1 + \mathbf{1})f = 0$, so $f \in \{0, \mathbf{1}\}$. Applying Identity (1):
- **If $p \equiv 3 \pmod 4$:** $r_N \mathbf{1} = \mathbf{1} \neq 0$, so $\ker \phi = \{0\}$ and $\dim C_{NQ} = p$.
- **If $p \equiv 1 \pmod 4$:** $r_N \mathbf{1} = r_Q \mathbf{1} = 0$, so $\ker \phi = \{0, \mathbf{1}\}$ and $\dim C_{NQ} = p - 1$.

*(This holds for $p = 3$ as well: $Q = \{1\}$, $N = \{2\}$, $|N| = |Q| = 1$ is odd, $\mathbf{1} = 1 + x + x^2$, $r_N \mathbf{1} = \mathbf{1} \neq 0$, so $\dim C_{NQ} = 3$.)*

---

### 3. Proof of Conjecture 3

- **Case $p \equiv 3 \pmod 4$.** By Identity (5), $r_N^* = r_Q$ and $r_Q^* = r_N$. For any codeword $u = (r_N f, r_Q f) \in C_{NQ}$, since $R$ is commutative of characteristic $2$,
  $$u_1 r_N^* + u_2 r_Q^* = r_N f r_Q + r_Q f r_N = 0.$$
  By $(\star)$, $C_{NQ} \subseteq C_{NQ}^\perp$. Since $\dim C_{NQ} = p$ and $\dim C_{NQ}^\perp = 2p - \dim C_{NQ} = p$, we conclude **$C_{NQ}^\perp = C_{NQ}$**.

- **Case $p \equiv 1 \pmod 4$.** By Identity (5), $r_N^* = r_N$ and $r_Q^* = r_Q$. Suppose $u = (r_N f, r_Q f) \in C_{NQ} \cap C_{NQ}^\perp$ for some $f \in R$. By $(\star)$, the Frobenius identity $(a+b)^2 = a^2 + b^2$ in characteristic $2$, and Identities (2)–(3),
  $$0 = u_1 r_N^* + u_2 r_Q^* = (r_N^2 + r_Q^2)f = (r_N + r_Q)^2 f = (1 + \mathbf{1})^2 f = (1 + \mathbf{1})f.$$
  By Identity (4), $f \in \{0, \mathbf{1}\} = \ker \phi$, so $u = \phi(f) = (0, 0)$. Hence $C_{NQ} \cap C_{NQ}^\perp = \{0\}$. Since $\dim C_{NQ} + \dim C_{NQ}^\perp = 2p$, it follows that **$C_{NQ} \oplus C_{NQ}^\perp = \mathbb{F}_2^{2p}$** (internal direct sum).

*(Explicit dual decomposition for $p \equiv 1 \pmod 4$.)* Let $\sigma : R^2 \to R^2$ be the coordinate-swap linear bijection $\sigma(u_1, u_2) = (u_2, u_1)$. For any $(r_Q f, r_N f) \in \sigma(C_{NQ})$, Identity (5) gives $r_Q f r_N^* + r_N f r_Q^* = r_Q f r_N + r_N f r_Q = 0$, so $\sigma(C_{NQ}) \subseteq C_{NQ}^\perp$ by $(\star)$. For $(\mathbf{1}, 0)$ and $(0, \mathbf{1})$, Identities (1) and (5) give $\mathbf{1} r_N^* = \mathbf{1} r_N = 0$ and $\mathbf{1} r_Q^* = \mathbf{1} r_Q = 0$, so both lie in $C_{NQ}^\perp$ by $(\star)$. If $(r_Q f, r_N f) = (a\mathbf{1}, b\mathbf{1})$ with $a, b \in \mathbb{F}_2$, then adding yields $(1 + \mathbf{1})f = (a+b)\mathbf{1}$; multiplying by $(1 + \mathbf{1})$ and using Identity (3) gives $(1 + \mathbf{1})f = 0$, so $f \in \{0, \mathbf{1}\}$ by Identity (4), whence $(r_Q f, r_N f) = (0, 0)$ by Identity (1) and thus $a = b = 0$. Therefore $\sigma(C_{NQ}) + \operatorname{span}_{\mathbb{F}_2}\{(\mathbf{1}, 0), (0, \mathbf{1})\}$ is a direct sum of dimension $(p - 1) + 2 = p + 1 = \dim C_{NQ}^\perp$, so
$$C_{NQ}^\perp = \sigma(C_{NQ}) \oplus \operatorname{span}_{\mathbb{F}_2}\{(\mathbf{1}, 0), (0, \mathbf{1})\}.$$

---

### 4. Proof of Conjecture 4 ($p \equiv 1 \pmod 4$)

Let $p \equiv 1 \pmod 4$, and define $C' = \operatorname{span}_{\mathbb{F}_2}(C_{NQ}, (\mathbf{1}, \mathbf{1})) \subseteq R^2 \cong \mathbb{F}_2^{2p}$.

1. **Dimension $p$.** Suppose $(\mathbf{1}, \mathbf{1}) \in C_{NQ}$, so $(r_N f, r_Q f) = (\mathbf{1}, \mathbf{1})$ for some $f \in R$. Adding the two coordinates yields $(r_N + r_Q)f = 2\mathbf{1} = 0$, i.e., $(1 + \mathbf{1})f = 0$ by Identity (2), so $f \in \{0, \mathbf{1}\}$ by Identity (4). By Identity (1) (since $p \equiv 1 \pmod 4$), $r_N f = 0 \neq \mathbf{1}$, a contradiction. Thus $(\mathbf{1}, \mathbf{1}) \notin C_{NQ}$, and $\dim C' = \dim C_{NQ} + 1 = p$.

2. **Weight distribution $A + A^*$.** Since $(\mathbf{1}, \mathbf{1}) \notin C_{NQ}$, the code $C'$ is the disjoint union of the two cosets $C_{NQ}$ and $(\mathbf{1}, \mathbf{1}) + C_{NQ}$. Because adding the all-ones vector of length $n = 2p$ maps every codeword of Hamming weight $w$ bijectively to a codeword of Hamming weight $n - w$, the coset $(\mathbf{1}, \mathbf{1}) + C_{NQ}$ has weight distribution vector $A^* = [A_n, A_{n-1}, \dots, A_0]$. Summing over the two disjoint cosets, the weight distribution vector of $C'$ is **$A + A^*$**.

3. **Formal self-duality (in fact, isoduality).** With $\sigma(u_1, u_2) = (u_2, u_1)$ as above, we have $\sigma(C') = \sigma(C_{NQ}) + \operatorname{span}_{\mathbb{F}_2}\{(\mathbf{1}, \mathbf{1})\}$. We verify that $\sigma(C') \subseteq (C')^\perp$:
   - Let $v = \sigma(r_N f, r_Q f) = (r_Q f, r_N f) \in \sigma(C_{NQ})$. As shown above, $v \in C_{NQ}^\perp$. Furthermore, since $\mathbf{1}^* = \mathbf{1}$ and $(1 + \mathbf{1})\mathbf{1} = 0$ by Identity (3),
     $$\langle v, (\mathbf{1}, \mathbf{1}) \rangle = [x^0]\bigl((r_Q + r_N) f \mathbf{1}\bigr) = [x^0]\bigl((1 + \mathbf{1})\mathbf{1} f\bigr) = 0.$$
     Hence $v \in (C')^\perp$.
   - For $(\mathbf{1}, \mathbf{1})$ itself: by Identities (2), (3), and (5), $\mathbf{1} r_N^* + \mathbf{1} r_Q^* = (r_N + r_Q)\mathbf{1} = (1 + \mathbf{1})\mathbf{1} = 0$, so $(\mathbf{1}, \mathbf{1}) \in C_{NQ}^\perp$ by $(\star)$; and $\langle (\mathbf{1}, \mathbf{1}), (\mathbf{1}, \mathbf{1}) \rangle = 2p \equiv 0 \pmod 2$. Hence $(\mathbf{1}, \mathbf{1}) \in (C')^\perp$.

   Because $\sigma$ is an $\mathbb{F}_2$-linear bijection, $\dim \sigma(C') = \dim C' = p = 2p - \dim C' = \dim (C')^\perp$. From $\sigma(C') \subseteq (C')^\perp$ and equality of dimensions we conclude **$(C')^\perp = \sigma(C')$**. Since $\sigma$ is a permutation of the $2p$ coordinates, it preserves Hamming weight; therefore $C'$ and $(C')^\perp$ have the same weight distribution, so **$C'$ is formally self-dual** (in fact, *isodual*). $\blacksquare$

---

## Independent Finite Exact Verification

Command: `.venv/bin/python -B -W error -u verify.py` (exit `0`, strict pure-integer AST whitelist, zero floats/divisions/mods/powers/shifts/bitwise ops, zero augmented assignments):

```text
AST_SELF_AUDIT=PASS imports=['ast', 'sys'] binops=['Add', 'Mult', 'Sub'] augops=[] unops=['USub'] fconsts=0 open_calls=1 nodes=2879
CLEAN_JOYNER08_QQR_DUALITY_OK primes=15 p1mod4=7 p3mod4=8 p3=match ex1=match ex4_p13=match conj4_p5=match
ALL_CHECKS_PASSED
```

*(AST disclosure: `imports=['ast', 'sys']`, `binops=['Add', 'Mult', 'Sub']`, `augops=[]`, `unops=['USub']`, `fconsts=0`, `open_calls=1` [solely line 24 inside `ast_self_audit`]. Non-arithmetic token lines matching `float`/`complex`/`open`: L17 docstring `"floats"`, L24 `open(path, "r")`, L32/L50/L56/L57/L319 `open_calls`, L41 `(float, complex)` in `isinstance`, L49 string `"open"`, L367 string `" open_calls="`. Checks all 15 odd primes $3 \le p \le 53$, the explicit dual decomposition for $p \equiv 1 \pmod 4$, $(C')^\perp = \sigma(C')$, Joyner's Example 1 weight distributions for $p = 5, 7, 11, 13$, $p = 3$, Example 4 for $C'$ at $p = 13$, and $A + A^*$ at $p = 5$.)*

---

## Scope and Non-Claims

- This proof settles Conjecture 3 (p. 133) and Conjecture 4 (p. 139) of Joyner (2008) for **all odd primes $p \ge 3$**, and consequently removes the conditional assumption of Conjecture 3 from Joyner's Lemma 2 (p. 133) and Corollary 2 (p. 137) for $p \equiv 3 \pmod 4$.
- No claims are made for non-binary alphabets, composite moduli, Goppa's conjecture (Conjecture 1), the Bazzi–Mitter conjecture (Conjecture 2), Duursma's Riemann hypothesis, or general weight-distribution/minimum-distance bounds beyond the cited conditional statements.
- This proof is **not externally peer reviewed** and **not formalized in Lean 4**.
