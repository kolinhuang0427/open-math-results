# Disproof of the Non-Measurable Analogue of Theorem 17 in ECCC TR07-125 (Juma–Kabanets–Rackoff–Shpilka 2007/2009)

**Target:** ECCC TR07-125 (Ali Juma, Valentine Kabanets, Charles Rackoff, and Amir Shpilka, *"The Black-Box Query Complexity of Polynomial Summation"*, Oct 2007, Theorem 17 p. 12 and §6 Open Questions p. 14; unchanged in the May 29, 2008 journal preprint `JKRS.pdf` and published in *Computational Complexity* 18(1):59–79, 2009):

> **Theorem 17 (measurable case).** *Suppose there is a possibly infinite list of algorithms $A_1, \dots, A_i, \dots$ acting in a measurable way such that the following holds. For every polynomial $p \in \mathbb{R}[x_1, \dots, x_n]$ of degree at most $2$ in each variable, there is an algorithm $A_i$ on the list that given oracle access to $p$, queries $p$ (possibly adaptively) at most $k$ times and outputs $\sum_{\bar b \in \{0,1\}^n} p(\bar b)$. Then $k \ge 2^n$.*
>
> **Open question (§6, p. 14).** *It is also an open question whether the result of Theorem 17 continues to hold if algorithms are not restricted to act in a measurable way (although any reasonable model of computation is "measurable").*

*(Here, matching TR07-125 p. 12, "a possibly infinite list $A_1, \dots, A_i, \dots$" denotes a countable, i.e., $\mathbb{N}$-indexed, list of deterministic oracle procedures $(q, f_1, \dots, f_k)$ over $\mathbb{R}$ without any computability or measurability restriction on the functions $f_j$. If uncountably many procedures were permitted, $k = 0$ would already succeed trivially by listing one constant procedure per $c \in \mathbb{R}$.)*

---

## Main Theorem

**Theorem 1 (ZFC Disproof with $k = 1$ Non-Adaptive Query).** Working in $\mathsf{ZFC}$ (with **no** Continuum Hypothesis or extra set-theoretic axioms), for **every** integer $n \ge 1$ there exists a **countable** family of **1-query non-adaptive** deterministic oracle procedures $\{B_{r,e} : r \in \mathbb{N}_{\ge 1},\, e \in \mathbb{N}\}$ — each given by a fixed query point $q_r \in \mathbb{R}^n$ and a total function $g_{r,e} : \mathbb{R} \to \mathbb{R}$ — such that for **every** polynomial $p \in \mathbb{R}[x_1, \dots, x_n]$ of degree at most $2$ in each variable, there exist $r \in \mathbb{N}_{\ge 1}$ and $e \in \mathbb{N}$ for which
$$g_{r,e}\bigl(p(q_r)\bigr) \;=\; \sum_{\bar b \in \{0,1\}^n} p(\bar b).$$
(In fact, $B_{r,e}$ recovers the entire polynomial $p$ itself from the single query $p(q_r)$, and for cofinitely many $r \in \mathbb{N}_{\ge 1}$ there exists $e \in \mathbb{N}$ that succeeds on $p$.)

Therefore, dropping measurability breaks Theorem 17 maximally for every $n \ge 1$: the minimum query complexity drops from $2^n$ to **$k = 1$** (which is exact, since $k = 0$ fails: countably many constant procedures cover at most countably many sums in $\mathbb{R}$, missing uncountably many constant polynomials $p \equiv c$).

**Corollary 2 (Unbounded Degree).** In $\mathsf{ZFC}$, for every $n \ge 1$, there is a countable family of 1-query non-adaptive deterministic oracle procedures $\{B^{(d)}_{r,e} : d, r \in \mathbb{N}_{\ge 1},\, e \in \mathbb{N}\}$ such that for **every** polynomial $p \in \mathbb{R}[x_1, \dots, x_n]$ (of arbitrary finite degree), some procedure makes $1$ query and outputs $\sum_{\bar b \in \{0,1\}^n} p(\bar b)$ (indeed recovers $p$ itself).

