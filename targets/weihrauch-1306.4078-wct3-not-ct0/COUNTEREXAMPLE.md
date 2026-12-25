# Counterexample: $\mathrm{WCT}_3 \not\Longrightarrow \mathrm{CT}_0$ (Even with $\mathrm{D}$, $\mathrm{NE}$, $\mathrm{T}_4$, and $\mathrm{Ur}$)

## Theorem

There exists a computable topological space $\mathbf{X} = (X, \tau, \beta, \nu)$ (in the sense of Weihrauch, *LMCS* **9**(3:5):1–24, 2013, Section 2, p. 3) such that:

1. $\mathbf{X}$ is **discrete** ($\mathrm{D}$), hence satisfies all classical separation axioms $\mathrm{T}_0, \mathrm{T}_1, \mathrm{T}_2, \mathrm{T}_3, \mathrm{Ty}, \mathrm{T}_4, \mathrm{Ur}$;
2. every basic open set is **non-empty** ($\mathrm{NE}$: $|\nu(w)| \in \{1, 2\}$ for all $w \in \mathrm{dom}(\nu)$), so $\mathbf{X}$ even satisfies the stricter convention of `[5, 14]` (Grubba–Weihrauch–Xu 2007; Xu–Grubba 2009; cited in Section 2, p. 3);
3. $\mathbf{X}$ satisfies $\mathrm{WCT}_3$;
4. $\mathbf{X}$ does **not** satisfy $\mathrm{CT}_0$ (and hence also fails $\mathrm{CT}_2, \mathrm{SCT}_2, \mathrm{CT}_3, \mathrm{CT}_3', \mathrm{SCT}_3, \mathrm{CTy}, \mathrm{CTy}', \mathrm{SCTy}$).

In particular, the open implication $\mathrm{WCT}_3 \Longrightarrow \mathrm{CT}_3\ (\mathrm{SCT}_2, \mathrm{CT}_2, \mathrm{CT}_0, \mathrm{WCT}_0)$ listed in Section 5 (p. 13, below Figure 1) is **false** for $\mathrm{CT}_3, \mathrm{SCT}_2, \mathrm{CT}_2,$ and $\mathrm{CT}_0$ (and for the equivalent/stronger axioms $\mathrm{CT}_3', \mathrm{SCT}_3, \mathrm{CTy}, \mathrm{CTy}', \mathrm{SCTy}$).

*(Remark on $\mathrm{WCT}_0$:* We have not consulted the verbatim text of `[12]` (Weihrauch 2010) for the definition of $\mathrm{WCT}_0$, so we do not assert $\neg\mathrm{WCT}_0$ as a formal corollary. We do prove in Remark 1 below that the $\theta$-output variant $t_0^\theta$ of $t_0$ also fails on $\mathbf{X}$.)*

---

## Construction

Take the alphabet $\Sigma := \{0, 1\}$, and let $\iota : \Sigma^* \to \Sigma^*$ be the wrapping function $\iota(a_1 \cdots a_k) := 110 a_1 0 a_2 0 \cdots a_k 0 11$ (Section 2, p. 2).

Fix a deterministic universal Turing machine $U$ and its halting set
$$K := \{n \in \mathbb{N} : U(n) \text{ halts}\},$$
which is recursively enumerable and undecidable (not recursive). For each $n \in \mathbb{N}$, let $t(n) \in \mathbb{N} \cup \{\infty\}$ be the exact halting step of $U(n)$ (with $t(n) = \infty$ iff $n \notin K$). Define the binary relation
$$H(n, s) :\equiv (t(n) = s) \qquad (n, s \in \mathbb{N}).$$
Then:
- $H$ is **decidable** (in fact primitive recursive): simulate $U(n)$ for $s$ steps and accept iff it halts at step $s$ and not earlier;
- **uniqueness:** for each $n \in \mathbb{N}$, there is at most one $s \in \mathbb{N}$ such that $H(n, s)$ holds;
- **projection:** $n \in K \iff \exists s \in \mathbb{N},\, H(n, s)$.

*(Note: this construction works identically whether step indices start at $0$ or $1$.)*

### Underlying Space and Base Notation

