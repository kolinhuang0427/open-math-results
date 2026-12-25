# Proof: Infiniteness of Variants `{2}`, `{3}`, and `{4}` in `RTA 2012.38`

## Theorem
In the axiomatic generalised Kuratowski closure-complement framework of Al-Hassani, Mahesar, Sacerdoti Coen, and Sorge (*RTA 2012*, *LIPIcs* 15:38–52, §2 Figure 1 & §5 Figure 5, with right-to-left word composition):
1. Under **Axiom 2** ($c(-x) = -i(x)$), the words $\{(--ci)^r : r \ge 0\}$ belong to pairwise distinct $\equiv$-classes. Hence $|S/{\equiv}| = \infty$ for variant `{2}`.
2. Under **Axiom 3** ($i(-x) = -c(x)$), the words $\{(--ic)^r : r \ge 0\}$ belong to pairwise distinct $\equiv$-classes. Hence $|S/{\equiv}| = \infty$ for variant `{3}`.
3. Under **Axiom 4** ($c(--x) = --c(x)$), the words $\{(--ici)^r : r \ge 0\}$ belong to pairwise distinct $\equiv$-classes. Hence $|S/{\equiv}| = \infty$ for variant `{4}`.

Moreover, in each witness model $(P_j, \le, i, c, -)$ ($j \in \{2, 3, 4\}$), the operator $-$ satisfies the full Galois pseudocomplement law $x \le -y \iff y \le -x$, and each model violates every other optional axiom in $\{1, 2, 3, 4, 5\} \setminus \{j\}$.

---

## General Shift-Invariant Poset Criterion

Let $T_+$ be a finite set of "positive" types, and let $D : T_+ \times T_+ \to \{0, 1, \infty\}$ satisfy:
- **(R)** $D(t, t) = 0$ for all $t \in T_+$;
- **(A)** for all distinct $t_1, t_2 \in T_+$, if $D(t_1, t_2) < \infty$ and $D(t_2, t_1) < \infty$, then $D(t_1, t_2) + D(t_2, t_1) \ge 1$;
- **(T)** $D(t_1, t_3) \le D(t_1, t_2) + D(t_2, t_3)$ for all $t_1, t_2, t_3 \in T_+$.

Define the poset $P = \{\bot, \top\} \cup ((T_+ \cup \{N\}) \times \mathbb{Z})$ with element notation $t_k := (t, k)$ and partial order $\le$ given by:
- $\bot \le x$ and $x \le \top$ for all $x \in P$ (and $\top \not\le x$ for $x \neq \top$, $x \not\le \bot$ for $x \neq \bot$);
- for $t_1, t_2 \in T_+$ and $k_1, k_2 \in \mathbb{Z}$: $t_{1, k_1} \le t_{2, k_2} \iff D(t_1, t_2) < \infty \text{ and } k_2 - k_1 \ge D(t_1, t_2)$;
- for $k_1, k_2 \in \mathbb{Z}$: $N_{k_1} \le N_{k_2} \iff k_1 \ge k_2$;
- no element of $T_+ \times \mathbb{Z}$ is comparable with any element of $\{N\} \times \mathbb{Z}$.

**Lemma 1 (Partial order).** $(P, \le)$ is a partial order.
*Proof.* Reflexivity holds by (R) and $k \ge k$. For antisymmetry, if $t_{1,k_1} \le t_{2,k_2} \le t_{1,k_1}$ with $t_1, t_2 \in T_+$, then $0 \ge D(t_1, t_2) + D(t_2, t_1)$, which by (A) forces $t_1 = t_2$ and hence $k_2 - k_1 \ge 0$ and $k_1 - k_2 \ge 0$, so $k_1 = k_2$. On $\{N\} \times \mathbb{Z}$ and $\{\bot, \top\}$, antisymmetry is immediate. For transitivity on $T_+ \times \mathbb{Z}$, if $t_{1,k_1} \le t_{2,k_2} \le t_{3,k_3}$, then $k_3 - k_1 = (k_3 - k_2) + (k_2 - k_1) \ge D(t_2, t_3) + D(t_1, t_2) \ge D(t_1, t_3)$ by (T). Transitivity on $\{N\} \times \mathbb{Z}$ and involving $\bot, \top$ is immediate. $\square$