**Remark (Set-Theoretic Necessity of Choice).** Our construction uses the Axiom of Choice (to well-order infinite networks and choose enumerations of countable sets). By contrast, in $\mathsf{ZF} + \mathsf{DC}$ together with *"every subset of $\mathbb{R}$ is Lebesgue measurable"* (consistent relative to an inaccessible cardinal by Solovay 1970), every function $f : \mathbb{R}^t \to \mathbb{R}^s$ is Lebesgue measurable, so the hypothesis of Theorem 17 holds automatically and forces $k \ge 2^n$ (though note that the standard Gaussian proof in TR07-125 uses Fubini's theorem / countable additivity, both valid in $\mathsf{ZF} + \mathsf{DC}$). Thus the lower bound $k \ge 2^n$ for arbitrary oracle procedures fails in $\mathsf{ZFC}$ (dropping all the way to $k = 1$) and requires ruling out non-measurable functions.

---

## Proof of Theorem 1

The argument adapts the network-tree decomposition of Roy O. Davies (*"Covering the plane with denumerably many curves"*, *J. London Math. Soc.* 38 (1963), 433–438) from planar lines (mesh $2$) to $D$-dimensional Vandermonde hyperplanes (mesh $D = 3^n$). Every step is proved self-containedly below in pure $\mathsf{ZFC}$.

Fix $n \ge 1$ and set $D := 3^n \ge 3$. Let $V \subseteq \mathbb{R}[x_1, \dots, x_n]$ be the $\mathbb{R}$-vector space of polynomials of degree at most $2$ in each variable, so $\dim_{\mathbb{R}} V = D$.

### Step 1. Moment-Curve Hyperplanes and Vandermonde Uniqueness

For each integer $d \in \{0, 1, \dots, D - 1\}$, write $d = \sum_{i=0}^{n-1} d_i 3^i$ in base $3$ ($d_i \in \{0, 1, 2\}$) and define the monomial $m_d(x_1, \dots, x_n) := \prod_{i=0}^{n-1} x_{i+1}^{d_i}$. The $D$ monomials $m_0, \dots, m_{D-1}$ form a basis of $V$.

For each positive integer $r \in \mathbb{N}_{\ge 1}$, define the query point
$$q_r := \bigl(r,\, r^3,\, r^9,\, \dots,\, r^{3^{n-1}}\bigr) \in \mathbb{R}^n.$$
Then for every $d \in \{0, \dots, D - 1\}$ and every $r \in \mathbb{N}_{\ge 1}$,
$$m_d(q_r) = \prod_{i=0}^{n-1} (r^{3^i})^{d_i} = r^{\sum_{i=0}^{n-1} d_i 3^i} = r^d.$$
Hence for any $p = \sum_{d=0}^{D-1} c_d m_d \in V$, the function $r \mapsto p(q_r) = \sum_{d=0}^{D-1} c_d r^d$ is a univariate polynomial of degree at most $D - 1$.

For each $(r, \alpha) \in \mathbb{N}_{\ge 1} \times \mathbb{R}$, define the affine hyperplane
$$H_{r, \alpha} := \{p \in V : p(q_r) = \alpha\} \subseteq V,$$
and let $\mathcal{L} := \{H_{r, \alpha} : r \in \mathbb{N}_{\ge 1},\, \alpha \in \mathbb{R}\}$.

**Claim 1 (Bijection and Vandermonde Uniqueness).**
1. The map $(r, \alpha) \mapsto H_{r, \alpha}$ is a bijection from $\mathbb{N}_{\ge 1} \times \mathbb{R}$ onto $\mathcal{L}$. In particular, $|\mathcal{L}| = \aleph_0 \cdot 2^{\aleph_0} = 2^{\aleph_0} \ge \aleph_1$.
2. For any $p \in V$, the set $\mathcal{L}(p) := \{H \in \mathcal{L} : p \in H\} = \{H_{r, p(q_r)} : r \in \mathbb{N}_{\ge 1}\}$ has cardinality $\aleph_0$.
3. If $H_1, \dots, H_D \in \mathcal{L}$ are $D$ **distinct** hyperplanes, then $\bigl|\bigcap_{j=1}^D H_j\bigr| \le 1$.

*Proof.*
1. Suppose $(r, \alpha) \neq (r', \alpha')$. If $r = r'$ and $\alpha \neq \alpha'$, then the constant polynomial $p \equiv \alpha$ belongs to $H_{r,\alpha} \setminus H_{r',\alpha'}$. If $r \neq r'$, choose $c \in \{1, 2\}$ such that $\alpha + c(r' - r) \neq \alpha'$ (possible since $r' - r \neq 0$); the degree-$1$ polynomial $p(x) := \alpha + c(x_1 - r) \in V$ satisfies $p(q_r) = \alpha$ and $p(q_{r'}) = \alpha + c(r' - r) \neq \alpha'$, so $p \in H_{r,\alpha} \setminus H_{r',\alpha'}$.
2. Immediate from (1) since $p \in H_{r, \alpha} \iff \alpha = p(q_r)$.
3. Write $H_j = H_{r_j, \alpha_j}$. If $p, p' \in \bigcap_{j=1}^D H_j$, then for any $i \neq j$ we cannot have $r_i = r_j$ (otherwise $\alpha_i = p(q_{r_i}) = p(q_{r_j}) = \alpha_j$, contradicting $H_i \neq H_j$). Thus $r_1, \dots, r_D$ are pairwise distinct positive integers. The univariate polynomial $t \mapsto (p - p')(t, t^3, \dots, t^{3^{n-1}})$ has degree at most $D - 1$ and vanishes at the $D$ distinct points $r_1, \dots, r_D$, so all its coefficients vanish; by uniqueness of base-$3$ representation, $p = p'$. $\square$