Set $X := \mathbb{N}$, partitioned into disjoint pairs $X_n := \{2n, 2n+1\}$ for $n \in \mathbb{N}$, with the **discrete topology** $\tau := \mathcal{P}(\mathbb{N})$.

Define the domain $\mathrm{dom}(\nu) \subseteq \{0, 1\}^*$ as the union of five families of codewords, for $n, s \in \mathbb{N}$:
$$c_n := 0^n 1, \qquad a_n := 0^n 1 0, \qquad b_n := 0^n 1 00, \qquad d_{n,s} := 0^n 1 1 0^s 1, \qquad e_{n,s} := 0^n 1 1 0^s 1 0.$$

Then $\mathrm{dom}(\nu) = L(0^* 1 (\varepsilon + 0 + 00 + 1 0^* 1 (\varepsilon + 0)))$ is **regular**, hence **recursive**. Moreover, all codewords across the five families and all $(n, s) \in \mathbb{N}^2$ are pairwise distinct:
- $n$ is uniquely determined as the number of leading $0$s before the first $1$;
- the suffix immediately following the first $1$ is $\varepsilon$ (for $c_n$), $0$ (for $a_n$), $00$ (for $b_n$), $1 0^s 1$ (for $d_{n,s}$), or $1 0^s 1 0$ (for $e_{n,s}$), which are pairwise disjoint and uniquely determine $s$ in the last two cases.

Thus parsing any $w \in \{0, 1\}^*$ to test membership in $\mathrm{dom}(\nu)$ and recover its tag and parameter(s) is computable. We say that $c_n, a_n, b_n, d_{n,s}, e_{n,s}$ belong to **slice $n$**.

Define $\nu : \mathrm{dom}(\nu) \to \mathcal{P}(\mathbb{N})$ by:
$$\begin{aligned}
\nu(c_n) &:= \{2n, 2n+1\}, \\
\nu(a_n) &:= \begin{cases} \{2n\} & \text{if } n \notin K, \\ \{2n, 2n+1\} & \text{if } n \in K, \end{cases}
&\qquad
\nu(b_n) &:= \begin{cases} \{2n+1\} & \text{if } n \notin K, \\ \{2n, 2n+1\} & \text{if } n \in K, \end{cases} \\
\nu(d_{n,s}) &:= \begin{cases} \{2n\} & \text{if } H(n, s), \\ \{2n, 2n+1\} & \text{if } \neg H(n, s), \end{cases}
&\qquad
\nu(e_{n,s}) &:= \begin{cases} \{2n+1\} & \text{if } H(n, s), \\ \{2n, 2n+1\} & \text{if } \neg H(n, s). \end{cases}
\end{aligned}$$

Let $\beta := \mathrm{range}(\nu)$.

---

## Proof that $\mathbf{X}$ is a Computable Topological Space with $\mathrm{D}, \mathrm{NE}, \mathrm{T}_4, \mathrm{Ur}, \mathrm{WCT}_3$

### 1. Non-emptiness ($\mathrm{NE}$)
Every $\nu(w)$ ($w \in \mathrm{dom}(\nu)$) is either a singleton $\{2n\}$ or $\{2n+1\}$, or a pair $X_n = \{2n, 2n+1\}$. Thus $|\nu(w)| \in \{1, 2\}$, so $\emptyset \notin \beta$.

### 2. Base of the Discrete Topology ($\mathrm{D}$, $\mathrm{T}_0$–$\mathrm{T}_4$, $\mathrm{Ur}$)
For every $n \in \mathbb{N}$:
- if $n \notin K$, then $\{2n\} = \nu(a_n) \in \beta$ and $\{2n+1\} = \nu(b_n) \in \beta$;
- if $n \in K$, let $s_0 = t(n) \in \mathbb{N}$; then $H(n, s_0)$ holds, so $\{2n\} = \nu(d_{n, s_0}) \in \beta$ and $\{2n+1\} = \nu(e_{n, s_0}) \in \beta$.

