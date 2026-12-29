# Proof of Conjecture 3 in Gordeev & Weiermann (2010), *Phase transitions in Proof Theory*

**Source:** Lev Gordeev and Andreas Weiermann, *"Phase transitions in Proof Theory"*, *AofA'10, DMTCS proc. AM*, 2010, pp. 343–358 (`doi:10.46298/dmtcs.2771`), Section 2.3, Conjecture 3 (p. 348).

---

## Statement

Recall the combinatorial classes $C$ with additive weight function $|\cdot| : C \to \mathbb{N}_+$, iterated homeomorphic embedding with symmetric gap condition $E_C$, and canonical linearization $\le_C = \le[E_C, \nu_C, \rho_C]$ defined in Gordeev–Weiermann (2010, Appendix 1, pp. 353–355), where $\rho_C(a) := \min\{k \in \mathbb{N}_+ : a \in C_k\}$:

- $S^1 := \mathbb{N}_+$ with $|n| = n$, $E_{S^1} = {\le_{S^1}} = {\le}$, and $S^{d+1} := \mathrm{Se}[S^d]$ (nonempty finite sequences over $S^d$), with $|\langle s_0, \dots, s_m \rangle| = \sum_{j=0}^m |s_j|$, $S^1_k := \{1, \dots, k\}$, $S^{d+1}_k := \mathrm{Se}[S^d_k]$, and $E_{S^{d+1}} := E[\le_{S^d}]$.
- $TS^d := \mathrm{Tr}[S^d]$ (planted plane / ordered trees with vertex labels in $S^d$), with $|T| = \sum_{v \in T} (1 + |\ell(v)|)$, $TS^d_k := \mathrm{Tr}[S^d_k]$, and $E_{TS^d} := E[\le_{S^d}]$.
- $TT^1 := TS^1$, $TT^{d+1} := \mathrm{Tr}[TT^d]$, with $|T| = \sum_{v \in T} (1 + |\ell(v)|)$, $TT^1_k := TS^1_k$, $TT^{d+1}_k := \mathrm{Tr}[TT^d_k]$, and $E_{TT^{d+1}} := E[\le_{TT^d}]$.

For $a, R, \delta \in \mathbb{R}^+$ (computable positive reals), define:
$$\mathrm{SWP}(C, a) :\equiv (\forall K \in \mathbb{N}_+)(\exists M \in \mathbb{N}_+)(\forall x_0, \dots, x_M \in C)\Bigl((\forall i \le M)\bigl(|x_i| < K + \log_a(i+1)\bigr) \to (\exists i < j \le M)(x_i \mathrel{E_C} x_j)\Bigr),$$
$$\mathrm{SWP}(C, R, \delta) :\equiv (\forall K \in \mathbb{N})(\exists M \in \mathbb{N})(\forall x_0, \dots, x_M \in C)\Bigl((\forall i \le M)\bigl(|x_i| \le K + \delta \lceil \log_R(i+1) \rceil\bigr) \to (\exists i < j \le M)(x_i \mathrel{E_C} x_j)\Bigr).$$

The tableau of Theorem 1 (p. 347) consists of the triples $\langle T, C, t \rangle$:

| $T$ | $C$ | Threshold $t = \rho$ | $R = t^{-1}$ |
| --- | --- | --- | --- |
| $\mathrm{PA}$ | $S^2$ | $\frac{1}{2}$ | $2$ |
| $\Delta^1_1\mathrm{CA}$ | $S^3$ | $\frac{1}{3}$ | $3$ |
| $\Pi^0_1\mathrm{CA}_{<\phi(d)(0)}$ ($d>1$) | $S^{d+1}$ | $\frac{1}{d+1}$ | $d+1$ |
| $\Pi^1_1\mathrm{CA}_0$ | $TS^1 = TT^1$ | $\frac{1}{8}(\sqrt{17}-1)$ | $\frac{1}{2}(\sqrt{17}+1)$ |
| $\Delta^1_2\mathrm{CA}$ | $TS^2$ | $\frac{1}{4}(\sqrt{5}-1)$ | $\frac{1}{2}(\sqrt{5}+1)$ |
| $\Pi^1_1\mathrm{CA}_{<\phi(d)(0)}$ ($d>1$) | $TS^d$ | $\frac{1}{8}(\sqrt{d^2+16}-d)$ | $\frac{1}{2}(\sqrt{d^2+16}+d)$ |
| $\Pi^1_1\mathrm{CA}_0^{(d)}$ ($d>1$) | $TT^d$ | $\frac{1}{8}(\sqrt{17}-1)$ | $\frac{1}{2}(\sqrt{17}+1)$ |

**Theorem (Settlement of Conjecture 3).** For every $r \in \mathbb{R}^+$ and every triple $\langle T, C, t \rangle$ in the tableau above:
1. ($1^+$) $r \le t \implies \mathrm{PA} \vdash \mathrm{SWP}(C, r^{-1})$.
2. ($2$) $r > t \implies T \nvdash \mathrm{SWP}(C, r^{-1})$.

In fact, for every $C$ in the tableau, $\mathrm{PA} \vdash \mathrm{SWP}(C, R, 1)$ (where $R := t^{-1}$), which yields ($1^+$) as well as $1^+_t$ ($\delta \le 1 \implies \mathrm{PA} \vdash \mathrm{SWP}(C, R, \delta)$). Note that the case $C = S^2$ was previously established by Gordeev–Weiermann (2010, Section 3.1.2).

*Remark on Part 2 and reduction from $1^+_t$ to $1^+$.* Part 2 ($r > t \implies T \nvdash \mathrm{SWP}(C, r^{-1})$) is already proved in Theorem 1 of Gordeev–Weiermann (2010, Section 3.2 and Appendix 2, pp. 352–356). For Part $1^+$, notice that in every row $R = t^{-1} \ge 2 > 1$. For any computable $r \in \mathbb{R}^+$ with $r < t$, Theorem 1 already gives $\mathrm{PA} \vdash \mathrm{SWP}(C, r^{-1})$ (in fact Section 3.1.1 proves $\mathrm{SWP}(C, R, \delta)$ in $\mathrm{PA}$ for all $\delta < 1$); for $r = t$, we have $|x_i| < K + \log_{t^{-1}}(i+1) \implies |x_i| \le K + \lceil \log_R(i+1) \rceil$, so $\mathrm{PA} \vdash \mathrm{SWP}(C, R, 1)$ directly implies $\mathrm{PA} \vdash \mathrm{SWP}(C, t^{-1})$. Likewise, for any $\delta \le 1$, $\delta \lceil \log_R(i+1) \rceil \le \lceil \log_R(i+1) \rceil$, so $\mathrm{PA} \vdash \mathrm{SWP}(C, R, 1)$ implies $\mathrm{PA} \vdash \mathrm{SWP}(C, R, \delta)$.

Every argument below uses only elementary finite-sum and rational/integer arithmetic (no complex analysis, no singularity transfer theorems, and no differential calculus) and is directly formalizable in $\mathrm{PA}$.

---

## 1. Basic Order and Weight Preliminaries

Throughout, all objects live inside $\mathrm{PA}$ with standard arithmetical coding of finite sequences, finite ordered trees, and finite rational sums. The relations $E_C$, $\rho_C$, and $\le_C = \le[E_C, \nu_C, \rho_C]$ are arithmetical (Section 4.1.2, p. 355 of the paper).

### Lemma 1 (Properties of $E_C$, $\rho_C$, and $\le_C$)
For every class $C \in \{S^d, TS^d, TT^d\}$ ($d \ge 1$), $\mathrm{PA}$ proves:
1. $E_C$ is reflexive and transitive.
2. For every $k \in \mathbb{N}_+$, if $a \mathrel{E_C} b$ and $b \in C_k$, then $a \in C_k$. Equivalently, $a \mathrel{E_C} b \implies \rho_C(a) \le \rho_C(b)$.
3. $\le_C$ is reflexive, transitive, and total (i.e., $a \le_C b \lor b \le_C a$ for all $a, b \in C$), and satisfies $a \mathrel{E_C} b \implies a \le_C b$.
4. For all $a, b \in C$, $\neg(a \le_C b) \implies b \le_C a$ and $\rho_C(b) \le \rho_C(a)$.
5. For every $a \in C$, $\rho_C(a) \le |a|$; if $C = TT^1 = TS^1$, then $\rho_C(a) \le |a| - 1$.

**Proof.** We prove (1)–(3) by induction on $d$ (for each of the three hierarchies), noting that $\mathrm{PA}$ has induction and the least-number principle (LNP) for all arithmetical formulas; (4) and (5) follow directly.