### Step 2. Networks and Cardinality-Preserving Closure

Call a subset $\mathcal{N} \subseteq \mathcal{L}$ a **network** if for every $p \in V$,
$$\bigl|\mathcal{N} \cap \mathcal{L}(p)\bigr| \ge D \;\Longrightarrow\; \mathcal{L}(p) \subseteq \mathcal{N}.$$
Notice that $\mathcal{L}$ itself is a network, and any arbitrary intersection of networks is a network. For any subset $\mathcal{M} \subseteq \mathcal{L}$, define
$$P(\mathcal{M}) := \bigl\{p \in V : |\mathcal{M} \cap \mathcal{L}(p)| \ge D\bigr\}, \qquad F(\mathcal{M}) := \mathcal{M} \cup \bigcup_{p \in P(\mathcal{M})} \mathcal{L}(p),$$
and set $F^0(\mathcal{M}) := \mathcal{M}$, $F^{m+1}(\mathcal{M}) := F(F^m(\mathcal{M}))$, and $\operatorname{cl}(\mathcal{M}) := \bigcup_{m=0}^\infty F^m(\mathcal{M})$.

**Claim 2 (Closure Lemma).** For every subset $\mathcal{M} \subseteq \mathcal{L}$:
1. $\operatorname{cl}(\mathcal{M})$ is the smallest network containing $\mathcal{M}$.
2. If $\mathcal{M}_1 \subseteq \mathcal{M}_2 \subseteq \mathcal{L}$, then $\operatorname{cl}(\mathcal{M}_1) \subseteq \operatorname{cl}(\mathcal{M}_2)$.
3. If $\mathcal{M}$ is infinite, then $|\operatorname{cl}(\mathcal{M})| = |\mathcal{M}|$.