Thus $\beta$ contains every singleton $\{x\}$ ($x \in \mathbb{N}$) and consists solely of subsets of $\mathbb{N}$, so $\beta$ is a base of the discrete topology $\tau = \mathcal{P}(\mathbb{N})$. Since $\tau$ is discrete, $\mathbf{X}$ satisfies $\mathrm{D}$ (hence $\mathrm{T}_0$, $\mathrm{T}_1$, $\mathrm{T}_2$, $\mathrm{T}_3$, $\mathrm{T}_4$, as noted in Section 4, p. 6, as well as $\mathrm{Ty}$ and $\mathrm{Ur}$ since every function $f : X \to \mathbb{R}$ is continuous — in particular, for disjoint $A, B \subseteq X$, the indicator $f = \mathbf{1}_B$ takes values in $\{0, 1\} \subseteq [0, 1]$ with $f[A] \subseteq \{0\}$ and $f[B] \subseteq \{1\}$).

### 3. Recursively Enumerable Intersection Set $S$
We define $S \subseteq (\mathrm{dom}(\nu))^3$ satisfying
$$\nu(u) \cap \nu(v) = \bigcup \{\nu(w) \mid (u, v, w) \in S\} \qquad \text{for all } u, v \in \mathrm{dom}(\nu).$$