First, for any fixed class $C$ with a fixed enumeration $\nu_C : \mathbb{N} \to C$ and any relation $E_C$ satisfying (1) and (2), we verify (3) for $\le_C = \le[E_C, \nu_C, \rho_C]$:
- *Reflexivity:* $\rho_C(a) = \rho_C(a)$ and $(\forall i)(\nu_C(i) \mathrel{E_C} a \leftrightarrow \nu_C(i) \mathrel{E_C} a)$.
- *Totality:* Given $a, b \in C$, compare $\rho_C(a)$ and $\rho_C(b)$. If $\rho_C(a) = \rho_C(b)$, either $(\forall i)(\nu_C(i) \mathrel{E_C} a \leftrightarrow \nu_C(i) \mathrel{E_C} b)$ (so $a \le_C b$ and $b \le_C a$), or by LNP there is a least $i \in \mathbb{N}$ where $\nu_C(i) \mathrel{E_C} a$ and $\nu_C(i) \mathrel{E_C} b$ have opposite truth values, yielding $a \le_C b$ (if $\nu_C(i) \mathrel{E_C} b$) or $b \le_C a$ (if $\nu_C(i) \mathrel{E_C} a$).
- *Transitivity:* Suppose $a \le_C b$ and $b \le_C c$. Then $\rho_C(a) \le \rho_C(b) \le \rho_C(c)$. If $\rho_C(a) < \rho_C(c)$, then $a \le_C c$. Otherwise $\rho_C(a) = \rho_C(b) = \rho_C(c)$. If $a, c$ agree on all $\nu_C(i)$, then $a \le_C c$. Otherwise let $i$ be the least index where $\nu_C(i) \mathrel{E_C} a \not\leftrightarrow \nu_C(i) \mathrel{E_C} c$. We claim $\nu_C(j) \mathrel{E_C} a \leftrightarrow \nu_C(j) \mathrel{E_C} b$ for all $j < i$: otherwise, letting $j_0 < i$ be the least index where $a$ and $b$ differ, $a \le_C b$ forces $\neg(\nu_C(j_0) \mathrel{E_C} a) \land \nu_C(j_0) \mathrel{E_C} b$, and agreement of $a, c$ below $i$ gives $\neg(\nu_C(j_0) \mathrel{E_C} c)$, contradicting $b \le_C c$ (since $b$ and $c$ would agree below $j_0$ and differ at $j_0$ with $\nu_C(j_0) \mathrel{E_C} b$ and $\neg(\nu_C(j_0) \mathrel{E_C} c)$). Thus $a, b, c$ all agree on all $j < i$. At index $i$, either $\nu_C(i) \mathrel{E_C} a$ differs from $\nu_C(i) \mathrel{E_C} b$ (so $a \le_C b$ gives $\neg(\nu_C(i) \mathrel{E_C} a)$ and hence $\nu_C(i) \mathrel{E_C} c$), or they agree (so $b \le_C c$ gives $\neg(\nu_C(i) \mathrel{E_C} b)$, hence $\neg(\nu_C(i) \mathrel{E_C} a) \land \nu_C(i) \mathrel{E_C} c$). In both cases $a \le_C c$.
- *Extension of $E_C$:* Suppose $a \mathrel{E_C} b$. By (2), $\rho_C(a) \le \rho_C(b)$. If $\rho_C(a) < \rho_C(b)$, then $a \le_C b$. If $\rho_C(a) = \rho_C(b)$, then by transitivity of $E_C$, $(\forall i)(\nu_C(i) \mathrel{E_C} a \to \nu_C(i) \mathrel{E_C} b)$. Hence either they agree on all $i$, or the least $i$ where they differ satisfies $\neg(\nu_C(i) \mathrel{E_C} a) \land \nu_C(i) \mathrel{E_C} b$. Thus $a \le_C b$.