**Lemma 2 (Shift-affine operator verification).** Suppose $i, c$ fix $\bot, \top$ ($f(\bot)=\bot, f(\top)=\top$), $-$ swaps $\bot, \top$ ($-(\bot)=\top, -(\top)=\bot$), and each $f \in \{i, c, -\}$ acts on each type $t \in T_+ \cup \{N\}$ either as a constant in $\{\bot, \top\}$ or as $f(t_k) = t'_{k + s(f,t)}$ for fixed $t' \in T_+ \cup \{N\}$ and $s(f, t) \in \{-1, 0, 1\}$. Then:
1. Every unary axiom (involving only a single variable $x$ and compositions of $i, c, -$) holds for all $x \in P$ iff it holds for all $x \in \{\bot, \top\} \cup \{t_0 : t \in T_+ \cup \{N\}\}$.
2. Monotonicity of $f \in \{i, c\}$ holds for all $x \le y$ in $P$ iff:
   - *(target sets)* $f(T_+ \times \{0\}) \subseteq (T_+ \times \mathbb{Z}) \cup \{\bot, \top\}$ and $f(N_0) \in (\{N\} \times \mathbb{Z}) \cup \{\bot, \top\}$;
   - *(positive pairs)* for all $t_1, t_2 \in T_+$ with $D(t_1, t_2) < \infty$: either $f(t_{1,0}) = \bot$ or $f(t_{2,0}) = \top$, or both lie in $T_+ \times \mathbb{Z}$ as $f(t_{1,0}) = t'_{1, s_1}$ and $f(t_{2,0}) = t'_{2, s_2}$ with $D(t'_1, t'_2) < \infty$ and $D(t_1, t_2) + s_2 - s_1 \ge D(t'_1, t'_2)$.
   *(Pairs involving $\bot, \top$ hold since $f(\bot) = \bot, f(\top) = \top$, and $N_{k_1} \le N_{k_2}$ holds automatically since $f(N_0) \in \{\bot, \top\}$ is constant while $f(N_0) = N_s$ gives $k_1 \ge k_2 \implies k_1 + s \ge k_2 + s$.)*
3. Antimonotonicity of $-$ holds for all $x \le y$ in $P$ iff:
   - *(target sets)* $-(T_+ \times \{0\}) \subseteq (\{N\} \times \mathbb{Z}) \cup \{\bot, \top\}$ and $-(N_0) \in (T_+ \times \mathbb{Z}) \cup \{\bot, \top\}$;
   - *(positive pairs)* for all $t_1, t_2 \in T_+$ with $D(t_1, t_2) < \infty$: either $-(t_{2,0}) = \bot$ or $-(t_{1,0}) = \top$, or both lie in $\{N\} \times \mathbb{Z}$ as $-(t_{1,0}) = N_{s_1}$ and $-(t_{2,0}) = N_{s_2}$ with $D(t_1, t_2) + s_2 - s_1 \ge 0$.
   *(Pairs involving $\bot, \top$ hold since $-(\bot) = \top, -(\top) = \bot$, and $N_{k_1} \le N_{k_2}$ holds automatically since $-(N_0) \in \{\bot, \top\}$ is constant while $-(N_0) = t'_s$ with $t' \in T_+$ gives $k_1 - k_2 \ge 0 = D(t', t')$ by (R), hence $-(N_{k_2}) = t'_{k_2+s} \le t'_{k_1+s} = -(N_{k_1})$.)*
4. In any poset where $-$ is antimonotone and $x \le --x$ holds for all $x$, the Galois pseudocomplement equivalence $x \le -y \iff y \le -x$ and quasi-idempotence $---x = -x$ follow automatically:
   - $x \le -y \implies --y \le -x$, and $y \le --y$ gives $y \le -x$; symmetry gives the converse.
   - $x \le --x \implies ---x \le -x$, while applying $z \le --z$ to $z = -x$ gives $-x \le ---x$; antisymmetry yields $---x = -x$.