- If $u$ and $v$ lie in different slices $m \neq n$, no triple $(u, v, w)$ belongs to $S$. Since $\nu(u) \subseteq X_m$, $\nu(v) \subseteq X_n$, and $X_m \cap X_n = \emptyset$, we have $\nu(u) \cap \nu(v) = \emptyset = \bigcup \emptyset$.
- If $u$ and $v$ lie in the same slice $n$, include $(u, v, w)$ (and symmetrically $(v, u, w)$) according to the exhaustive list of unordered pairs below:
  1. **$(c_n, v)$:** emit $(c_n, v, v)$ (and $(v, c_n, v)$). Correctness: $\nu(c_n) = X_n \supseteq \nu(v)$, so $\nu(c_n) \cap \nu(v) = \nu(v)$.
  2. **$(u, u)$:** emit $(u, u, u)$. Correctness: $\nu(u) \cap \nu(u) = \nu(u)$.
  3. **$(a_n, b_n)$:** emit $(a_n, b_n, c_n)$ (and $(b_n, a_n, c_n)$) iff $\exists s \in \mathbb{N},\, H(n, s)$ (i.e., $n \in K$).
     - If $n \notin K$: no triple is emitted, and $\nu(a_n) \cap \nu(b_n) = \{2n\} \cap \{2n+1\} = \emptyset = \bigcup \emptyset$.
     - If $n \in K$: $c_n$ is emitted, and $\nu(a_n) \cap \nu(b_n) = X_n \cap X_n = X_n = \nu(c_n)$.
  4. **$(a_n, d_{n,s})$:** emit $w = d_{n,s}$ if $H(n, s)$, else $w = a_n$.
     - If $H(n, s)$, then $n \in K$, so $\nu(a_n) \cap \nu(d_{n,s}) = X_n \cap \{2n\} = \{2n\} = \nu(d_{n,s})$.
     - If $\neg H(n, s)$, then $\nu(d_{n,s}) = X_n$, so $\nu(a_n) \cap \nu(d_{n,s}) = \nu(a_n)$.
  5. **$(a_n, e_{n,s})$:** emit $w = e_{n,s}$ if $H(n, s)$, else $w = a_n$.
     - If $H(n, s)$, then $n \in K$, so $\nu(a_n) \cap \nu(e_{n,s}) = X_n \cap \{2n+1\} = \{2n+1\} = \nu(e_{n,s})$.
     - If $\neg H(n, s)$, then $\nu(e_{n,s}) = X_n$, so $\nu(a_n) \cap \nu(e_{n,s}) = \nu(a_n)$.
  6. **$(b_n, d_{n,s})$:** emit $w = d_{n,s}$ if $H(n, s)$, else $w = b_n$.
     - If $H(n, s)$, then $n \in K$, so $\nu(b_n) \cap \nu(d_{n,s}) = X_n \cap \{2n\} = \{2n\} = \nu(d_{n,s})$.
     - If $\neg H(n, s)$, then $\nu(d_{n,s}) = X_n$, so $\nu(b_n) \cap \nu(d_{n,s}) = \nu(b_n)$.
  7. **$(b_n, e_{n,s})$:** emit $w = e_{n,s}$ if $H(n, s)$, else $w = b_n$.
     - If $H(n, s)$, then $n \in K$, so $\nu(b_n) \cap \nu(e_{n,s}) = X_n \cap \{2n+1\} = \{2n+1\} = \nu(e_{n,s})$.
     - If $\neg H(n, s)$, then $\nu(e_{n,s}) = X_n$, so $\nu(b_n) \cap \nu(e_{n,s}) = \nu(b_n)$.
  8. **$(d_{n,s}, d_{n,s'})$ with $s \neq s'$:** emit $w = d_{n,s}$ if $H(n, s)$; else $w = d_{n,s'}$ if $H(n, s')$; else $w = c_n$.
     - By uniqueness of $t(n)$, $H(n, s)$ and $H(n, s')$ cannot both hold.
     - If $H(n, s)$: $\{2n\} \cap X_n = \{2n\} = \nu(d_{n,s})$.
     - If $H(n, s')$: $X_n \cap \{2n\} = \{2n\} = \nu(d_{n,s'})$.
     - If neither: $X_n \cap X_n = X_n = \nu(c_n)$.
  9. **$(e_{n,s}, e_{n,s'})$ with $s \neq s'$:** emit $w = e_{n,s}$ if $H(n, s)$; else $w = e_{n,s'}$ if $H(n, s')$; else $w = c_n$.
     - Symmetric to clause 8.
  10. **$(d_{n,s}, e_{n,s'})$ (any $s, s' \in \mathbb{N}$, including $s = s'$):**
      - if $H(n, s) \land H(n, s')$ (which forces $s = s'$): emit **no** triple; $\nu(d_{n,s}) \cap \nu(e_{n,s'}) = \{2n\} \cap \{2n+1\} = \emptyset = \bigcup \emptyset$;
      - else if $H(n, s)$: emit $w = d_{n,s}$; $\{2n\} \cap X_n = \{2n\} = \nu(d_{n,s})$;
      - else if $H(n, s')$: emit $w = e_{n,s'}$; $X_n \cap \{2n+1\} = \{2n+1\} = \nu(e_{n,s'})$;
      - else: emit $w = c_n$; $X_n \cap X_n = X_n = \nu(c_n)$.

Every pair of codewords in slice $n$ is covered: pairs involving $c_n$ by (1), diagonal pairs $(u, u)$ by (2), $\{a_n, b_n\}$ by (3), $\{a_n, b_n\} \times \{d_{n,s}, e_{n,s}\}$ by (4)–(7), distinct $\{d_{n,s}, d_{n,s'}\}$ by (8), distinct $\{e_{n,s}, e_{n,s'}\}$ by (9), and all $\{d_{n,s}, e_{n,s'}\}$ by (10). (The overlap on $(c_n, c_n)$ between (1) and (2) emits only $c_n$ in both clauses.)

**Recursive enumerability of $S$:** Given $(u, v, w) \in (\Sigma^*)^3$, verify $u, v, w \in \mathrm{dom}(\nu)$ and that $u, v, w$ lie in the same slice $n$ (decidable). If $\{u, v\} = \{a_n, b_n\}$, accept iff $w = c_n$ and search sequentially for $s \in \mathbb{N}$ with $H(n, s)$ (halting iff found). For all other pairs, the exact required value (or emptiness) of $w$ is decided immediately by evaluating the decidable predicate $H$ on at most two inputs. Thus $S$ is r.e., so $\mathbf{X} = (X, \tau, \beta, \nu)$ is a computable topological space.

### 4. $\mathrm{WCT}_3$ Holds
By Theorem 4.1(2) (p. 6) and Example 3.3(4) (p. 5), $\mathrm{D} \Longrightarrow \mathrm{WCT}_3$: the computable map $(p, w) \mapsto w$ realizes $t_3^w$ because every $\nu(w)$ is closed in the discrete topology, so $x \in \nu(w)$ implies $x \in \nu(w) = \overline{\nu(w)} \subseteq \nu(w)$.

---

## Proof that $\mathbf{X}$ Fails $\mathrm{CT}_0$ (and Eight Stronger Axioms)

### Wrapping Lemma
For any sequence of finite words $w_0, w_1, \dots \in \{0, 1\}^*$ and any $u \in \{0, 1\}^*$, let $p = \iota(w_0)\iota(w_1)\cdots \in \{0, 1\}^\omega$. Then:
$$u \ll p \iff \exists i \in \mathbb{N},\ u = w_i.$$

*Proof.* For any $w = b_1 \cdots b_k \in \{0, 1\}^*$, the interior $0 b_1 0 \cdots b_k 0$ of $\iota(w) = 110 b_1 0 \cdots b_k 0 11$ has $0$ at every odd position (1-indexed), so it contains no occurrence of $11$. Therefore, in $p = \iota(w_0)\iota(w_1)\cdots$, the only occurrences of $11$ are:
1. the opening $11$ of each $\iota(w_i)$ (followed by $0$),
2. the closing $11$ of each $\iota(w_i)$ (followed by $11$, not $0$), and
3. the boundary $11$ spanning the last $1$ of $\iota(w_i)$ and the first $1$ of $\iota(w_{i+1})$ (followed by $10$, not $0$).

Hence any occurrence of $\iota(u) = 110 \cdots 011$ in $p$ must start at the opening $11$ of some $\iota(w_i)$, and because its interior contains no $11$, it must end at the first $11$ thereafter — namely the closing $11$ of $\iota(w_i)$. Thus $\iota(u) = \iota(w_i)$, and injectivity of $\iota$ (reading the even-indexed interior bits) yields $u = w_i$. The converse is immediate. $\square$

### Uniformly Computable $\delta$-Names of $2n$ and $2n+1$
For each $n, s \in \mathbb{N}$, define the finite words
$$u_{n,s} := \begin{cases} \iota(d_{n,s})\iota(b_n) & \text{if } H(n, s), \\ \iota(d_{n,s})\iota(e_{n,s}) & \text{if } \neg H(n, s), \end{cases}
\qquad
v_{n,s} := \begin{cases} \iota(e_{n,s})\iota(a_n) & \text{if } H(n, s), \\ \iota(e_{n,s})\iota(d_{n,s}) & \text{if } \neg H(n, s), \end{cases}$$
and define the infinite sequences $p_n, q_n \in \{0, 1\}^\omega$ by
$$p_n := \iota(c_n)\iota(a_n)\, u_{n,0} u_{n,1} u_{n,2} \cdots,
\qquad
q_n := \iota(c_n)\iota(b_n)\, v_{n,0} v_{n,1} v_{n,2} \cdots.$$

Because $H(n, s)$ is decidable and each block $u_{n,s}, v_{n,s}$ is finite and computable from $(n, s)$, the maps $n \mapsto p_n$ and $n \mapsto q_n$ are uniformly computable (a Type-2 machine given $n$ writes $\iota(c_n)\iota(a_n)$ [resp. $\iota(c_n)\iota(b_n)$] and then loops $s = 0, 1, 2, \dots$, computing $H(n, s)$ and appending $u_{n,s}$ [resp. $v_{n,s}$]).

By the Wrapping Lemma, every codeword in $p_n$ is emitted **without duplicates** ($b_n$ appears at most once because $H(n, s)$ holds for at most one $s$), and the set $L(p_n) := \{w \in \{0, 1\}^* : w \ll p_n\}$ satisfies:
- If $n \notin K$: $L(p_n) = \{c_n, a_n\} \cup \{d_{n,s}, e_{n,s} : s \in \mathbb{N}\}$. In slice $n$, $2n \in \nu(c_n) = \{2n, 2n+1\}$, $2n \in \nu(a_n) = \{2n\}$, $2n \notin \nu(b_n) = \{2n+1\}$, and $2n \in \nu(d_{n,s}) = \nu(e_{n,s}) = \{2n, 2n+1\}$ for all $s$. No codeword outside slice $n$ contains $2n$. Thus $L(p_n) = \{w \in \mathrm{dom}(\nu) : 2n \in \nu(w)\}$.
- If $n \in K$ with unique $s_0 = t(n)$: $L(p_n) = \{c_n, a_n, b_n\} \cup \{d_{n,s} : s \in \mathbb{N}\} \cup \{e_{n,s} : s \neq s_0\}$. In slice $n$, $2n \in \nu(c_n) = \nu(a_n) = \nu(b_n) = \{2n, 2n+1\}$, $2n \in \nu(d_{n, s_0}) = \{2n\}$, $2n \notin \nu(e_{n, s_0}) = \{2n+1\}$, and $2n \in \nu(d_{n,s}) = \nu(e_{n,s}) = \{2n, 2n+1\}$ for all $s \neq s_0$. Thus again $L(p_n) = \{w \in \mathrm{dom}(\nu) : 2n \in \nu(w)\}$.

Hence $\delta(p_n) = 2n$ for every $n \in \mathbb{N}$ (matching Section 2, p. 3 verbatim, duplicate-free and with no padding). By exact symmetry ($2n \leftrightarrow 2n+1$, $a_n \leftrightarrow b_n$, $d_{n,s} \leftrightarrow e_{n,s}$), $q_n$ is duplicate-free and $L(q_n) = \{w \in \mathrm{dom}(\nu) : 2n+1 \in \nu(w)\}$, so $\delta(q_n) = 2n+1$ for every $n \in \mathbb{N}$.

### Contradiction from $\mathrm{CT}_0$
Recall (Example 3.3(3), p. 5) that $\mathbf{X}$ satisfies $\mathrm{CT}_0$ iff the multi-function $t_0 : X \times X \rightrightarrows \beta$ defined on $\{(x, y) \in X^2 : x \neq y\}$ by
$$U \in t_0(x, y) \iff (x \in U \land y \notin U) \lor (x \notin U \land y \in U)$$
is $(\delta, \delta, \nu)$-computable.

Suppose for contradiction that a Type-2 machine $M$ computes a realization $f_M : \subseteq \Sigma^\omega \times \Sigma^\omega \to \Sigma^*$ of $t_0$. Consider the following algorithm on input $n \in \mathbb{N}$:
1. Simulate $M$ on input $(p_n, q_n)$, computing bits of $p_n$ and $q_n$ on demand as $M$ reads them.
2. Since $\delta(p_n) = 2n \neq 2n+1 = \delta(q_n)$, the set $t_0(2n, 2n+1)$ is non-empty, so $M(p_n, q_n)$ halts in finitely many steps and outputs a word $w_n \in \mathrm{dom}(\nu)$ such that $|\nu(w_n) \cap \{2n, 2n+1\}| = 1$.
3. Parse $w_n$:
   - If $w_n \in \{a_n, b_n\}$, halt and output **NO** ($n \notin K$).
   - If $w_n \in \{d_{n,s}, e_{n,s}\}$ for some $s \in \mathbb{N}$, halt and output **YES** ($n \in K$).

**Correctness of the decider:**
- If $w_n$ lies in a slice $m \neq n$, then $\nu(w_n) \subseteq \{2m, 2m+1\}$, so $|\nu(w_n) \cap \{2n, 2n+1\}| = 0 \neq 1$, impossible.
- If $w_n = c_n$, then $\nu(c_n) = \{2n, 2n+1\}$, so $|\nu(w_n) \cap \{2n, 2n+1\}| = 2 \neq 1$, impossible.
- Thus $w_n \in \{a_n, b_n\} \cup \{d_{n,s}, e_{n,s} : s \in \mathbb{N}\}$ necessarily, so step 3 is exhaustive and always terminates.
- If $w_n \in \{a_n, b_n\}$: were $n \in K$, we would have $\nu(a_n) = \nu(b_n) = \{2n, 2n+1\}$, contradicting $|\nu(w_n) \cap \{2n, 2n+1\}| = 1$. Hence $n \notin K$.
- If $w_n \in \{d_{n,s}, e_{n,s}\}$ for some $s \in \mathbb{N}$: were $\neg H(n, s)$, we would have $\nu(d_{n,s}) = \nu(e_{n,s}) = \{2n, 2n+1\}$, contradicting $|\nu(w_n) \cap \{2n, 2n+1\}| = 1$. Hence $H(n, s)$ holds, so $n \in K$.

Therefore this algorithm is a total computable decision procedure for the halting set $K$, contradicting the undecidability of $K$. Hence $\mathbf{X} \not\models \mathrm{CT}_0$. $\square$

---

## Corollaries

1. **$\mathrm{CT}_2 \Longrightarrow \mathrm{CT}_0$:** If $f$ is a computable $(\delta, \delta, [\nu, \nu])$-realization of $t_2$ (Definition 3.2, p. 4), then for $x \neq y$, $f(x, y)$ codes $(U, V) \in \beta^2$ with $x \in U$, $y \in V$, and $U \cap V = \emptyset$; hence $x \in U$ and $y \notin U$, so projecting to the first component yields a computable $(\delta, \delta, \nu)$-realization of $t_0$.
2. By Theorem 4.1(1),(5) (p. 6),
   $$\mathrm{SCT}_3 \iff \mathrm{SCTy},\qquad \mathrm{CTy} \iff \mathrm{CTy}',\qquad \mathrm{CT}_3 \iff \mathrm{CT}_3',$$
   $$\mathrm{SCT}_3 \Longrightarrow \mathrm{CTy} \Longrightarrow \mathrm{CT}_3 \Longrightarrow \mathrm{SCT}_2 \Longrightarrow \mathrm{CT}_2 \Longrightarrow \mathrm{CT}_0.$$
   Therefore, on $\mathbf{X}$, **all nine axioms fail**: $\mathrm{CT}_0, \mathrm{CT}_2, \mathrm{SCT}_2, \mathrm{CT}_3, \mathrm{CT}_3', \mathrm{SCT}_3, \mathrm{CTy}, \mathrm{CTy}', \mathrm{SCTy}$, while $\mathrm{WCT}_3, \mathrm{D}, \mathrm{NE}, \mathrm{T}_4,$ and $\mathrm{Ur}$ all hold.

---

## Remark 1: Even the $\theta$-Output Variant of $t_0$ Fails on $\mathbf{X}$

Consider the weaker multi-function $t_0^\theta : X \times X \rightrightarrows \tau$ sending $(x, y)$ ($x \neq y$) to any open set $U \in \tau$ with $(x \in U \land y \notin U) \lor (x \notin U \land y \in U)$. If a Type-2 machine $M$ computes a $(\delta, \delta, \theta)$-realization of $t_0^\theta$, then on $(p_n, q_n)$, $M$ writes a sequence $r_n \in \mathrm{dom}(\theta)$ whose represented open set $U = \bigcup \{\nu(w) : w \ll r_n\}$ satisfies $|U \cap \{2n, 2n+1\}| = 1$.

- Since $U \cap \{2n, 2n+1\} \neq \emptyset$, at least one $w \ll r_n$ lies in slice $n$.
- For **every** $w \ll r_n$ in slice $n$, we have $\nu(w) \subseteq U$, so $\nu(w) \neq \{2n, 2n+1\}$ (in particular $w \neq c_n$).

Therefore, running $M(p_n, q_n)$ and stopping at the **first** emitted codeword $w \ll r_n$ in slice $n$ terminates and yields either $w \in \{a_n, b_n\}$ (implying $n \notin K$) or $w \in \{d_{n,s}, e_{n,s}\}$ (implying $H(n, s)$, hence $n \in K$), again deciding $K$.

By Lemma 3.4 (p. 6), the eight Definition 3.2 axioms ($\mathrm{CT}_2, \mathrm{SCT}_2, \mathrm{CT}_3, \mathrm{CT}_3', \mathrm{SCT}_3, \mathrm{CTy}, \mathrm{CTy}', \mathrm{SCTy}$) are invariant under equivalence of computable topological spaces. Moreover, invariance of $(\delta, \delta, \theta)$-computability of $t_0^\theta$ follows directly from $\delta \equiv \widetilde{\delta}$ and $\theta \equiv \widetilde{\theta}$ (Section 3, p. 6), and invariance of $\mathrm{CT}_0$ follows because $\widetilde{\nu} \le \widetilde{\theta}$ (via $u \mapsto \iota(u)1^\omega$) turns any $\mathrm{CT}_0$ realization on an equivalent space into a $(\widetilde{\delta}, \widetilde{\delta}, \widetilde{\theta})$-realization of $t_0^\theta$. Hence **no** computable topological space equivalent to $\mathbf{X}$ can satisfy $\mathrm{CT}_0$, any of the eight axioms above, or $(\delta, \delta, \theta)$-computability of $t_0^\theta$.