*Proof.*
1. Clearly $\mathcal{M} \subseteq \operatorname{cl}(\mathcal{M})$ and $F^0(\mathcal{M}) \subseteq F^1(\mathcal{M}) \subseteq \cdots$. If $H_1, \dots, H_D \in \operatorname{cl}(\mathcal{M})$ are $D$ distinct hyperplanes containing some $p \in V$, choose $m \in \mathbb{N}$ large enough that $H_1, \dots, H_D \in F^m(\mathcal{M})$; then $p \in P(F^m(\mathcal{M}))$, so $\mathcal{L}(p) \subseteq F^{m+1}(\mathcal{M}) \subseteq \operatorname{cl}(\mathcal{M})$. Hence $\operatorname{cl}(\mathcal{M})$ is a network. Conversely, if $\mathcal{N} \supseteq \mathcal{M}$ is any network, induction on $m$ gives $F^m(\mathcal{M}) \subseteq \mathcal{N}$ for all $m$, so $\operatorname{cl}(\mathcal{M}) \subseteq \mathcal{N}$.
2. Immediate from (1) since $\operatorname{cl}(\mathcal{M}_2)$ is a network containing $\mathcal{M}_1$.
3. Suppose $\kappa := |\mathcal{M}| \ge \aleph_0$. Using the Axiom of Choice, for each $p \in P(\mathcal{M})$ select a $D$-element subset $S_p \subseteq \mathcal{M} \cap \mathcal{L}(p)$. By Claim 1(3), $p$ is the unique element of $\bigcap_{H \in S_p} H$, so $p \mapsto S_p$ is an injection from $P(\mathcal{M})$ into $[\mathcal{M}]^D$. By standard cardinal arithmetic in $\mathsf{ZFC}$ (since $D$ is finite and $\kappa$ is infinite), $|P(\mathcal{M})| \le |[\mathcal{M}]^D| \le \kappa^D = \kappa$. Since $|\mathcal{L}(p)| = \aleph_0$ for every $p \in V$ (Claim 1(2)), we obtain
   $$|F(\mathcal{M})| \le |\mathcal{M}| + |P(\mathcal{M})| \cdot \aleph_0 \le \kappa + \kappa \cdot \aleph_0 = \kappa.$$
   By induction, $|F^m(\mathcal{M})| = \kappa$ for all $m \in \mathbb{N}$, so $|\operatorname{cl}(\mathcal{M})| \le \aleph_0 \cdot \kappa = \kappa$. Since $\mathcal{M} \subseteq \operatorname{cl}(\mathcal{M})$, we conclude $|\operatorname{cl}(\mathcal{M})| = \kappa$. $\square$

*(Remark: For any countable network $\mathcal{N}$, the exact same injection $P(\mathcal{N}) \hookrightarrow [\mathcal{N}]^D$ shows $|P(\mathcal{N})| \le \aleph_0^D = \aleph_0$.)*

### Step 3. Davies Tree of Networks and Partition of $\mathcal{L}$

For each infinite cardinal $\kappa$, let $\omega(\kappa)$ denote the initial ordinal of cardinality $\kappa$ (the least ordinal of cardinality $\kappa$; note that $\omega(\kappa)$ is always a limit ordinal, and every $\alpha < \omega(\kappa)$ satisfies $|\alpha| < \kappa$).

Define a set $\mathcal{T}$ of finite sequences of ordinals and assign a network $\mathcal{N}(A) \subseteq \mathcal{L}$ to each $A \in \mathcal{T}$ by recursion on sequence length $s \in \mathbb{N}$:
- **Length $s = 0$:** Put the empty sequence $\emptyset \in \mathcal{T}$ and set $\mathcal{N}(\emptyset) := \mathcal{L}$ (note $|\mathcal{N}(\emptyset)| = 2^{\aleph_0} \ge \aleph_1 > \aleph_0$).
- **Step $s \to s + 1$:** For each $A = (\alpha_1, \dots, \alpha_s) \in \mathcal{T}$ of length $s$:
  - If $|\mathcal{N}(A)| = \aleph_0$, declare $A$ **terminal** ($A \in \mathcal{T}_{\mathrm{term}}$) and add no extensions of $A$ to $\mathcal{T}$.
  - If $\kappa := |\mathcal{N}(A)| > \aleph_0$, use the Axiom of Choice to fix a bijection $\beta \mapsto H^A_\beta$ from $\omega(\kappa)$ onto $\mathcal{N}(A)$. For every ordinal $\alpha$ with $\omega_0 \le \alpha < \omega(\kappa)$, add the extended sequence $A^\frown\alpha := (\alpha_1, \dots, \alpha_s, \alpha)$ to $\mathcal{T}$ and set
    $$\mathcal{N}(A^\frown\alpha) := \operatorname{cl}\bigl(\{H^A_\beta : \beta < \alpha\}\bigr).$$