*Proof.* Every claim follows directly by shifting $k_1, k_2$ by a common integer: $k_2 - k_1 \ge D(t_1, t_2)$ implies $(k_2 + s_2) - (k_1 + s_1) = (k_2 - k_1) + s_2 - s_1 \ge D(t_1, t_2) + s_2 - s_1$ (and for $-$ on $T_+$, $D(t_1, t_2) + s_2 - s_1 \ge 0$ implies $k_2 + s_2 \ge k_1 + s_1 \iff N_{k_2 + s_2} \le N_{k_1 + s_1}$). Necessity of the target-set clauses holds because any cross-sort image fails on $t_{1,0} \le t_{1,1}$ or $N_1 \le N_0$ (e.g., if $-(N_0) = N_s$, then $N_1 \le N_0$ would require $-(N_0) = N_s \le N_{s+1} = -(N_1)$, i.e., $s \ge s+1$, impossible; similarly for $-(t_{1,0}) = t'_s$, $f(t_{1,0}) = N_s$, and $f(N_0) = t'_s$). $\square$

In all three models below, every operator satisfies:
$$i(\bot) = c(\bot) = -(\top) = \bot, \qquad i(\top) = c(\top) = -(\bot) = \top.$$
All unary and binary conditions of Lemma 2 are also exhaustively checked in [verify.py](file:///Users/kolin/Documents/open-math/targets/al-hassani-rta2012.38-kuratowski-infinite/verify.py).

---

## Model 1: Variant `{2}` ($c- = -i$)

Let $T_+ = \{B, A, U, I\}$, so $P_2 = \{\bot, \top\} \cup (\{B, A, U, I, N\} \times \mathbb{Z})$.

**Distance matrix $D_2$ on $(B, A, U, I)$:**
| $t_1 \backslash t_2$ | $B$ | $A$ | $U$ | $I$ |
|---|---|---|---|---|
| $B$ | $0$ | $\infty$ | $\infty$ | $\infty$ |
| $A$ | $0$ | $0$ | $0$ | $0$ |
| $U$ | $1$ | $\infty$ | $0$ | $\infty$ |
| $I$ | $1$ | $1$ | $0$ | $0$ |

(That is, $A_k \le B_k$, $A_k \le I_k \le U_k \le B_{k+1}$, $I_k \le A_{k+1}$, and $t_k \le t_{k+1}$ for each $t \in T_+$.)

**Operators on $T_+ \cup \{N\}$:**
| $t$ | $i(t_k)$ | $c(t_k)$ | $-(t_k)$ |
|---|---|---|---|
| $B$ | $A_k$ | $\top$ | $N_{k-1}$ |
| $A$ | $A_k$ | $U_k$ | $N_{k-1}$ |
| $U$ | $I_k$ | $U_k$ | $N_k$ |
| $I$ | $I_k$ | $U_k$ | $N_k$ |
| $N$ | $\bot$ | $N_k$ | $B_{k+1}$ |

**Verification of all axioms on $P_2$:**
- *(R), (A), (T):* Diagonal is $0$; the only distinct pair with both $D_2(t_1,t_2)$ and $D_2(t_2,t_1)$ finite is $\{A, I\}$, with $D_2(A, I) + D_2(I, A) = 0 + 1 = 1 \ge 1$; triangle inequality holds (verified over all $4^3 = 64$ triples in `verify.py`).
- *Unary axioms at $k=0$:*
  - $B_0$: $i=A_0 \le B_0 \le \top = c$; $i(A_0)=A_0$, $c(\top)=\top$; $--B_0 = -N_{-1} = B_0$; $c(-B_0) = c(N_{-1}) = N_{-1} = -A_0 = -i(B_0)$; $i(-B_0) = \bot \le \bot = -c(B_0)$.
  - $A_0$: $i=A_0 \le A_0 \le U_0 = c$; $i(A_0)=A_0$, $c(U_0)=U_0$; $--A_0 = -N_{-1} = B_0 \ge A_0$; $c(-A_0) = N_{-1} = -A_0 = -i(A_0)$; $i(-A_0) = \bot \le N_0 = -c(A_0)$.
  - $U_0$: $i=I_0 \le U_0 \le U_0 = c$; $i(I_0)=I_0$, $c(U_0)=U_0$; $--U_0 = -N_0 = B_1 \ge U_0$ ($D_2(U,B)=1$); $c(-U_0) = N_0 = -I_0 = -i(U_0)$; $i(-U_0) = \bot \le N_0 = -c(U_0)$.
  - $I_0$: $i=I_0 \le I_0 \le U_0 = c$; $i(I_0)=I_0$, $c(U_0)=U_0$; $--I_0 = -N_0 = B_1 \ge I_0$ ($D_2(I,B)=1$); $c(-I_0) = N_0 = -I_0 = -i(I_0)$; $i(-I_0) = \bot \le N_0 = -c(I_0)$.
  - $N_0$: $i=\bot \le N_0 \le N_0 = c$; $i(\bot)=\bot$, $c(N_0)=N_0$; $--N_0 = -B_1 = N_0$; $c(-N_0) = c(B_1) = \top = -\bot = -i(N_0)$; $i(-N_0) = A_1 \le B_1 = -c(N_0)$.
  - $\bot, \top$: all hold trivially.
  - Thus **all Figure 1 axioms + Axiom 2 ($c- = -i$)** hold on $P_2$.
- *Monotonicity & antimonotonicity (all finite entries of $D_2$, writing $-(t_{2,k_2}) \le -(t_{1,k_1})$ for $k_2 - k_1 \ge D_2(t_1, t_2)$):*
  - $B \le B$ ($0$): $i: A \le A$ ($0$), $c: \top \le \top$, $-: N_{k_2-1} \le N_{k_1-1}$ ($0$; at $B_0 \le B_0$, $N_{-1} \le N_{-1}$).
  - $A \le B$ ($0$): $i: A \le A$ ($0$), $c: U \le \top$, $-: N_{k_2-1} \le N_{k_1-1}$ ($0$; at $A_0 \le B_0$, $N_{-1} \le N_{-1}$).
  - $A \le A$ ($0$): trivial.
  - $A \le U$ ($0$): $i: A \le I$ ($0$), $c: U \le U$ ($0$), $-: N_{k_2} \le N_{k_1-1}$ ($0+0-(-1)=1 \ge 0$; at $A_0 \le U_0$, $N_0 \le N_{-1}$).
  - $A \le I$ ($0$): $i: A \le I$ ($0$), $c: U \le U$ ($0$), $-: N_{k_2} \le N_{k_1-1}$ ($1 \ge 0$; at $A_0 \le I_0$, $N_0 \le N_{-1}$).
  - $U \le B$ ($1$): $i: I \le A$ ($1 \ge 1$), $c: U \le \top$, $-: N_{k_2-1} \le N_{k_1}$ ($1+(-1)-0=0 \ge 0$; at tight pair $U_0 \le B_1$, $-(B_1) = N_0 \le N_0 = -(U_0)$).
  - $U \le U$ ($0$): trivial.
  - $I \le B$ ($1$): $i: I \le A$ ($1 \ge 1$), $c: U \le \top$, $-: N_{k_2-1} \le N_{k_1}$ ($1+(-1)-0=0 \ge 0$; at tight pair $I_0 \le B_1$, $-(B_1) = N_0 \le N_0 = -(I_0)$).
  - $I \le A$ ($1$): $i: I \le A$ ($1 \ge 1$), $c: U \le U$ ($1 \ge 0$), $-: N_{k_2-1} \le N_{k_1}$ ($1+(-1)-0=0 \ge 0$; at tight pair $I_0 \le A_1$, $-(A_1) = N_0 \le N_0 = -(I_0)$).
  - $I \le U$ ($0$): $i: I \le I$ ($0$), $c: U \le U$ ($0$), $-: N_{k_2} \le N_{k_1}$ ($0$; at $I_0 \le U_0$, $N_0 \le N_0$).
  - $I \le I$ ($0$): trivial.
  - $N \le N$ ($0$): $i: \bot \le \bot$, $c: N \le N$, $-: B_{k_2+1} \le B_{k_1+1}$ for $k_1 \ge k_2$ ($0$).
- *Other axioms fail:* Axiom 1 fails at $U_0$ ($--U_0 = B_1 \neq U_0$); Axiom 3 fails at $N_0$ ($i(-N_0) = A_1 \neq B_1 = -c(N_0)$); Axiom 4 fails at $U_0$ ($c(--U_0) = \top \neq B_1 = --c(U_0)$); Axiom 5 fails at $U_0$ ($c(U_0) = U_0 \neq \top = -i(-U_0)$).

**Infinite family:** For every $k \in \mathbb{Z}$,
$$(--ci)(B_k) = --c(A_k) = --U_k = -N_k = B_{k+1}.$$
By induction, $(--ci)^r(B_0) = B_r$ for all $r \ge 0$. For any $0 \le r < s$, we have $B_r \le B_s$ (since $s - r > 0 = D_2(B, B)$) and $B_s \not\le B_r$ (since $r - s < 0 = D_2(B, B)$), so $B_r \neq B_s$. Therefore $(--ci)^r \not\equiv (--ci)^s$ for all $r \neq s$, proving $|S/{\equiv}| = \infty$ for `{2}`. $\square$

---

## Model 2: Variant `{3}` ($i- = -c$)

Let $T_+ = \{B, U, I\}$, so $P_3 = \{\bot, \top\} \cup (\{B, U, I, N\} \times \mathbb{Z})$.

**Distance matrix $D_3$ on $(B, U, I)$:**
| $t_1 \backslash t_2$ | $B$ | $U$ | $I$ |
|---|---|---|---|
| $B$ | $0$ | $0$ | $0$ |
| $U$ | $\infty$ | $0$ | $\infty$ |
| $I$ | $1$ | $0$ | $0$ |

(That is, $B_k \le I_k \le U_k$, $I_k \le B_{k+1}$, and $t_k \le t_{k+1}$ for each $t \in T_+$.)

**Operators on $T_+ \cup \{N\}$:**
| $t$ | $i(t_k)$ | $c(t_k)$ | $-(t_k)$ |
|---|---|---|---|
| $B$ | $B_k$ | $U_k$ | $N_{k-1}$ |
| $U$ | $I_k$ | $U_k$ | $\bot$ |
| $I$ | $I_k$ | $U_k$ | $N_k$ |
| $N$ | $\bot$ | $N_k$ | $B_{k+1}$ |

**Verification of all axioms on $P_3$:**
- *(R), (A), (T):* Diagonal is $0$; the only distinct pair with both entries finite is $\{B, I\}$ with $D_3(B, I) + D_3(I, B) = 0 + 1 = 1 \ge 1$; triangle inequality holds (all $3^3 = 27$ triples checked in `verify.py`).
- *Unary axioms at $k=0$:*
  - $B_0$: $i=B_0 \le B_0 \le U_0 = c$; idempotent; $--B_0 = -N_{-1} = B_0$; $c(-B_0) = N_{-1} = -B_0 = -i(B_0)$; $i(-B_0) = \bot = -U_0 = -c(B_0)$.
  - $U_0$: $i=I_0 \le U_0 \le U_0 = c$; idempotent; $--U_0 = -\bot = \top \ge U_0$; $c(-U_0) = \bot \le N_0 = -I_0 = -i(U_0)$; $i(-U_0) = \bot = -U_0 = -c(U_0)$.
  - $I_0$: $i=I_0 \le I_0 \le U_0 = c$; idempotent; $--I_0 = -N_0 = B_1 \ge I_0$ ($D_3(I,B)=1$); $c(-I_0) = N_0 = -I_0 = -i(I_0)$; $i(-I_0) = \bot = -U_0 = -c(I_0)$.
  - $N_0$: $i=\bot \le N_0 \le N_0 = c$; idempotent; $--N_0 = -B_1 = N_0$; $c(-N_0) = U_1 \le \top = -\bot = -i(N_0)$; $i(-N_0) = B_1 = -N_0 = -c(N_0)$.
  - $\bot, \top$: all hold trivially.
  - Thus **all Figure 1 axioms + Axiom 3 ($i- = -c$)** hold on $P_3$.
- *Monotonicity & antimonotonicity (all finite entries of $D_3$, writing $-(t_{2,k_2}) \le -(t_{1,k_1})$ for $k_2 - k_1 \ge D_3(t_1, t_2)$):*
  - $B \le U$ ($0$): $i: B \le I$ ($0$), $c: U \le U$ ($0$), $-: \bot \le N_{k_1-1}$.
  - $B \le I$ ($0$): $i: B \le I$ ($0$), $c: U \le U$ ($0$), $-: N_{k_2} \le N_{k_1-1}$ ($1 \ge 0$; at $B_0 \le I_0$, $N_0 \le N_{-1}$).
  - $I \le B$ ($1$): $i: I \le B$ ($1 \ge 1$), $c: U \le U$ ($1 \ge 0$), $-: N_{k_2-1} \le N_{k_1}$ ($1+(-1)-0 = 0 \ge 0$; at tight pair $I_0 \le B_1$, $-(B_1) = N_0 \le N_0 = -(I_0)$).
  - $I \le U$ ($0$): $i: I \le I$ ($0$), $c: U \le U$ ($0$), $-: \bot \le N_{k_1}$.
  - Diagonal pairs ($B \le B, U \le U, I \le I, N \le N$): trivial by (R) (and Lemma 2 target-set clauses hold on all entries).
- *Other axioms fail:* Axiom 1 fails at $I_0$ ($--I_0 = B_1 \neq I_0$); Axiom 2 fails at $U_0$ ($c(-U_0) = \bot \neq N_0 = -i(U_0)$); Axiom 4 fails at $I_0$ ($c(--I_0) = U_1 \neq \top = --c(I_0)$); Axiom 5 fails at $U_0$ ($c(U_0) = U_0 \neq \top = -i(-U_0)$).

**Infinite family:** For every $k \in \mathbb{Z}$,
$$(--ic)(B_k) = --i(U_k) = --I_k = -N_k = B_{k+1}.$$
By induction, $(--ic)^r(B_0) = B_r$ for all $r \ge 0$, with $B_r < B_s$ for all $0 \le r < s$. Therefore $(--ic)^r \not\equiv (--ic)^s$ for all $r \neq s$, proving $|S/{\equiv}| = \infty$ for `{3}`. $\square$

---

## Model 3: Variant `{4}` ($c-- = --c$)

Let $T_+ = \{B, A, U, I\}$, so $P_4 = \{\bot, \top\} \cup (\{B, A, U, I, N\} \times \mathbb{Z})$.

**Distance matrix $D_4$ on $(B, A, U, I)$:**
| $t_1 \backslash t_2$ | $B$ | $A$ | $U$ | $I$ |
|---|---|---|---|---|
| $B$ | $0$ | $\infty$ | $\infty$ | $\infty$ |
| $A$ | $0$ | $0$ | $0$ | $0$ |
| $U$ | $\infty$ | $\infty$ | $0$ | $\infty$ |
| $I$ | $1$ | $1$ | $0$ | $0$ |

(Same as $D_2$ except $D_4(U, B) = \infty$.)

**Operators on $T_+ \cup \{N\}$:**
| $t$ | $i(t_k)$ | $c(t_k)$ | $-(t_k)$ |
|---|---|---|---|
| $B$ | $A_k$ | $\top$ | $N_{k-1}$ |
| $A$ | $A_k$ | $U_k$ | $N_{k-1}$ |
| $U$ | $I_k$ | $U_k$ | $\bot$ |
| $I$ | $I_k$ | $U_k$ | $N_k$ |
| $N$ | $\bot$ | $N_k$ | $B_{k+1}$ |

**Verification of all axioms on $P_4$:**
- *(R), (A), (T):* Diagonal is $0$; the only distinct pair with both entries finite is $\{A, I\}$ with $D_4(A, I) + D_4(I, A) = 0 + 1 = 1 \ge 1$; triangle inequality holds (all $4^3 = 64$ triples checked in `verify.py`).
- *Unary axioms at $k=0$:*
  - $B_0$: $i=A_0 \le B_0 \le \top = c$; idempotent; $--B_0 = B_0$; $c(-B_0) = N_{-1} = -i(B_0)$; $i(-B_0) = \bot = -c(B_0)$; $c(--B_0) = \top = --\top = --c(B_0)$.
  - $A_0$: $i=A_0 \le A_0 \le U_0 = c$; idempotent; $--A_0 = B_0 \ge A_0$; $c(-A_0) = N_{-1} = -i(A_0)$; $i(-A_0) = \bot = -c(A_0)$; $c(--A_0) = c(B_0) = \top = --U_0 = --c(A_0)$.
  - $U_0$: $i=I_0 \le U_0 \le U_0 = c$; idempotent; $--U_0 = \top \ge U_0$; $c(-U_0) = \bot \le N_0 = -i(U_0)$; $i(-U_0) = \bot = -c(U_0)$; $c(--U_0) = c(\top) = \top = --U_0 = --c(U_0)$.
  - $I_0$: $i=I_0 \le I_0 \le U_0 = c$; idempotent; $--I_0 = B_1 \ge I_0$ ($D_4(I,B)=1$); $c(-I_0) = N_0 = -i(I_0)$; $i(-I_0) = \bot = -c(I_0)$; $c(--I_0) = c(B_1) = \top = --U_0 = --c(I_0)$.
  - $N_0$: $i=\bot \le N_0 \le N_0 = c$; idempotent; $--N_0 = N_0$; $c(-N_0) = \top = -i(N_0)$; $i(-N_0) = A_1 \le B_1 = -c(N_0)$; $c(--N_0) = N_0 = --c(N_0)$.
  - $\bot, \top$: all hold trivially.
  - Thus **all Figure 1 axioms + Axiom 4 ($c-- = --c$)** hold on $P_4$.
- *Monotonicity & antimonotonicity (all finite entries of $D_4$, writing $-(t_{2,k_2}) \le -(t_{1,k_1})$ for $k_2 - k_1 \ge D_4(t_1, t_2)$):*
  Same as $P_2$ without $(U, B)$, and replacing $-(U_k) = N_k$ by $-(U_k) = \bot$, which makes antimonotonicity on $A_{k_1} \le U_{k_2}$ ($\bot \le N_{k_1-1}$) and $I_{k_1} \le U_{k_2}$ ($\bot \le N_{k_1}$) trivial (and Lemma 2 target-set clauses hold on all entries).
- *Other axioms fail:* Axiom 1 fails at $U_0$ ($--U_0 = \top \neq U_0$); Axiom 2 fails at $U_0$ ($c(-U_0) = \bot \neq N_0 = -i(U_0)$); Axiom 3 fails at $N_0$ ($i(-N_0) = A_1 \neq B_1 = -c(N_0)$); Axiom 5 fails at $U_0$ ($c(U_0) = U_0 \neq \top = -i(-U_0)$).

**Infinite family:** For every $k \in \mathbb{Z}$,
$$(--ici)(B_k) = --i(c(A_k)) = --i(U_k) = --I_k = -N_k = B_{k+1}.$$
By induction, $(--ici)^r(B_0) = B_r$ for all $r \ge 0$, with $B_r < B_s$ for all $0 \le r < s$. Therefore $(--ici)^r \not\equiv (--ici)^s$ for all $r \neq s$, proving $|S/{\equiv}| = \infty$ for `{4}`. $\square$

---

## Remark (Note on Monotonicity and Table 2)
- In $P_2$ and $P_4$, note that $(--ci)^r \le (--ci)^{r+1}$ and $(--ici)^r \le (--ici)^{r+1}$ actually hold universally for $r \ge 1$ in the axiom system itself (for `{2}`, $i(x) \le ci(x) \le --ci(x)$ gives $i(x) \le i(--ci(x))$ and hence $--ci(x) \le (--ci)^2(x)$; for `{4}`, $i(x) \le ici(x) \le --ici(x)$ similarly gives $i(x) \le i(--ici(x))$ and hence $--ici(x) \le (--ici)^2(x)$). For `{3}`, the proof above needs only that $B_r \neq B_s$ in $P_3$ (where in fact $B_r < B_s$), without asserting universal chain ordering of $(--ic)^r$.
- The three finite cases in Table 2 of `RTA 2012.38` (`{1}`: 126/268, `{2,4}`: 35/57, `{3,4}`: 35/57) were already reported as verified via Octave in Mahesar (2014), §11.4 pp. 152–153 (Table 11.3), and are not claimed as new here.