Now we verify (1) and (2) inductively:
- *Base case $S^1 = \mathbb{N}_+$:* $E_{S^1} = {\le_{S^1}} = {\le}$ and $\rho_{S^1}(n) = n$; (1)–(3) are immediate.
- *Sequence step $C' = \mathrm{Se}[C]$ assuming (1)–(3) for $C$:* Reflexivity of $E[\le_C]$ uses the identity index map and reflexivity of $\le_C$ (with empty gaps). For transitivity, suppose $S = \langle s_0, \dots, s_m \rangle \mathrel{E[\le_C]} S' = \langle s'_0, \dots, s'_{m'} \rangle$ via strictly increasing indices $i_0 < \dots < i_m$ and $S' \mathrel{E[\le_C]} S'' = \langle s''_0, \dots, s''_{m''} \rangle$ via strictly increasing indices $j_0 < \dots < j_{m'}$. Put $\ell_r := j_{i_r}$; these are strictly increasing. By transitivity of $\le_C$, $s_r \le_C s'_{i_r} \le_C s''_{\ell_r}$. For any $r < m$ and any $\ell_r < t < \ell_{r+1}$, either $t = j_p$ for some $i_r < p < i_{r+1}$, in which case $\min\{s_r, s_{r+1}\} \le_C s'_p \le_C s''_t$, or $j_p < t < j_{p+1}$ for some $i_r \le p < i_{r+1}$, in which case both $s'_p$ and $s'_{p+1}$ are $\ge_C \min\{s_r, s_{r+1}\}$ (checking endpoints $p = i_r$ and $p+1 = i_{r+1}$ using $s_r \le_C s'_{i_r}$ and $s_{r+1} \le_C s'_{i_{r+1}}$), so $\min\{s_r, s_{r+1}\} \le_C \min\{s'_p, s'_{p+1}\} \le_C s''_t$ by transitivity and totality of $\le_C$. For (2), if $S \mathrel{E[\le_C]} S'$ and $S' \in \mathrm{Se}[C_k]$, then for each $r$ we have $s_r \le_C s'_{i_r}$ and $\rho_C(s'_{i_r}) \le k$, which by definition of $\le_C = \le[E_C, \nu_C, \rho_C]$ (or directly for $C = S^1$) forces $\rho_C(s_r) \le \rho_C(s'_{i_r}) \le k$, so $s_r \in C_k$ and $S \in \mathrm{Se}[C_k]$.
- *Tree step $C' = \mathrm{Tr}[C]$ assuming (1)–(3) for $C$:* Reflexivity of $E[\le_C]$ uses the identity map (no intermediate nodes on any edge image). For transitivity, suppose $h_1 : T_1 \to T_2$ and $h_2 : T_2 \to T_3$ are ordered homeomorphic embeddings with the symmetric gap condition with respect to $\le_C$. Then $h_2 \circ h_1 : T_1 \to T_3$ is an ordered homeomorphic embedding with $\ell(v) \le_C \ell(h_1(v)) \le_C \ell(h_2(h_1(v)))$. For any edge $(v, v')$ in $T_1$, let $h_1(v) = u_0, u_1, \dots, u_q = h_1(v')$ be the path in $T_2$ between $h_1(v)$ and $h_1(v')$; then $\ell(u_a) \ge_C \min\{\ell(v), \ell(v')\}$ for all $0 \le a \le q$ (for $a = 0, q$ directly, and for $0 < a < q$ by the gap condition for $h_1$). Every node $w$ on the path in $T_3$ from $h_2(u_0)$ to $h_2(u_q)$ is either $h_2(u_a)$ (so $\ell(w) \ge_C \ell(u_a) \ge_C \min\{\ell(v), \ell(v')\}$) or lies on the path between $h_2(u_a)$ and $h_2(u_{a+1})$ for some $0 \le a < q$ (so $\ell(w) \ge_C \min\{\ell(u_a), \ell(u_{a+1})\} \ge_C \min\{\ell(v), \ell(v')\}$). For (2), if $T_1 \mathrel{E[\le_C]} T_2$ via $h$ and $T_2 \in \mathrm{Tr}[C_k]$, then for every $v \in T_1$, $\ell(v) \le_C \ell(h(v))$ and $\rho_C(\ell(h(v))) \le k$, hence $\rho_C(\ell(v)) \le k$ and $T_1 \in \mathrm{Tr}[C_k]$.

For (4), $\neg(a \le_C b)$ implies $b \le_C a$ by totality, and hence $\rho_C(b) \le \rho_C(a)$ by the first clause of $\le_C$ (or directly for $S^1$).

For (5), induction on $d$: $\rho_{S^1}(n) = n = |n|$; for $\langle s_0, \dots, s_m \rangle \in \mathrm{Se}[C]$, $\rho_{C'}(\langle s_0, \dots, s_m \rangle) = \max_j \rho_C(s_j) \le \max_j |s_j| \le \sum_j |s_j|$; for $T \in \mathrm{Tr}[C]$, $\rho_{C'}(T) = \max_{v \in T} \rho_C(\ell(v)) \le \max_{v \in T} |\ell(v)| \le \sum_{v \in T} (1 + |\ell(v)|) - 1 = |T| - 1$. $\square$

*Note on the sequence embedding definition.* In Definition 1 (p. 354), the index tuple $i_0, \dots, i_m \le m'$ denotes strictly increasing indices $0 \le i_0 < i_1 < \dots < i_m \le m'$ (as confirmed by Section 3.1.2, p. 350, where $[K] = \langle K, \dots, K \rangle$ embeds into $x$ iff $x$ has a contiguous block of at least $K$ entries $\ge K$).

### Lemma 2 (Elementary Bernoulli / Exponential Tail Helpers)
1. For any real $\eta \ge 0$ and any $n \in \mathbb{N}$, $(1 + \eta)^n \ge 1 + n\eta$.
2. For any integer $m \ge 1$ and any real $0 \le x \le \frac{1}{2m}$, $(1 + x)^m < 2$.
3. For any $R > 1$, any $K \in \mathbb{N}$, and any $M \in \mathbb{N}$, letting $N_M := K + \lceil \log_R(M + 1) \rceil$, we have
   $$M + 1 \le R^{N_M - K} < R(M + 1), \qquad \text{hence } R^{N_M} < R^{K+1}(M + 1).$$
   Moreover, if $B > R$ and $n_0 \in \mathbb{N}$, then $M := B^{n_0}$ satisfies $N_M \ge n_0$.

**Proof.** (1) Trivial induction on $n$. (2) By the binomial theorem, $(1 + x)^m = 1 + \sum_{j=1}^m \binom{m}{j} x^j \le 1 + \sum_{j=1}^m \frac{m^j}{j!} (\frac{1}{2m})^j \le 1 + \sum_{j=1}^m 2^{-j} = 2 - 2^{-m} < 2$. (3) By definition of ceiling, $\log_R(M+1) \le \lceil \log_R(M+1) \rceil < \log_R(M+1) + 1$; exponentiating base $R$ gives the first display. For $M = B^{n_0}$ with $B > R$, $M + 1 > B^{n_0} > R^{n_0}$, so $\log_R(M+1) > n_0$ and $N_M = K + \lceil \log_R(M+1) \rceil \ge n_0$. $\square$

---

## 2. Family 1: Iterated Sequences $C = S^{d+1}$ ($d \ge 1$, $t = \frac{1}{d+1}$, $R = d+1$)

Fix $d \ge 1$, set $\rho := \frac{1}{d+1}$ and $R := d+1$, and write $I(z) := G_{S^d}(z) = \sum_{s \in S^d} z^{|s|}$. By induction on $m \ge 1$, $G_{S^1}(z) = \sum_{n \ge 1} z^n = \frac{z}{1-z}$ and for any $0 < r < \frac{1}{m}$,
$$G_{S^{m+1}}(r) = \sum_{\ell=1}^\infty G_{S^m}(r)^\ell = \frac{G_{S^m}(r)}{1 - G_{S^m}(r)} = \frac{r/(1-mr)}{1 - r/(1-mr)} = \frac{r}{1 - (m+1)r}$$
(whenever $G_{S^m}(r) < 1$, i.e., $r < \frac{1}{m+1}$). In particular, for all $0 < r < \frac{1}{d}$, $I(r) = \frac{r}{1 - dr}$, and $I(\rho) = 1$.

We prove $\mathrm{PA} \vdash \mathrm{SWP}(S^{d+1}, d+1, 1)$ (uniformly in $d \ge 1$). Fix $K \in \mathbb{N}$. If $K = 0$, no element of $S^{d+1}$ has weight $\le 0$, so $M = 0$ works vacuously. Assume $K \ge 1$, and set $W := K + 1 \ge 2$.

### Step 2.1: Dominating element $Z_K$ and forbidden-run class $\mathcal{H}_K$
Define $a_K^{(1)} := K + 1 \in S^1$, $a_K^{(m+1)} := \langle a_K^{(m)} \rangle \in S^{m+1}$, and $a_K := a_K^{(d)} \in S^d$. Then $|a_K| = W = K + 1$ and $\rho_{S^d}(a_K) = K + 1$. Set
$$Z_K := \langle \underbrace{a_K, \dots, a_K}_{K \text{ times}} \rangle \in S^{d+1}.$$
For any $x_0 = \langle u_0, \dots, u_m \rangle \in S^{d+1}$ with $|x_0| \le K$, since each $|u_j| \ge 1$ we have $m + 1 \le |x_0| \le K$, and each $u_j$ satisfies $\rho_{S^d}(u_j) \le |u_j| \le K < K + 1 = \rho_{S^d}(a_K)$, so $u_j \le_{S^d} a_K$ by Lemma 1(4). Mapping $j \mapsto i_j := j$ ($0 \le j \le m$) embeds $x_0$ into $Z_K$ with no gaps, so $x_0 \mathrel{E_{S^{d+1}}} Z_K$.

Let $\mathcal{H}_K$ be the set of all nonempty sequences $x = \langle s_0, \dots, s_\ell \rangle \in S^{d+1}$ that contain **no contiguous block of $K$ consecutive entries equal to $a_K$**. If $x \in S^{d+1}$ contains $K$ consecutive entries equal to $a_K$, then $Z_K \mathrel{E_{S^{d+1}}} x$ (with no gaps), and hence $x_0 \mathrel{E_{S^{d+1}}} x$ by transitivity (Lemma 1(1)). Therefore, if $x_0, \dots, x_M \in S^{d+1}$ is $E_{S^{d+1}}$-bad with $|x_0| \le K$, then $x_1, \dots, x_M$ are pairwise distinct elements of $\mathcal{H}_K$.

### Step 2.2: Exact rational radius boost for $\mathcal{H}_K$
Set
$$\delta := \frac{1}{8(d+1)^{K(K+1)+2}}, \qquad r_K := \frac{1}{d+1} + \delta, \qquad C_K := 4(d+1)^{K(K+1)}.$$
Define $P(r) := \sum_{j=0}^{K-1} r^{jW} = \frac{1 - r^{KW}}{1 - r^W}$. We verify the following exact inequalities:
1. Since $K \ge 1$, $K(K+1) \ge 2$, so $\delta \le \frac{1}{8(d+1)^4} < \frac{1}{4(d+1)^2}$. Hence $d(d+1)\delta < \frac{1}{4} < \frac{1}{2}$, and
   $$r_K < \frac{1}{d+1} + \frac{1}{4(d+1)^2} = \frac{4d+5}{4(d+1)^2} < \frac{1}{d}$$
   (since $4d^2 + 5d < 4d^2 + 8d + 4$). Also, since $d \ge 1$, $r_K \le \frac{1}{2} + \frac{1}{16} = \frac{9}{16} < \frac{2}{3}$, and since $W \ge 2$, $r_K^W \le \frac{81}{256} < \frac{1}{2}$.
2. Computing $I(r_K) - 1$ directly:
   $$I(r_K) - 1 = \frac{(d+1)r_K - 1}{1 - d r_K} = \frac{(d+1)\delta}{\frac{1}{d+1} - d\delta} = \frac{(d+1)^2 \delta}{1 - d(d+1)\delta} < 2(d+1)^2 \delta = \frac{1}{4(d+1)^{K(K+1)}} = \frac{\rho^{KW}}{4}.$$
3. Since $I(r_K) > 1$ and $r_K^W < \frac{1}{2}$, we have $I(r_K) - r_K^W > \frac{1}{2}$. Since $r_K > \rho$, we have $r_K^{KW} > \rho^{KW}$. Therefore,
   $$1 - \bigl(I(r_K) - r_K^W\bigr) P(r_K) = \frac{(1 - r_K^W) - (I(r_K) - r_K^W)(1 - r_K^{KW})}{1 - r_K^W} = \frac{1 - I(r_K) + r_K^{KW}\bigl(I(r_K) - r_K^W\bigr)}{1 - r_K^W} > \frac{-\frac{1}{4}\rho^{KW} + \frac{1}{2}\rho^{KW}}{1 - r_K^W} = \frac{\rho^{KW}}{4(1 - r_K^W)} > 0.$$
   In particular, $\bigl(I(r_K) - r_K^W\bigr) P(r_K) < 1$ and
   $$\frac{P(r_K)}{1 - \bigl(I(r_K) - r_K^W\bigr) P(r_K)} = \frac{1 - r_K^{KW}}{1 - I(r_K) + r_K^{KW}\bigl(I(r_K) - r_K^W\bigr)} < \frac{1}{\frac{1}{4}\rho^{KW}} = 4(d+1)^{K(K+1)} = C_K.$$

Now let $n \in \mathbb{N}$ be arbitrary. Every sequence in $\mathcal{H}_K \cup \{\varepsilon\}$ (where $\varepsilon$ is the empty sequence, $|\varepsilon| = 0$) decomposes uniquely as
$$a_K^{j_0}\, b_1\, a_K^{j_1}\, b_2 \cdots b_s\, a_K^{j_s}$$
with $s \ge 0$, $b_1, \dots, b_s \in S^d \setminus \{a_K\}$, and $0 \le j_0, \dots, j_s \le K - 1$. Since the weight of such a sequence is $\sum_{m=0}^s j_m W + \sum_{m=1}^s |b_m|$, and every term is nonnegative, the finite partial sum satisfies
$$\sum_{\substack{x \in \mathcal{H}_K \\ |x| \le n}} r_K^{|x|} \le \sum_{s=0}^n P(r_K)^{s+1} \bigl(I(r_K) - r_K^W\bigr)^s < \frac{P(r_K)}{1 - \bigl(I(r_K) - r_K^W\bigr) P(r_K)} < C_K.$$
(Here $s \le n$ because each $b_m$ has $|b_m| \ge 1$.) Since $0 < r_K < 1$, we have $r_K^{|x|} \ge r_K^n$ for all $|x| \le n$, and therefore
$$\#\{x \in \mathcal{H}_K : |x| \le n\} \le C_K \cdot r_K^{-n} \qquad \text{for all } n \in \mathbb{N}.$$

### Step 2.3: Explicit $M$ and conclusion
Set $\eta := (d+1)\delta = \frac{1}{8(d+1)^{K(K+1)+1}}$, $n_0 := 128(d+1)^{2K(K+1)+K+2}$, and $M := (d+1)^{n_0}$. Then $M \ge 2$ and
$$n_0 \eta = \frac{128(d+1)^{2K(K+1)+K+2}}{8(d+1)^{K(K+1)+1}} = 16(d+1)^{K(K+1)+K+1} = 4 C_K (d+1)^{K+1}.$$

Let $N_M := K + \lceil \log_{d+1}(M+1) \rceil$. Since $M + 1 > (d+1)^{n_0}$, we have $N_M \ge n_0$. Since $(d+1) r_K = 1 + \eta$, Lemma 2(1) and 2(3) yield
$$(d+1)^{N_M} < (d+1)^{K+1}(M+1), \qquad \bigl((d+1)r_K\bigr)^{N_M} \ge (1 + \eta)^{n_0} \ge 1 + n_0 \eta > 4 C_K (d+1)^{K+1}.$$
Hence
$$\#\{x \in \mathcal{H}_K : |x| \le N_M\} \le C_K r_K^{-N_M} = \frac{C_K (d+1)^{N_M}}{\bigl((d+1)r_K\bigr)^{N_M}} < \frac{C_K (d+1)^{K+1}(M+1)}{4 C_K (d+1)^{K+1}} = \frac{M + 1}{4} < M$$
(as $M \ge 2$). By the pigeonhole principle, among any $x_0, \dots, x_M \in S^{d+1}$ with $|x_i| \le K + \lceil \log_{d+1}(i+1) \rceil \le N_M$, if no $x_0 \mathrel{E_{S^{d+1}}} x_j$ ($j \ge 1$) holds, then $x_1, \dots, x_M$ are $M$ elements of $\{x \in \mathcal{H}_K : |x| \le N_M\}$, so there exist $1 \le i < j \le M$ with $x_i = x_j$, hence $x_i \mathrel{E_{S^{d+1}}} x_j$. This proves $\mathrm{PA} \vdash \mathrm{SWP}(S^{d+1}, d+1, 1)$ for all $d \ge 1$. $\square$

---

## 3. Family 2: Trees Labelled by Sequences $C = TS^d$ ($d \ge 1$, including $TT^1 = TS^1$)

Fix $d \ge 1$, and let $\rho := \frac{1}{8}(\sqrt{d^2+16} - d)$ and $R := \rho^{-1} = \frac{1}{2}(\sqrt{d^2+16} + d)$. Note that $\rho$ is the unique positive root of $4\rho^2 + d\rho - 1 = 0$, and $I(z) := G_{S^d}(z) = \frac{z}{1-dz}$ satisfies
$$\rho I(\rho) = \frac{\rho^2}{1 - d\rho} = \frac{1}{4}, \qquad 1 - d\rho = 4\rho^2.$$
Moreover, $d < R < d + 4$ (since $\sqrt{d^2+16} < d + 8 \iff 16 < 16d + 64$) and $R \ge \frac{1}{2}(\sqrt{17}+1) > \frac{5}{2} > 2$, so
$$\frac{1}{d+4} < \rho < \min\Bigl\{\frac{1}{d},\ \frac{2}{5}\Bigr\}.$$

We prove $\mathrm{PA} \vdash \mathrm{SWP}(TS^d, R, 1)$. Fix $K \in \mathbb{N}$. Every node in $TS^d$ has weight $1 + |\ell(v)| \ge 2$, so if $K \le 1$, no $x_0 \in TS^d$ has $|x_0| \le K$ and $M = 0$ suffices vacuously. Assume $K \ge 2$.

### Step 3.1: Universal tree $U_K$ and subtree-avoiding class $\mathcal{F}_K$
Let $a_K \in S^d$ be the element constructed in Section 2.1, so $|a_K| = K + 1$, $\rho_{S^d}(a_K) = K + 1$, and $u \le_{S^d} a_K$ for every $u \in S^d$ with $|u| \le K$. Define planted plane trees $U_0, U_1, \dots, U_K \in TS^d$ recursively:
- $U_0$ is the single-node tree labelled $a_K$ (weight $W_0 := K + 2$).
- For $m \ge 0$, $U_{m+1}$ has root labelled $a_K$ and exactly $K$ children, each equal to $U_m$ (weight $W_{m+1} := K + 2 + K W_m$).

Let $W_U := |U_K| = W_K \ge K + 2 \ge 4$.

**Claim.** For every $x_0 \in TS^d$ with $|x_0| \le K$, we have $x_0 \mathrel{E_{TS^d}} U_K$.

*Proof.* Since every node of $x_0$ has weight $\ge 2$, $x_0$ has at most $K$ nodes (in fact at most $\lfloor K/2 \rfloor$ nodes). Therefore every node has at most $K - 1 < K$ children, every root-to-leaf path has at most $K$ nodes (so height $\le K - 1 < K$), and every node label $u$ satisfies $|u| \le |x_0| - 1 < K$, hence $u \le_{S^d} a_K$. By induction on the height $h \le m$ of a tree $t \in TS^d$ with branching degree $\le K$ and all labels $\le_{S^d} a_K$, map the root of $t$ to the root of $U_m$ and map the $c \le K$ child subtrees of $t$, in left-to-right order, inductively into the first $c$ child subtrees of $U_m$. This ordered homeomorphic embedding maps every parent-child edge to a parent-child edge (so the symmetric gap condition holds vacuously) and satisfies $\ell(v) \le_{S^d} a_K = \ell(h(v))$. Taking $t = x_0$ and $m = K$ yields $x_0 \mathrel{E_{TS^d}} U_K$. $\square$

Let $\mathcal{F}_K$ be the set of all trees $T \in TS^d$ such that **no full subtree $T_v$ (rooted at any node $v \in T$) equals $U_K$**. If $T_v = U_K$ for some $v \in T$, then the inclusion map $U_K \hookrightarrow T$ gives $U_K \mathrel{E_{TS^d}} T$ (with no gaps), and hence $x_0 \mathrel{E_{TS^d}} T$ by transitivity (Lemma 1(1)) whenever $|x_0| \le K$. Therefore, in any $E_{TS^d}$-bad sequence $x_0, \dots, x_M \in TS^d$ with $|x_0| \le K$, the elements $x_1, \dots, x_M$ are pairwise distinct members of $\mathcal{F}_K$.

### Step 3.2: Elementary partial-sum bound for $G_{TS^d}$ and radius boost for $\mathcal{F}_K$
For any $q > 0$ and $N \in \mathbb{N}$, define the finite sums
$$G^{\le N}(q) := \sum_{\substack{T \in TS^d \\ |T| \le N}} q^{|T|}, \qquad f_K^{\le N}(q) := \sum_{\substack{T \in \mathcal{F}_K \\ |T| \le N}} q^{|T|}.$$

1. **Bound at $q = \rho$:** By induction on $N \ge 0$, $G^{\le N}(\rho) \le \frac{1}{2}$. For $N = 0$, $G^{\le 0}(\rho) = 0 \le \frac{1}{2}$. For $N \ge 1$, every $T \in TS^d$ with $|T| \le N$ consists of a root label $u \in S^d$ and a (possibly empty) ordered sequence of child subtrees in $TS^d$, each of weight $\le N - 2 \le N - 1$; hence
   $$G^{\le N}(\rho) \le \rho I(\rho) \sum_{c=0}^N \bigl(G^{\le N-1}(\rho)\bigr)^c < \frac{\rho I(\rho)}{1 - G^{\le N-1}(\rho)} \le \frac{1/4}{1 - 1/2} = \frac{1}{2}.$$
   Consequently:
   - For every $n \in \mathbb{N}$, $[z^n] G_{TS^d}(z) \cdot \rho^n \le G^{\le n}(\rho) \le \frac{1}{2}$, so $[z^n] G_{TS^d}(z) \le \frac{1}{2} \rho^{-n}$.
   - Since $U_K \in TS^d$ has weight $W_U$, we have $G^{\le W_U - 1}(\rho) + \rho^{W_U} \le G^{\le W_U}(\rho) \le \frac{1}{2}$, so $G^{\le W_U - 1}(\rho) \le \frac{1}{2} - \rho^{W_U}$.

2. **Explicit rational radius $r_K > \rho$:** Set
   $$\delta_K := \frac{1}{(d+4)^{W_U+5} W_U^2}, \qquad \delta_0 := \frac{1}{d(d+4)^2}.$$
   Note $\delta_K < \delta_0$ (since $d < d+4$ and $W_U + 5 \ge 9$). Choose a positive integer $s$ with $2^s > \frac{2}{\delta_K}$, and let $r_K = \frac{a}{2^s}$ be the least multiple of $2^{-s}$ satisfying $r_K > \rho + \frac{\delta_K}{2}$ (a bounded $\Delta_0$ search in $\mathrm{PA}$, since $4y^2 + dy - 1 > 0 \iff y > \rho$ for $y > 0$). Then
   $$\rho + \frac{\delta_K}{2} < r_K \le \rho + \frac{\delta_K}{2} + 2^{-s} < \rho + \delta_K.$$
   We check three pure-algebra inequalities for $r_K$:
   - *Upper bound on $r_K$ and $1 - d r_K$:* Since $\rho > \frac{1}{d+4}$,
     $$1 - d r_K = (1 - d\rho) - d(r_K - \rho) > 4\rho^2 - d\delta_0 = 4\rho^2 - \frac{1}{(d+4)^2} > 3\rho^2 > 2\rho^2 > 0.$$
     In particular $r_K < \frac{1}{d}$. For $d \ge 2$ this gives $r_K < \frac{1}{2}$; for $d = 1$, $r_K < \frac{2}{5} + \frac{1}{25} = \frac{11}{25} < \frac{1}{2}$. So $r_K < \frac{1}{2}$ for all $d \ge 1$.
   - *Inequality $2 r_K I(r_K) - r_K^{W_U} \le \frac{1}{2}$:* Since $2\rho I(\rho) = \frac{1}{2}$ and $r_K^{W_U} > \rho^{W_U}$, it suffices to check $2 r_K I(r_K) - 2\rho I(\rho) \le \rho^{W_U}$. Directly, since $r_K + \rho - d r_K \rho < r_K + \rho < 1$,
     $$2 r_K I(r_K) - 2\rho I(\rho) = \frac{2 r_K^2}{1 - d r_K} - \frac{2\rho^2}{1 - d\rho} = \frac{2(r_K - \rho)(r_K + \rho - d r_K \rho)}{(1 - d r_K)(1 - d\rho)} < \frac{2\delta_K}{2\rho^2 \cdot 4\rho^2} = \frac{\delta_K}{4\rho^4} < \frac{(d+4)^4 \delta_K}{4} = \frac{1}{4(d+4)^{W_U+1} W_U^2} < \rho^{W_U}.$$
   - *Base bound $G^{\le W_U - 1}(r_K) \le \frac{1}{2}$:* Since $r_K^n - \rho^n = (r_K - \rho)\sum_{j=0}^{n-1} r_K^j \rho^{n-1-j} \le n(r_K - \rho) r_K^{n-1}$ and $[z^n] G_{TS^d}(z) \le \frac{1}{2}\rho^{-n}$,
     $$G^{\le W_U - 1}(r_K) - G^{\le W_U - 1}(\rho) \le \sum_{n=2}^{W_U - 1} \frac{1}{2}\rho^{-n} \cdot n \delta_K r_K^{n-1} = \frac{\delta_K}{2\rho} \sum_{n=2}^{W_U - 1} n \Bigl(\frac{r_K}{\rho}\Bigr)^{n-1} \le \frac{\delta_K W_U^2}{4\rho} \Bigl(1 + \frac{\delta_K}{\rho}\Bigr)^{W_U}.$$
     Notice $\frac{\delta_K}{\rho} < (d+4)\delta_K = \frac{1}{(d+4)^{W_U+4} W_U^2} < \frac{1}{2 W_U}$, so Lemma 2(2) yields $(1 + \frac{\delta_K}{\rho})^{W_U} < 2$. Hence
     $$G^{\le W_U - 1}(r_K) - G^{\le W_U - 1}(\rho) < \frac{\delta_K W_U^2}{2\rho} < \frac{(d+4) \delta_K W_U^2}{2} = \frac{1}{2(d+4)^{W_U+4}} < \rho^{W_U},$$
     and therefore $G^{\le W_U - 1}(r_K) < (\frac{1}{2} - \rho^{W_U}) + \rho^{W_U} = \frac{1}{2}$.

3. **Induction for $f_K^{\le N}(r_K) \le \frac{1}{2}$:** We prove by induction on $N \ge 0$ that $f_K^{\le N}(r_K) \le \frac{1}{2}$.
   - *Base case $N < W_U$:* $f_K^{\le N}(r_K) \le G^{\le N}(r_K) \le G^{\le W_U - 1}(r_K) < \frac{1}{2}$.
   - *Inductive step ($N \ge W_U$):* Assume $f_K^{\le N-1}(r_K) \le \frac{1}{2}$. Let
     $$\mathcal{A}_N := \{T \in TS^d : |T| \le N \text{ and every child subtree of } \mathrm{root}(T) \text{ lies in } \mathcal{F}_K\}.$$
     Every $T \in \mathcal{F}_K$ with $|T| \le N$ belongs to $\mathcal{A}_N$. Moreover, the tree $U_K$ satisfies $|U_K| = W_U \le N$ and every child subtree of $\mathrm{root}(U_K)$ equals $U_{K-1}$; every subtree of $U_{K-1}$ has weight $\le W_{K-1} < W_U = |U_K|$, so $U_{K-1} \in \mathcal{F}_K$ and thus $U_K \in \mathcal{A}_N$. On the other hand, $U_K \notin \mathcal{F}_K$ (its root subtree is $U_K$). Every tree in $\mathcal{A}_N$ consists of a root label in $S^d$ and a (possibly empty) ordered sequence of child subtrees in $\mathcal{F}_K$ each of weight $\le N - 2 \le N - 1$. Therefore,
     $$f_K^{\le N}(r_K) + r_K^{W_U} \le \sum_{T \in \mathcal{A}_N} r_K^{|T|} \le r_K I(r_K) \sum_{c=0}^N \bigl(f_K^{\le N-1}(r_K)\bigr)^c < \frac{r_K I(r_K)}{1 - f_K^{\le N-1}(r_K)} \le 2 r_K I(r_K),$$
     and hence $f_K^{\le N}(r_K) \le 2 r_K I(r_K) - r_K^{W_U} \le \frac{1}{2}$.

4. **Counting bound:** Since $0 < r_K < 1$, for every $n \in \mathbb{N}$ we obtain
   $$\#\{T \in \mathcal{F}_K : |T| \le n\} \le r_K^{-n} f_K^{\le n}(r_K) \le \frac{1}{2} r_K^{-n}.$$

### Step 3.3: Explicit $M$ and conclusion
Set $n_0 := 4(d+4)^{K+1}(d+4)^{W_U+5} W_U^2$ (so $n_0 \delta_K = 4(d+4)^{K+1}$) and $M := (d+4)^{n_0}$. Since $R < d + 4$, Lemma 2(3) gives $N_M := K + \lceil \log_R(M+1) \rceil \ge n_0$ and $R^{N_M} < R^{K+1}(M+1)$. Since $r_K > \rho + \frac{\delta_K}{2}$ and $2\rho < 1$, we have
$$R r_K = 1 + R(r_K - \rho) > 1 + \frac{\delta_K}{2\rho} > 1 + \delta_K.$$
By Lemma 2(1), $(R r_K)^{N_M} \ge (1 + \delta_K)^{n_0} \ge 1 + n_0 \delta_K = 1 + 4(d+4)^{K+1} > 4 R^{K+1}$. Therefore,
$$\#\{T \in \mathcal{F}_K : |T| \le N_M\} \le \frac{1}{2} r_K^{-N_M} = \frac{R^{N_M}}{2(R r_K)^{N_M}} < \frac{R^{K+1}(M+1)}{8 R^{K+1}} = \frac{M + 1}{8} < M.$$
By the pigeonhole principle, any sequence $x_0, \dots, x_M \in TS^d$ with $|x_i| \le K + \lceil \log_R(i+1) \rceil \le N_M$ must contain $i < j \le M$ with $x_i \mathrel{E_{TS^d}} x_j$. This proves $\mathrm{PA} \vdash \mathrm{SWP}(TS^d, R, 1)$ for all $d \ge 1$ (and in particular for $TT^1 = TS^1$). $\square$

---

## 4. Family 3: Iterated Trees $C = TT^d$ ($d \ge 2$, $t = \frac{1}{8}(\sqrt{17}-1)$, $R = \frac{1}{2}(\sqrt{17}+1)$)

The case $d = 1$ ($TT^1 = TS^1$) is proved in Section 3. Fix $d \ge 2$, and set $\rho := \frac{1}{8}(\sqrt{17}-1)$ and $R := \rho^{-1} = \frac{1}{2}(\sqrt{17}+1)$, so $4\rho^2 + \rho - 1 = 0$ and $\frac{\rho^2}{1-\rho} = \frac{1}{4}$. Verify directly:
- $4(\frac{3}{8})^2 + \frac{3}{8} = \frac{15}{16} < 1$ and $4(\frac{2}{5})^2 + \frac{2}{5} = \frac{26}{25} > 1$, so $\frac{3}{8} < \rho < \frac{2}{5}$.
- Consequently $\frac{5}{2} < R < \frac{8}{3} < 3$, and $2\rho < \frac{4}{5} < 1$.

We prove $\mathrm{PA} \vdash \mathrm{SWP}(TT^d, R, 1)$ (in fact uniformly in $d \ge 2$). Note that if $K \le 1$, no $x_0 \in TT^d$ satisfies $|x_0| \le K$ (every node has weight $\ge 2$), so $M = 0$ works vacuously. Assume $K \ge 2$.

### Step 4.1: Uniform bounds on $G_{TT^j}$ and pointed trees $\mathcal{P}_j$
For each $j \ge 1$, $q > 0$, and $N \in \mathbb{N}$, define $G_j^{\le N}(q) := \sum_{x \in TT^j,\, |x| \le N} q^{|x|}$.

**Lemma 3.** For all $j \ge 1$, all $N \in \mathbb{N}$, and all $q \in (0, \rho]$, we have $G_j^{\le N}(q) \le \frac{1}{2}$. In particular, $\#\{x \in TT^j : |x| \le n\} \le \frac{1}{2} R^n$ for all $j \ge 1$ and $n \in \mathbb{N}$.

*Proof.* For $j = 1$ ($TT^1 = TS^1$), this is Section 3.2(1) (since $G_1^{\le N}(q) \le G_1^{\le N}(\rho) \le \frac{1}{2}$). For the step $j \to j+1$, assume $G_j^{\le N}(q) \le \frac{1}{2}$ for all $N$. We induct on $N$: $G_{j+1}^{\le 0}(q) = 0 \le \frac{1}{2}$; for $N \ge 1$, every $T \in TT^{j+1}$ with $|T| \le N$ has a root label in $TT^j$ of weight $\le N - 1$ and a (possibly empty) sequence of child subtrees in $TT^{j+1}$ each of weight $\le N - 2 \le N - 1$, so
$$G_{j+1}^{\le N}(q) \le q G_j^{\le N-1}(q) \sum_{c=0}^N \bigl(G_{j+1}^{\le N-1}(q)\bigr)^c < \frac{q \cdot \frac{1}{2}}{1 - \frac{1}{2}} = q \le \rho < \frac{1}{2}.$$
Setting $q = \rho < 1$, we get $\rho^n \#\{x \in TT^j : |x| \le n\} \le G_j^{\le n}(\rho) \le \frac{1}{2}$, hence $\#\{x \in TT^j : |x| \le n\} \le \frac{1}{2} R^n$. $\square$

For each $j \ge 1$, let $\mathcal{P}_j$ be the set of **pointed labelled trees** obtained from a tree $T \in TT^{j+1}$ by choosing a single distinguished node $v^* \in T$ and deleting its label (replacing it with a placeholder symbol $\circ$ of weight $0$). The weight of $S \in \mathcal{P}_j$ with $m$ nodes is
$$|S| := 1 + \sum_{v \ne v^*} \bigl(1 + |\ell(v)|\bigr) = m + \sum_{v \ne v^*} |\ell(v)| \ge 1.$$
Let $h_j(u) := \#\{S \in \mathcal{P}_j : |S| = u\}$.

**Lemma 4.** For all $j \ge 1$, all $N \in \mathbb{N}_+$, and all $q \in (0, \rho]$,
$$\sum_{u=1}^N h_j(u) q^u < 2.$$
Consequently, for every $j \ge 1$ and every rational $\eta > 0$, $\mathrm{PA}$ proves
$$(\exists W_1 \in \mathbb{N}_+)(\forall N \ge W_1)\Bigl(\forall q \in \mathbb{Q} \cap (0, \rho)\Bigr)\Bigl(\sum_{u=W_1}^N h_j(u) q^u < \eta\Bigr),$$
and hence (passing to the limit $q \uparrow \rho$) $\sum_{u=W_1}^N h_j(u) \rho^u \le \eta$ for all $N \ge W_1$.

*Proof.* Every $S \in \mathcal{P}_j$ with $|S| \le N$ has some number of nodes $m \in \{1, \dots, N\}$; there are $C_{m-1} = \frac{1}{m}\binom{2m-2}{m-1}$ planted plane tree shapes on $m$ nodes, $m$ choices for the distinguished node $v^*$, and $m - 1$ remaining nodes each labelled by an element of $TT^j$ of weight $\le N$. Using $m C_{m-1} = \binom{2m-2}{m-1} \le 4^{m-1}$, Lemma 3, and $q \le \rho < \frac{2}{5}$:
$$\sum_{u=1}^N h_j(u) q^u \le \sum_{m=1}^N m C_{m-1} q^m \bigl(G_j^{\le N}(q)\bigr)^{m-1} \le q \sum_{k=0}^{N-1} 4^k \Bigl(\frac{q}{2}\Bigr)^k = q \sum_{k=0}^{N-1} (2q)^k < \frac{q}{1 - 2q} < \frac{2/5}{1 - 4/5} = 2.$$
For the tail claim in $\mathrm{PA}$, suppose for contradiction that for every $W_1 \in \mathbb{N}_+$ there exist $N \ge W_1$ and a rational $q \in (0, \rho)$ (decidably characterized by $4q^2 + q < 1$) with $\sum_{u=W_1}^N h_j(u) q^u \ge \eta$. By $\Sigma_1$-induction on $s \in \mathbb{N}$, there exist $1 = W^{(0)} \le N^{(0)} < W^{(1)} \le N^{(1)} < \dots < W^{(s)} \le N^{(s)}$ and rationals $q_0, \dots, q_s \in (0, \rho)$ with $\sum_{u=W^{(a)}}^{N^{(a)}} h_j(u) q_a^u \ge \eta$ for all $0 \le a \le s$. Choosing $s := \lceil 2 / \eta \rceil$ and setting $q_* := \max_{0 \le a \le s} q_a \in (0, \rho)$, pairwise disjointness of the intervals $[W^{(a)}, N^{(a)}]$ and nonnegativity of $h_j(u)$ yield
$$\sum_{u=1}^{N^{(s)}} h_j(u) q_*^u \ge \sum_{a=0}^s \sum_{u=W^{(a)}}^{N^{(a)}} h_j(u) q_a^u \ge (s + 1)\eta > 2,$$
contradicting the first inequality. For fixed $N \ge W_1$, $\sum_{u=W_1}^N h_j(u) q^u$ is a finite polynomial in $q$, so being $< \eta$ for all rationals $q \in (0, \rho)$ implies $\sum_{u=W_1}^N h_j(u) \rho^u \le \eta$. $\square$

### Step 4.2: Nested template decomposition and monotonicity
For any $m \ge 2$ and any $x \in TT^m$, let $v^*(x)$ be the leftmost node of $x$ (in preorder) maximizing the label weight $|\ell(v)|$; let $S_{\mathrm{out}}(x) \in \mathcal{P}_{m-1}$ be obtained from $x$ by replacing $\ell(v^*(x))$ with $\circ$, and let $y(x) := \ell(v^*(x)) \in TT^{m-1}$. Then $|S_{\mathrm{out}}(x)| + |y(x)| = |x|$, and substituting $y(x)$ into $\circ$ recovers $x$ uniquely.

Iterating from $m = d$ down to $m = 2$, assign to every $x \in TT^d$ its tuple
$$\Psi_d(x) := \bigl(S(x),\, u^*(x)\bigr), \qquad S(x) := (S_d, S_{d-1}, \dots, S_2) \in \mathcal{P}_{d-1} \times \dots \times \mathcal{P}_1, \quad u^*(x) \in TT^1.$$
Define the **template weight** $w(x) = w(S(x)) := \sum_{j=1}^{d-1} |S_{j+1}| = |x| - |u^*(x)| \ge d - 1$. The map $\Psi_d$ is injective (plugging $u^*(x)$ into $\circ$ of $S_2$ yields $x^{(2)} \in TT^2$, plugging $x^{(2)}$ into $\circ$ of $S_3$ yields $x^{(3)} \in TT^3$, ..., plugging $x^{(d-1)}$ into $\circ$ of $S_d$ recovers $x$).

**Lemma 5 (Template monotonicity).** For any $x, x' \in TT^d$, if $S(x) = S(x')$ and $u^*(x) \le_{TT^1} u^*(x')$, then $x \mathrel{E_{TT^d}} x'$.

*Proof.* Write $S(x) = S(x') = (S_d, \dots, S_2)$, and let $x^{(1)} := u^*(x)$, ${x'}^{(1)} := u^*(x')$, and $x^{(m)} := S_m[x^{(m-1)}]$, ${x'}^{(m)} := S_m[{x'}^{(m-1)}]$ for $2 \le m \le d$ (where $S_m[y]$ denotes substituting $y$ into the unique placeholder $\circ$ of $S_m$). We prove $x^{(m)} \mathrel{E_{TT^m}} {x'}^{(m)}$ by induction on $m \in \{2, \dots, d\}$. For $m = 2$, $x^{(2)}$ and ${x'}^{(2)}$ share the exact same ordered tree shape and identical labels at every node except $\circ$, where $x^{(1)} \le_{TT^1} {x'}^{(1)}$; hence the identity map on nodes embeds $x^{(2)}$ into ${x'}^{(2)}$ with no gaps. For $m \to m+1$, the inductive hypothesis gives $x^{(m)} \mathrel{E_{TT^m}} {x'}^{(m)}$, so Lemma 1(3) yields $x^{(m)} \le_{TT^m} {x'}^{(m)}$; again the identity map embeds $S_{m+1}[x^{(m)}]$ into $S_{m+1}[{x'}^{(m)}]$ with no gaps. Taking $m = d$ gives $x \mathrel{E_{TT^d}} x'$. $\square$

### Step 4.3: Tail bound on heavy templates
Set
$$\eta := \frac{1}{2(d-1) 2^{d-2} \cdot 3^{K+1}}.$$
By Lemma 4 (applied to each $j \in \{1, \dots, d-1\}$ and taking the maximum $W_1$), $\mathrm{PA}$ proves there exists $W_1 \in \mathbb{N}_+$ such that $\sum_{u=W_1}^N h_j(u) \rho^u \le \eta$ for all $1 \le j \le d-1$ and all $N \ge W_1$. Set $W_0 := (d - 1) W_1$.

We claim that for every $n \in \mathbb{N}$,
$$\#\{x \in TT^d : |x| \le n \text{ and } w(x) \ge W_0\} \le (d - 1) 2^{d-2} \eta \cdot R^n = \frac{R^n}{2 \cdot 3^{K+1}}.$$
Indeed, if $n < W_0$ the set is empty and the bound holds trivially. If $n \ge W_0$, any $x$ with $w(x) = \sum_{j=1}^{d-1} |S_{j+1}| \ge (d-1) W_1$ satisfies $|S_{j+1}| \ge W_1$ for at least one $j \in \{1, \dots, d-1\}$. For each fixed $j$, injectivity of $\Psi_d$ and Lemma 3 (with $s := \sum_{m=1}^{d-1} u_m \le n$ and $\rho = R^{-1}$) give
$$\#\{x \in TT^d : |x| \le n,\ |S_{j+1}| \ge W_1\} \le \sum_{\substack{1 \le u_1, \dots, u_{d-1} \le n \\ u_j \ge W_1,\ \sum u_m \le n}} \Bigl(\prod_{m=1}^{d-1} h_m(u_m)\Bigr) \cdot \frac{1}{2} R^{n - \sum u_m}$$
$$\le R^n \Bigl(\prod_{\substack{1 \le m \le d-1 \\ m \ne j}} \sum_{u_m=1}^n h_m(u_m) \rho^{u_m}\Bigr) \Bigl(\sum_{u_j = W_1}^n h_j(u_j) \rho^{u_j}\Bigr) \le R^n \cdot 2^{d-2} \cdot \eta$$
by Lemma 4 (since $n \ge W_0 \ge W_1$ and $\sum_{u=1}^n h_m(u) \rho^u \le 2$ as the limit of the $< 2$ bound over $q \in (0, \rho)$). Summing over $j = 1, \dots, d-1$ yields the claimed inequality.

In particular, for every $m \in \mathbb{N}$, setting $N_m := K + \lceil \log_R(m+1) \rceil$, since $R < 3$ we have $R^{N_m} < R^{K+1}(m+1) < 3^{K+1}(m+1)$, and therefore
$$\#\{x \in TT^d : |x| \le N_m \text{ and } w(x) \ge W_0\} \le \frac{m + 1}{2} \qquad \text{for all } m \in \mathbb{N}. \tag{$\star$}$$

### Step 4.4: Bounded-depth radius boost for $TT^1_k$
For every integer $k \ge 1$, set $\delta_k := \frac{1}{24 \cdot 3^k}$ and define $p_k(y) := 4 y^2 \sum_{a=0}^{k-1} y^a$. Note $p_k(\rho) = 4\rho^2 \frac{1-\rho^k}{1-\rho} = 1 - \rho^k$. Choose a positive integer $s_k$ with $2^{s_k} > \frac{2}{\delta_k}$ and let $r_k = \frac{a}{2^{s_k}}$ be the least multiple of $2^{-s_k}$ satisfying $r_k > \rho + \frac{\delta_k}{2}$ (bounded $\Delta_0$ search via $4y^2 + y - 1 > 0 \iff y > \rho$). Then $\rho + \frac{\delta_k}{2} < r_k < \rho + \delta_k$. Since $\rho < \frac{2}{5}$ and $\delta_k \le \frac{1}{72} < \frac{1}{10}$, we have $r_k < \frac{1}{2}$. Moreover, since $\rho > \frac{3}{8} > \frac{1}{3}$, we have $\delta_k < \frac{\rho^k}{24}$, and using $r_k^{a+2} - \rho^{a+2} \le (a+2)(r_k - \rho) r_k^{a+1}$ and $\sum_{a=0}^{k-1} (a+2) 2^{-a} < \sum_{a=0}^\infty (a+2) 2^{-a} = \frac{1}{(1-1/2)^2} + \frac{1}{1-1/2} = 6$ (finite telescoping: writing $S_k = \sum_{a=0}^{k-1} (a+2) 2^{-a}$, we have $S_k = 2S_k - S_k = 4 + \sum_{a=1}^{k-1} 2^{-(a-1)} - (k+1)2^{-(k-1)} < 4 + 2 = 6$):
$$p_k(r_k) - p_k(\rho) = 4 \sum_{a=0}^{k-1} (r_k^{a+2} - \rho^{a+2}) \le 4\delta_k \cdot \frac{1}{2} \sum_{a=0}^{k-1} (a+2) 2^{-a} < 12 \delta_k < \frac{\rho^k}{2},$$
so $p_k(r_k) < 1 - \frac{\rho^k}{2} < 1$. By induction on $N \ge 0$, letting $G_{1,k}^{\le N}(r_k) := \sum_{u \in TT^1_k,\, |u| \le N} r_k^{|u|}$, we have $G_{1,k}^{\le 0}(r_k) = 0 \le \frac{1}{2}$ and
$$G_{1,k}^{\le N}(r_k) \le \Bigl(r_k^2 \sum_{a=0}^{k-1} r_k^a\Bigr) \sum_{c=0}^N \bigl(G_{1,k}^{\le N-1}(r_k)\bigr)^c < \frac{p_k(r_k)/4}{1 - 1/2} = \frac{p_k(r_k)}{2} < \frac{1}{2}.$$
Hence, since $0 < r_k < 1$,
$$\#\{u \in TT^1_k : |u| \le n\} \le \frac{1}{2} r_k^{-n} \qquad \text{for all } k \ge 1,\ n \in \mathbb{N}. \tag{$\star\star$}$$

### Step 4.5: Finite-template tower induction and conclusion
Let $\mathcal{S} := \{S \in \mathcal{P}_{d-1} \times \dots \times \mathcal{P}_1 : w(S) < W_0\}$, and set $Q := |\mathcal{S}|$. Since $\mathcal{S}$ is finite, $Q$ is a finite natural number depending only on $d$ and $K$. If $Q = 0$, then by ($\star$) with $m = 0$ no $x_0 \in TT^d$ satisfies $|x_0| \le K$ (since $w(x_0) \ge W_0$ would yield $1 \le \frac{1}{2}$), so $M = 0$ suffices vacuously. Assume $Q \ge 1$.

Define integers $M_0 < M_1 < \dots < M_Q$ recursively in $\mathrm{PA}$ (via $\Sigma_1$-induction on $t \le Q$):
- $M_0 := 0$.
- Given $M_t$, let $k_t := K + \lceil \log_2(M_t + 1) \rceil \ge 1$, let $n_t := 48 Q \cdot 3^{K + 1 + k_t}$, and set
  $$M_{t+1} := \max\bigl\{4Q(M_t + 1) + 1,\ 3^{n_t}\bigr\}.$$
(Notice $M_Q$ is bounded by an elementary-height tower of length $Q$, which is primitive recursive and totally provable in $\mathrm{PA}$.)

Put $M := M_Q$. Suppose for contradiction that $x_0, \dots, x_M \in TT^d$ is an $E_{TT^d}$-bad sequence with $|x_i| \le K + \lceil \log_R(i+1) \rceil \le N_i$ for all $0 \le i \le M$.

**Claim.** For every $t \in \{0, 1, \dots, Q\}$, there exist $t + 1$ pairwise distinct templates $S_0, \dots, S_t \in \mathcal{S}$ and indices $j_0, \dots, j_t \in \{0, \dots, M_t\}$ such that $S(x_{j_s}) = S_s$ for all $0 \le s \le t$.

*Proof.* By $\Delta_0$-induction on $t$ (note the predicate depends only on the finite sequence $x_0, \dots, x_M$ and the syntactic map $S(\cdot)$).
- *Base case $t = 0$:* Since $|x_0| \le K = N_0$, inequality ($\star$) at $m = 0$ gives $\#\{x \in TT^d : |x| \le K,\ w(x) \ge W_0\} \le \frac{1}{2}$, hence $= 0$. Thus $w(x_0) < W_0$, so $S_0 := S(x_0) \in \mathcal{S}$ with $j_0 := 0 \le M_0$.
- *Inductive step ($t \to t+1$, for $0 \le t \le Q - 1$):* Assume $S_0, \dots, S_t \in \mathcal{S}$ are distinct and $S(x_{j_s}) = S_s$ with $j_s \le M_t$. Consider the $M_{t+1} + 1$ indices $i \in \{0, 1, \dots, M_{t+1}\}$. We bound how many satisfy $w(x_i) \ge W_0$ or $S(x_i) \in \{S_0, \dots, S_t\}$:
  1. Those with $w(x_i) \ge W_0$: since $|x_i| \le N_{M_{t+1}}$, inequality ($\star$) gives at most $\frac{M_{t+1} + 1}{2}$ indices.
  2. Those with $i \le M_t$: exactly $M_t + 1$ indices. Since $Q \ge 1$ and $M_{t+1} \ge 4Q(M_t + 1) + 1 \ge 4(M_t + 1) + 1$, we have $M_t + 1 < \frac{M_{t+1} + 1}{4}$.
  3. Those with $i > M_t$ and $S(x_i) = S_s$ (for a fixed $s \in \{0, \dots, t\}$): since $j_s \le M_t < i$ and the sequence is $E_{TT^d}$-bad, we have $\neg(x_{j_s} \mathrel{E_{TT^d}} x_i)$. Because $S(x_{j_s}) = S(x_i)$, Lemma 5 implies $\neg\bigl(u^*(x_{j_s}) \le_{TT^1} u^*(x_i)\bigr)$. By Lemma 1(4) and 1(5), and since $R > 2$,
     $$\rho_{TT^1}\bigl(u^*(x_i)\bigr) \le \rho_{TT^1}\bigl(u^*(x_{j_s})\bigr) \le |u^*(x_{j_s})| \le |x_{j_s}| \le N_{M_t} = K + \lceil \log_R(M_t + 1) \rceil \le K + \lceil \log_2(M_t + 1) \rceil = k_t.$$
     Thus $u^*(x_i) \in TT^1_{k_t}$ and $|u^*(x_i)| \le |x_i| \le N_{M_{t+1}}$. Since $\Psi_d$ is injective and $S(x_i) = S_s$ is fixed, distinct such $i$ yield distinct core labels $u^*(x_i)$. By ($\star\star$), Lemma 2(1), and Lemma 2(3) (using $R < 3$, $M_{t+1} \ge 3^{n_t} \implies N_{M_{t+1}} \ge n_t$, $R r_{k_t} > 1 + \frac{\delta_{k_t}}{2\rho} > 1 + \delta_{k_t}$, and $n_t \delta_{k_t} = 2Q \cdot 3^{K+1} > 2Q R^{K+1}$), the number of such indices for each fixed $s$ is at most
     $$\#\{u \in TT^1_{k_t} : |u| \le N_{M_{t+1}}\} \le \frac{1}{2} r_{k_t}^{-N_{M_{t+1}}} = \frac{R^{N_{M_{t+1}}}}{2(R r_{k_t})^{N_{M_{t+1}}}} < \frac{R^{K+1}(M_{t+1} + 1)}{2(1 + n_t \delta_{k_t})} < \frac{M_{t+1} + 1}{4Q}.$$
     Summing over the $t + 1 \le Q$ values of $s$ gives at most $\frac{t+1}{4Q}(M_{t+1} + 1) \le \frac{M_{t+1} + 1}{4}$ indices.

  Combining (1)–(3), strictly fewer than $\frac{M_{t+1}+1}{2} + \frac{M_{t+1}+1}{4} + \frac{M_{t+1}+1}{4} = M_{t+1} + 1$ indices in $\{0, \dots, M_{t+1}\}$ are covered. Hence there exists $j_{t+1} \in \{M_t + 1, \dots, M_{t+1}\}$ with $w(x_{j_{t+1}}) < W_0$ and $S_{t+1} := S(x_{j_{t+1}}) \notin \{S_0, \dots, S_t\}$. $\square$

Applying the claim at $t = Q$ produces $Q + 1$ pairwise distinct elements of $\mathcal{S}$, contradicting $|\mathcal{S}| = Q$. Therefore $\mathrm{PA} \vdash \mathrm{SWP}(TT^d, R, 1)$ for all $d \ge 2$. $\square$

---

## 5. Summary of Formal Verification

The accompanying zero-float pure-integer script [verify.py](file:///Users/kolin/Documents/open-math/targets/gordeev-weiermann-dmtcs2771-sharp-swp/verify.py) (AST-audited: imports only `ast` and `sys`, uses only integer `+`, `-`, `*`) exhaustively checks:
- Exact generating-function identities and counts against brute-force enumerations for $S^d$ ($d=1,2,3$), $\mathcal{H}_K$ ($(d,K)=(1,2),(1,3),(2,2)$), $TS^d$ ($d=1,2$), $TT^d$ ($d=1,2,3$), $TT^1_k$ ($k=1,2,3$), and pointed trees $\mathcal{P}_1, \mathcal{P}_2$.
- Dominating embeddings $x_0 \mathrel{E_{S^{d+1}}} Z_K$ for all $|x_0| \le K$ ($(d,K) = (1,1\text{–}4), (2,1\text{–}3)$) and $x_0 \mathrel{E_{TS^d}} U_K$ for all $|x_0| \le K$ ($(d,K) = (1,2\text{–}4), (2,2\text{–}3)$) with explicit symmetric-gap checks.
- Exact cleared-denominator integer verifications of the explicit radius-boost inequalities for Family 1 ($\delta, r_K, C_K$), Family 2 ($\delta_K, r_K, 2 r_K I(r_K) - r_K^{W_U} \le \frac{1}{2}$, $G^{\le W_U - 1}(r_K) < \frac{1}{2}$, and inductive $f_K^{\le N}(r_K) \le \frac{1}{2}$), and Family 3 ($\frac{3}{8} < \rho < \frac{2}{5}$, $\frac{5}{2} < R < 3$, $\sum_{u=1}^N h_j(u) q^u < 2$, $p_k(r_k) < 1$ for $k = 1,2,3,4$, and finite telescoping $\sum_{a=0}^{k-1} (a+2) 2^{-a} < 6$).
- Injectivity, weight additivity, and template monotonicity of $\Psi_d$ on all enumerated trees in $TT^2$ and $TT^3$, plus Bernoulli and tower inequalities.