Observe the four properties of every non-terminal $A \in \mathcal{T}$ (with $\kappa = |\mathcal{N}(A)| > \aleph_0$):
- **(P1) Inclusion:** $\mathcal{N}(A^\frown\alpha) \subseteq \mathcal{N}(A)$ for all $\omega_0 \le \alpha < \omega(\kappa)$ (since $\mathcal{N}(A)$ is a network containing $\{H^A_\beta : \beta < \alpha\}$).
- **(P2) Strict cardinal drop:** Since $\omega_0 \le \alpha < \omega(\kappa)$, the set $\{H^A_\beta : \beta < \alpha\}$ is infinite of cardinality $|\alpha| < \kappa$; by Claim 2(3), $|\mathcal{N}(A^\frown\alpha)| = |\alpha| < \kappa = |\mathcal{N}(A)|$. (In particular, $|\mathcal{N}(A^\frown\alpha)| \ge \aleph_0$ always, so every node in $\mathcal{T}$ is either terminal of cardinality $\aleph_0$ or non-terminal of cardinality $> \aleph_0$.)
- **(P3) Monotonicity:** If $\omega_0 \le \alpha \le \alpha' < \omega(\kappa)$, then $\mathcal{N}(A^\frown\alpha) \subseteq \mathcal{N}(A^\frown\alpha')$ (by Claim 2(2)).
- **(P4) Exhaustion:** $\mathcal{N}(A) = \bigcup_{\omega_0 \le \alpha < \omega(\kappa)} \mathcal{N}(A^\frown\alpha)$. Indeed, any $H \in \mathcal{N}(A)$ equals $H^A_\beta$ for some $\beta < \omega(\kappa)$. Setting $\alpha := \max(\omega_0, \beta + 1)$, we have $\omega_0 \le \alpha < \omega(\kappa)$ (as $\omega(\kappa) > \omega_0$ is a limit ordinal) and $\beta < \alpha$, so $H = H^A_\beta \in \mathcal{N}(A^\frown\alpha)$.

Now define, for every terminal node $A = (\alpha_1, \dots, \alpha_s) \in \mathcal{T}_{\mathrm{term}}$ (necessarily $s \ge 1$ since $|\mathcal{N}(\emptyset)| > \aleph_0$), the subset
$$\mathcal{M}(A) := \mathcal{N}(A) \;\setminus\; \bigcup_{j=1}^s \bigcup_{\omega_0 \le \beta < \alpha_j} \mathcal{N}(\alpha_1, \dots, \alpha_{j-1}, \beta).$$

**Claim 3 (Partition Property).** The family $\{\mathcal{M}(A) : A \in \mathcal{T}_{\mathrm{term}}\}$ is a partition of $\mathcal{L}$ into pairwise disjoint subsets (with $\mathcal{M}(A) \subseteq \mathcal{N}(A)$ countable for each $A \in \mathcal{T}_{\mathrm{term}}$).

*Proof.*
- *Covering:* Take any $H \in \mathcal{L} = \mathcal{N}(\emptyset)$. Starting from $A_0 := \emptyset$, whenever $A_{j-1}$ is non-terminal and $H \in \mathcal{N}(A_{j-1})$, property (P4) ensures that $\{\alpha \in [\omega_0, \omega(|\mathcal{N}(A_{j-1})|)) : H \in \mathcal{N}(A_{j-1}^\frown\alpha)\}$ is nonempty; let $\alpha_j$ be its least ordinal and put $A_j := A_{j-1}^\frown\alpha_j$. By (P2), $|\mathcal{N}(A_0)| > |\mathcal{N}(A_1)| > \cdots$ is a strictly decreasing sequence of cardinals, so (by well-ordering of cardinals) this terminates at some finite length $s \ge 1$ with $A := A_s \in \mathcal{T}_{\mathrm{term}}$. Then $H \in \mathcal{N}(A)$, and by minimality of each $\alpha_j$, $H \notin \mathcal{N}(\alpha_1, \dots, \alpha_{j-1}, \beta)$ for all $\omega_0 \le \beta < \alpha_j$. Hence $H \in \mathcal{M}(A)$.
- *Disjointness:* Suppose $H \in \mathcal{M}(A) \cap \mathcal{M}(A')$ for distinct $A = (\alpha_1, \dots, \alpha_s)$ and $A' = (\alpha'_1, \dots, \alpha'_{s'})$ in $\mathcal{T}_{\mathrm{term}}$. Because no terminal node in $\mathcal{T}$ has any proper extension in $\mathcal{T}$, neither $A$ nor $A'$ is a prefix of the other; let $j \in \{1, \dots, \min(s, s')\}$ be the least index with $\alpha_j \neq \alpha'_j$, and assume without loss of generality that $\alpha_j < \alpha'_j$. By repeated application of (P1),
  $$H \in \mathcal{M}(A) \subseteq \mathcal{N}(A) \subseteq \mathcal{N}(\alpha_1, \dots, \alpha_{j-1}, \alpha_j) = \mathcal{N}(\alpha'_1, \dots, \alpha'_{j-1}, \alpha_j).$$
  Since $\omega_0 \le \alpha_j < \alpha'_j$, this contradicts $H \in \mathcal{M}(A')$. $\square$

### Step 4. Every Polynomial Has Cofinitely Many Hyperplanes in a Single Cell

**Claim 4 (Cofinite Concentration).** For every polynomial $p \in V$, there exists a terminal node $A(p) \in \mathcal{T}_{\mathrm{term}}$ such that
1. $H_{r, p(q_r)} \in \mathcal{M}(A(p))$ for **cofinitely many** $r \in \mathbb{N}_{\ge 1}$; and
2. $p \in P(\mathcal{N}(A(p)))$.

*Proof.* Write $H_r := H_{r, p(q_r)}$ for $r \in \mathbb{N}_{\ge 1}$ (pairwise distinct by Claim 1(1)). We build a sequence of nodes $A_0, A_1, \dots$ in $\mathcal{T}$ (with $A_0 = \emptyset$ and $A_{j+1} = A_j^\frown\gamma_{j+1}$) and cofinite subsets $\mathbb{N}_{\ge 1} = R_0 \supseteq R_1 \supseteq \cdots$ maintaining three invariants for every $j$:
1. $H_r \in \mathcal{N}(A_j)$ for all $r \in R_j$;
2. for all $1 \le i \le j$, all $\omega_0 \le \beta < \gamma_i$, and all $r \in R_j$, $H_r \notin \mathcal{N}(\gamma_1, \dots, \gamma_{i-1}, \beta)$;
3. $R_j$ is cofinite in $\mathbb{N}_{\ge 1}$ (hence infinite).

For $j = 0$, all three invariants hold trivially since $\mathcal{N}(\emptyset) = \mathcal{L}$ and $R_0 = \mathbb{N}_{\ge 1}$.

Suppose $A_j$ and $R_j$ satisfy (1)–(3) and $A_j$ is non-terminal ($\kappa := |\mathcal{N}(A_j)| > \aleph_0$). For each $r \in R_j$, since $H_r \in \mathcal{N}(A_j)$, property (P4) allows us to define
$$\alpha(r) := \min\bigl\{\alpha \in [\omega_0, \omega(\kappa)) : H_r \in \mathcal{N}(A_j^\frown\alpha)\bigr\}.$$
- *Existence of a maximum:* Since $R_j$ is infinite, pick $D$ distinct indices $r_1, \dots, r_D \in R_j$, and set $\gamma_{j+1} := \max_{1 \le t \le D} \alpha(r_t) \in [\omega_0, \omega(\kappa))$. By (P3), the $D$ distinct hyperplanes $H_{r_1}, \dots, H_{r_D}$ all lie in $\mathcal{N}(A_j^\frown\gamma_{j+1})$. Since $\mathcal{N}(A_j^\frown\gamma_{j+1})$ is a network and $p \in H_{r_t}$ for each $t$, we have $\mathcal{L}(p) \subseteq \mathcal{N}(A_j^\frown\gamma_{j+1})$. In particular, $H_r \in \mathcal{N}(A_j^\frown\gamma_{j+1})$ for all $r \in R_j$, so by minimality $\alpha(r) \le \gamma_{j+1}$ for all $r \in R_j$. Since $\gamma_{j+1} = \alpha(r_t)$ for some $t \in \{1, \dots, D\}$, $\gamma_{j+1}$ is the maximum of $\{\alpha(r) : r \in R_j\}$.
- *Cofiniteness:* Set $A_{j+1} := A_j^\frown\gamma_{j+1} \in \mathcal{T}$ and $R_{j+1} := \{r \in R_j : \alpha(r) = \gamma_{j+1}\}$. We claim $|R_j \setminus R_{j+1}| \le D - 1$. Otherwise, choose $D$ distinct indices $r'_1, \dots, r'_D \in R_j$ with $\alpha(r'_t) < \gamma_{j+1}$, and set $\beta := \max_{1 \le t \le D} \alpha(r'_t) < \gamma_{j+1}$. By (P3), $H_{r'_1}, \dots, H_{r'_D} \in \mathcal{N}(A_j^\frown\beta)$; since $\mathcal{N}(A_j^\frown\beta)$ is a network, $\mathcal{L}(p) \subseteq \mathcal{N}(A_j^\frown\beta)$, forcing $\alpha(r) \le \beta < \gamma_{j+1}$ for all $r \in R_j$, contradicting that $\alpha(r_t) = \gamma_{j+1}$ for some $r_t \in R_j$.

Thus $R_{j+1}$ is cofinite in $\mathbb{N}_{\ge 1}$ (invariant 3); invariant 1 holds since $\alpha(r) = \gamma_{j+1}$ implies $H_r \in \mathcal{N}(A_j^\frown\gamma_{j+1})$; invariant 2 holds for $i \le j$ because $R_{j+1} \subseteq R_j$ and for $i = j + 1$ by minimality of $\alpha(r) = \gamma_{j+1}$.

By (P2), $|\mathcal{N}(A_0)| > |\mathcal{N}(A_1)| > \cdots$ strictly decreases, so the recursion terminates at some finite $s \ge 1$ with $A(p) := A_s \in \mathcal{T}_{\mathrm{term}}$ and $R_s$ cofinite in $\mathbb{N}_{\ge 1}$. By invariants (1)–(2), $H_r \in \mathcal{M}(A(p))$ for every $r \in R_s$, proving (1). Finally, since $|R_s| = \aleph_0 \ge D$ and the hyperplanes $H_r$ ($r \in R_s$) are pairwise distinct elements of $\mathcal{N}(A(p)) \cap \mathcal{L}(p)$, we have $p \in P(\mathcal{N}(A(p)))$, proving (2). $\square$

### Step 5. Construction of the Countable 1-Query Family

For each terminal node $A \in \mathcal{T}_{\mathrm{term}}$, we have $|\mathcal{N}(A)| = \aleph_0$ and hence $|P(\mathcal{N}(A))| \le |[\mathcal{N}(A)]^D| = \aleph_0$ (by the injection in Claim 2(3)). Using the Axiom of Choice, choose a sequence $(p_{A, e})_{e \in \mathbb{N}}$ of polynomials in $V$ such that $P(\mathcal{N}(A)) \subseteq \{p_{A, e} : e \in \mathbb{N}\}$ (if $P(\mathcal{N}(A)) = \emptyset$, set $p_{A, e} \equiv 0$ for all $e \in \mathbb{N}$).

For each pair $(r, e) \in \mathbb{N}_{\ge 1} \times \mathbb{N}$, define the total function $g_{r, e} : \mathbb{R} \to \mathbb{R}$ as follows: given $\alpha \in \mathbb{R}$, by Claim 3 there is a **unique** terminal node $A \in \mathcal{T}_{\mathrm{term}}$ such that $H_{r, \alpha} \in \mathcal{M}(A)$; set
$$g_{r, e}(\alpha) \;:=\; \sum_{\bar b \in \{0,1\}^n} p_{A, e}(\bar b).$$
(If desired, define the polynomial-recovery procedure to output the coefficient vector of $p_{A, e}$ directly.) Let $B_{r, e}$ be the 1-query non-adaptive deterministic oracle procedure that queries $p$ at the fixed point $q_r \in \mathbb{R}^n$ and outputs $g_{r, e}(p(q_r))$. The family $\{B_{r, e} : r \in \mathbb{N}_{\ge 1},\, e \in \mathbb{N}\}$ is indexed by $\mathbb{N}_{\ge 1} \times \mathbb{N}$, hence countable.

**Correctness.** Let $p \in V$ be arbitrary. By Claim 4, there exists $A(p) \in \mathcal{T}_{\mathrm{term}}$ such that (i) $H_{r, p(q_r)} \in \mathcal{M}(A(p))$ for cofinitely many (in particular, at least one) $r \in \mathbb{N}_{\ge 1}$, and (ii) $p \in P(\mathcal{N}(A(p)))$, so there exists $e \in \mathbb{N}$ with $p_{A(p), e} = p$. Pick any $r \in \mathbb{N}_{\ge 1}$ with $H_{r, p(q_r)} \in \mathcal{M}(A(p))$. By uniqueness in Claim 3, $g_{r, e}(p(q_r))$ selects $A = A(p)$ and outputs
$$\sum_{\bar b \in \{0,1\}^n} p_{A(p), e}(\bar b) \;=\; \sum_{\bar b \in \{0,1\}^n} p(\bar b).$$
This completes the proof of Theorem 1. $\square$

### Proof of Corollary 2

For each integer $d \ge 1$, apply the exact same construction to the space $V_d \subseteq \mathbb{R}[x_1, \dots, x_n]$ of polynomials of degree at most $d$ in each variable, with $D_d := (d + 1)^n \ge 2$ and moment-curve query points $q^{(d)}_r := \bigl(r,\, r^{d+1},\, r^{(d+1)^2},\, \dots,\, r^{(d+1)^{n-1}}\bigr)$ (base-$(d+1)$ representation gives $m_j(q^{(d)}_r) = r^j$ for $0 \le j < D_d$, and $D_d \ge 2$ ensures Claim 1(1) holds identically). This yields a countable family $\{B^{(d)}_{r, e} : r \in \mathbb{N}_{\ge 1},\, e \in \mathbb{N}\}$ succeeding on every $p \in V_d$ with $1$ non-adaptive query. Since $\mathbb{R}[x_1, \dots, x_n] = \bigcup_{d=1}^\infty V_d$, the union $\{B^{(d)}_{r, e} : d, r \in \mathbb{N}_{\ge 1},\, e \in \mathbb{N}\}$ is still countable and succeeds on every $p \in \mathbb{R}[x_1, \dots, x_n]$ with $1$ query. $\square$

---

## Verification

Because Theorem 1 is a transfinite $\mathsf{ZFC}$ theorem using the Axiom of Choice, no finite script can enumerate $\mathcal{L}$, and we state that explicitly. [`verify.py`](verify.py) (100% pure integer / `Fraction` arithmetic, zero floats) independently checks every algebraic and combinatorial lemma underlying the proof:
- Base-$3$ (and general base-$(d+1)$) exponent bijection and exact Vandermonde matrix invertibility (`det != 0`) for $(n, d) \in \{(1,2), (2,2), (3,2), (2,1), (2,3)\}$;
- Claim 1(1) explicit separating polynomial construction $p(x) = \alpha + c(x_1 - r)$ on distinct $(r, \alpha) \neq (r', \alpha')$;
- Claim 2–4 finite-field analogue (over $\mathbb{F}_p$, checking `P(N)`, `F(N)`, `cl(N)` network closure, partition uniqueness, and 1-query recovery algorithm `B_{r, e}` on small mock trees).

Command: `.venv/bin/python -B -W error -u targets/jkrs-tr07-125-nonmeasurable-polysum/verify.py` → `PASS` (exit 0, zero floats).
