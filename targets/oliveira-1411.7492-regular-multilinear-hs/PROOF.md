# Explicit $\exp(n^{1-\Omega(1/d)})$ Hitting Sets for Regular Depth-$d$ Multilinear Formulas and Characteristic-Free Subexponential Hitting Sets for Arbitrary Depth-$d$ Multilinear Formulas

**Target:** `targets/oliveira-1411.7492-regular-multilinear-hs`  
**Primary Source:** Rafael Oliveira, Amir Shpilka, and Ben Lee Volk, *"Subexponential Size Hitting Sets for Bounded Depth Multilinear Formulas"*, `arXiv:1411.7492v1` (27 Nov 2014, Section 8, lines 1748–1752; also ECCC TR14-157, CCC 2015, and *Comput. Complex.* 25(2):455–505, 2016, `DOI:10.1007/s00037-016-0131-1`).  
**Label:** Written proof, internally audited (mechanically verified by exact arithmetic in `verify.py` and independent `notes/check-64-verify.py`; blind Pro adversarial audit Pass-2 PASS by `audit-104`; Gate 3 novelty check PASS; not externally peer-reviewed).

---

## Executive Summary & Main Results

In Section 8 (*Conclusion and Open Questions*) of `arXiv:1411.7492v1` (lines 1748–1752; identically in the journal version *Comput. Complex.* 2016), Oliveira, Shpilka, and Volk posed the following open problems:

> **Open Question 1 (lines 1750–1751):** *"Currently, the size of the hitting set that we get for depth-$d$ regular multilinear formulas is roughly $\exp(n^{1-1/\exp(d)})$. Can the bound be improved to $\exp(n^{1-\Omega(1/d)})$ ? In our proof the reason for this exponential loss is that we reduce the regular formula to a $\Sigma\Pi\Sigma\Pi^{(M)}$ formula of size $S$ and we need $M$ and $S$ to satisfy (because of Theorem 5.4) $(\log M)^3\cdot \log S = o(n)$."*
>
> **Open Question 2 (line 1752):** *"Finally, another natural question is to extend our argument from depth-$d$ regular multilinear formulas to arbitrary depth-$d$ multilinear formula."*
>
> **Related Question (lines 1748–1749):** *"First, as noted in Section 1.3, the lower bounds that we get from our hitting sets are not as good as the best lower bounds for these models. Can one improve our construction to yield lower bounds matching the best known lower bounds?"*

We resolve **Open Question 1 completely and unconditionally** in the full subexponential-size, arbitrary-characteristic setting of Oliveira–Shpilka–Volk (OSV14), simultaneously matching Raz–Yehudayoff's (2009) $\exp(\tilde{\Omega}(n^{1/2}))$ depth-4 and $\exp(\tilde{\Omega}(n^{\Omega(1/d)}))$ regular depth-$d$ lower bounds via explicit hitting sets. In addition, we resolve **Open Question 2** in the polynomial and quasi-polynomial size regime over **every field of arbitrary characteristic** (closing the positive-characteristic gap left open by Limaye–Srinivasan–Tavenas 2021 and Forbes CCC 2024 for multilinear constant-depth circuits/formulas), and we prove a sharp complexity-theoretic barrier showing why the depth-4 threshold $(\log M)(\log S) = o(n)$ cannot be improved to $(\log M)^a (\log S) = o(n)$ for any $a < 1$ without resolving exponential lower bounds for unbounded-depth multilinear formulas.

Specifically, we prove:

1. **Theorem 1 (Full Resolution of Open Question 1 — $\exp(\tilde{O}(n^{1 - \Omega(1/d)}))$ Hitting Sets for Regular Depth-$d$ Multilinear Formulas):**
   Let $\Delta \ge 1$ be an integer (product-depth $\Delta$, covering all regular depth-$d$ multilinear formulas with $d = 2\Delta + 1$ or $d = 2\Delta$ and formal degree $\prod_{i=1}^\Delta p_i \le n$, as in OSV14 Definition 6.1). For any constants $\delta \ge 0$ and $\eta > 0$ satisfying
   $$(\Delta + 1)\delta + \left(3\Delta + \frac{3}{2}\right)\eta \le \frac{1}{2},$$
   and all sufficiently large $n$, over any field $\mathbb{F}$ of characteristic $0$ or of size $|\mathbb{F}| \ge 2^{O(n^{1/2}\log n)}$ (or allowing queries from an extension field of degree $O(n^{1/2}\log n)$, in arbitrary characteristic), there is an explicit hitting set $\mathcal{H}_\Delta$ of size
   $$|\mathcal{H}_\Delta| = 2^{O\left(n^{1 - \eta}\log^{8/3} n\right)} = \exp\!\left(\tilde{O}\!\left(n^{1-\Omega(1/d)}\right)\right),$$
   constructible in time $\mathrm{poly}(|\mathcal{H}_\Delta|)$, for the class of all $n$-variate multilinear polynomials computed by regular depth-$d$ multilinear formulas of size $S \le 2^{n^\delta}$ (and for polynomial-size $S = n^c$ with $\delta = 0$, $\eta = \frac{1}{6\Delta + 3}$).
   - **Balanced parameters:** Setting $\delta = \frac{1}{4(\Delta + 1)}$ and $\eta = \frac{1}{12\Delta + 6}$ gives explicit hitting sets of size $2^{O(n^{1 - \frac{1}{12\Delta + 6}}\log^{8/3} n)}$ for regular depth-$(2\Delta+1)$ multilinear formulas of size $2^{n^{\frac{1}{4(\Delta + 1)}}}$.
   - **Corollary 1 (Matching Raz–Yehudayoff Lower Bounds via Hitting Sets):** Taking $\delta = \frac{1}{2(\Delta + 1)} - \frac{C\log_2\log_2 n}{\log_2 n}$ (for a sufficiently large constant $C$) in Theorem 1 yields via Heintz–Schnorr / Agrawal (OSV14 Theorem 7.1) an explicit multilinear polynomial (whose coefficients are computable in $2^{O(n)}$ time) requiring regular depth-$d$ multilinear formula size $\exp(\tilde{\Omega}(n^{\frac{1}{2\Delta + 2}})) = \exp(\tilde{\Omega}(n^{\frac{1}{2\lfloor d/2 \rfloor + 2}}))$ (i.e., $\exp(\tilde{\Omega}(n^{\frac{1}{d+1}}))$ for odd $d = 2\Delta + 1$ and $\exp(\tilde{\Omega}(n^{\frac{1}{d+2}}))$ for even $d = 2\Delta$), matching Raz–Yehudayoff (2009) up to the constant factor in $\Omega(1/d)$.

2. **Theorem 2 (Sharp Depth-4 Hitting Set under $(\log M)(\log S) = o(n)$ & Matching $\exp(\tilde{\Omega}(n^{1/2}))$ Depth-4 Lower Bound):**
   Let $n \ge 2^{20}$, $M \ge 1$, $S \ge 2$, and set $L_M := \max(\log_2 M, \log_2 n)$ and $L_S := \max(\log_2 S, \log_2 n)$. Whenever $L_M \cdot L_S \le n / 1000$, over any field $\mathbb{F}$ of size $|\mathbb{F}| \ge 2^{O(L_M \log n)}$ (or an extension field of degree $O(L_M \log n)$), there is an explicit hitting set $\mathcal{H}$ of size
   $$|\mathcal{H}| = 2^{O\left(n^{2/3} L_M^{1/3} L_S^{1/3} \log^2 n\right)},$$
   constructible in time $\mathrm{poly}(|\mathcal{H}|)$, for the class of all $n$-variate multilinear $\Sigma^{[M]}\Pi\Sigma\Pi$ formulas of size at most $S$.
   - **Corollary 2 (Depth-4 Matching Bound):** Setting $M = S = 2^{n^\delta}$ for any constant $0 < \delta < 1/2$ gives an explicit hitting set of size $2^{O(n^{2/3 + 2\delta/3}\log^2 n)}$ (improving OSV14 Theorem 1.3 from $2^{\tilde{O}(n^{2/3 + 4\delta/3})}$ for $\delta < 1/4$ to all $\delta < 1/2$), deterministic factorization in time $2^{O(n^{2/3 + 2\delta/3}\log^2 n)}$ via Shpilka–Volkovich (2010, Theorem 1.1; cf. OSV14 Corollary 1.7), and an explicit depth-4 multilinear lower bound of $\exp(\tilde{\Omega}(n^{1/2}))$ matching Raz–Yehudayoff (2009) (improving OSV14 Corollary 1.4's $\exp(\tilde{\Omega}(n^{1/4}))$).

3. **Theorem 3 (Characteristic-Free Subexponential Hitting Sets for Arbitrary Constant-Depth Multilinear Circuits/Formulas — Resolving Open Question 2 in the Polynomial & Quasi-Polynomial Size Regime):**
   For every constant product-depth $\Delta \ge 1$ (every constant depth $d$), every constant $\varepsilon \in (0, 1)$, and **every field $\mathbb{F}$ of arbitrary characteristic** ($\mathrm{char}(\mathbb{F}) = 0$ or $p > 0$), for all sufficiently large $n$ there is an explicit hitting set $\mathcal{H}_{n, \Delta, \varepsilon} \subseteq \mathbb{K}^n$ (where $\mathbb{K} = \mathbb{F}$ if $|\mathbb{F}| > n\sqrt{\log_2 n}$, or an explicit extension field $\mathbb{K}/\mathbb{F}$ of degree $O(\log n)$ otherwise) of size $|\mathcal{H}_{n, \Delta, \varepsilon}| = 2^{O(n^\varepsilon)}$, constructible in time $\mathrm{poly}(|\mathcal{H}_{n, \Delta, \varepsilon}|)$, that hits every nonzero $n$-variate multilinear polynomial computed by an **arbitrary (non-regular)** algebraic circuit (and in particular formula) of product-depth $\Delta$ and size $S = n^{o_{\Delta,\varepsilon}((\log n)^{\beta_\Delta})}$, where $\beta_\Delta = \frac{1}{2(F_{2\Delta+6}-1)}$ and $F_k$ is the $k$-th Fibonacci number.

4. **Proposition 4 (Sharpness of Theorem 2 via Unbounded-Depth Multilinear Formula Barrier):**
   For any $\eta \in (0, 1)$, setting $D := \lceil n^{1-\eta} \rceil$, every $n$-variate polynomial computed by an unbounded-depth syntactically multilinear fan-in-2 formula of size $s$ is identically equal to a multilinear $\Sigma^{[M]}\Pi\Sigma\Pi$ formula of top fan-in $M \le (2s)^{\lfloor n/D \rfloor} \le (2s)^{n^\eta}$ and size $|\Phi| = O(M n^2 2^D) = 2^{n^{1-\eta} + O(n^\eta \log s + \log n)}$. Thus, improving Theorem 2's condition $(\log M)(\log S) = o(n)$ to $(\log M)^a (\log S) = o(n)$ for *any* constant $a < 1$ (taking $\eta = 1/2$ and $s = 2^{n^\gamma}$ for any $0 < \gamma < \frac{1-a}{2(1+a)}$) would immediately yield explicit subexponential hitting sets for unbounded-depth multilinear formulas of size $2^{n^\gamma}$ (in particular all polynomial-size formulas) and explicit $\exp(n^{\Omega(1)})$ lower bounds for unbounded-depth multilinear formulas.

### Key Insight Behind Resolving Open Question 1

Two ingredients combine with exact algebraic synergy to shatter the $1/\exp(d)$ barrier of OSV14:
1. **Total-Colliding-Variables Hash Lemma (Lemma 1):** In OSV14 Lemma 2.12 (`lem:hash`) and Lemma 4.5, each hash bucket $T_j = h^{-1}(j)$ is bounded by showing (i) $|T_j \cap A| \le k$ for every set $A \in \mathcal{A}_i$, and (ii) at most $k \log n$ sets $A \in \mathcal{A}_i$ satisfy $|T_j \cap A| \ge 2$, which OSV14 multiplied crudely to bound the total number of colliding variables by $k \cdot (k \log n) = k^2 \log n$ (yielding ROABP width $M \cdot 2^{k^2 \log n}$ and the depth-4 condition $(\log M)^3 \log S = o(n)$ in OSV14 Theorem 5.4). By bounding the *sum* $\sum_{A \in \mathcal{B}_r:\, |T_j \cap A| \ge 2} |T_j \cap A| < k$ directly inside each dyadic size bucket $\mathcal{B}_r$ via exact witness extraction ($k' \in [k/2, k]$) and $k$-wise independence, we bound the total number of colliding variables by $k \log_2 n$, collapsing the ROABP width from $M \cdot 2^{k^2 \log n}$ to $M \cdot 2^{k \log_2 n}$ and upgrading the depth-4 condition from $(\log M)^3 \log S = o(n)$ to the symmetric threshold $(\log M)(\log S) = o(n)$ ($a = b = 1$).
2. **Exact Prefix-Product Cancellation in Regular Depth Reduction:** In OSV14 Theorem 6.3 (`thm:squeeze`, line 1528), when cutting a regular formula below $\Pi_{t+1}$, the bottom-factor degree $\prod_{i=t+2}^\Delta p_i$ was loosely bounded by $n / p_{t+1}$, discarding the prefix product $\pi_t = \prod_{i=1}^t p_i$. Retaining the exact bound $\prod_{i=t+2}^\Delta p_i \le \frac{n}{\pi_t \cdot p_{t+1}}$ (and taking the black-box union over all integer prefix products $\pi \in \{1, \dots, \lfloor n^B \rfloor\}$) causes $\pi_t$ in $\log M \le \pi_t n^\delta$ and $\pi_t^{-1}$ in $\log |\Phi| \le \pi_t n^\delta + \frac{n}{\pi_t p_{t+1}}\log_2(n+1) + O(\log n)$ to **annihilate each other exactly** when $a = b = 1$:
   $$(\log M)(\log |\Phi|) \le \pi_t^2 n^{2\delta} + \frac{n^{1 + \delta}\log_2(n+1)}{p_{t+1}} + O(\pi_t n^\delta \log n).$$
   Neither ingredient alone breaks $1/\exp(d)$ (keeping $\pi_t$ with $a=3$ still leaves $\pi_t^2$ and gives $3^{-\Delta}$; upgrading $a=1$ without $\pi_t$ leaves $\pi_t$ and gives $2^{-\Delta}$). Together, they eliminate all exponential growth across layers and reduce the cut selection to a single pigeonhole step on the $\le \Delta$ exponents $\gamma_1, \dots, \gamma_{t^*+1}$, yielding $\delta = \Omega(1/\Delta)$ and $\eta = \Omega(1/\Delta)$.

---

## Section 1: Preliminaries & Syntactic Multilinearization

We adopt the exact notation and definitions of Oliveira–Shpilka–Volk (`arXiv:1411.7492v1`, Section 2 and Section 6.1):

- For a polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$, $\mathrm{var}(f) = \{x_i : \partial_{x_i} f \not\equiv 0\}$ is its variable set, $\mathrm{var}^*(f) = \{x_i \in \mathrm{var}(f) : f|_{x_i = 0} \not\equiv 0\}$ is the set of variables in $\mathrm{var}(f)$ that do not divide $f$, and $\|f\|$ is its sparsity (number of nonzero monomials).
- A formula $\Phi$ is *multilinear* (semantically) if every gate computes a multilinear polynomial. It is *syntactically multilinear* if at every product gate $v = v_1 \times \dots \times v_p$, the sets of variables appearing syntactically as leaves in the subformulas $\Phi_{v_1}, \dots, \Phi_{v_p}$ are pairwise disjoint.
- A *multilinear $\Sigma^{[M]}\Pi\Sigma\Pi$ formula* computes $f = \sum_{i=1}^M \prod_{j=1}^{t_i} f_{i,j}$ where each $f_{i,j}$ is a sum of monomials and for each $i \in [M]$, the variable sets $\mathrm{var}(f_{i,1}), \dots, \mathrm{var}(f_{i,t_i})$ are pairwise disjoint. It is a *multilinear $\Sigma^{[M]}\Pi(\Sigma\Pi)^{\{\tau\}}$ formula* if in addition $|\mathrm{var}(f_{i,j})| \le \tau$ for all $i, j$.
- A *multilinear $(a_1, p_1, \dots, a_\Delta, p_\Delta, a_{\Delta+1})$-regular formula* (OSV14 Definition 6.1) is a multilinear $\Sigma^{[a_1]}\Pi^{[p_1]}\cdots\Sigma^{[a_\Delta]}\Pi^{[p_\Delta]}\Sigma^{[a_{\Delta+1}]}$ formula (product-depth $\Delta$, total depth $2\Delta + 1$; depth $2\Delta$ corresponds to $a_{\Delta+1} = 1$) of size $S = \left(\prod_{i=1}^{\Delta+1} a_i\right)\left(\prod_{i=1}^\Delta p_i\right)$ and formal degree $\prod_{i=1}^\Delta p_i \le n$, where $a_i, p_i \ge 1$ are positive integers. (If a regular depth-$d$ formula has a $\Pi$ gate at the root, adding a dummy top $\Sigma^{[1]}$ gate gives $a_1 = 1$, product-depth $\Delta = \lceil d/2 \rceil$, and unchanged size $S$.)
- For disjoint sets $A, B \subseteq [n]$ and a set $H \subseteq \mathbb{F}^{n - |A \sqcup B|}$ on variables $[n] \setminus (A \sqcup B)$, $\mathrm{Ext}_A^B(H) \subseteq \mathbb{F}^n$ is the lifting set of OSV14 Section 5 (Definition 5.1, `def:extension`): for every $v \in H$ and every $u \in \{0, 1\}^{|A|}$, include the vector agreeing with $u$ on $A$, with $0$ on $B$, and with $v$ on $[n] \setminus (A \sqcup B)$. Clearly $|\mathrm{Ext}_A^B(H)| = 2^{|A|}|H|$. Moreover, since $\partial_{x_i} f = f|_{x_i = 1} - f|_{x_i = 0}$ for every multilinear polynomial $f$, repeated application yields the exact identity $\partial_A f|_{B=0}(v) = \sum_{u \in \{0,1\}^{|A|}} (-1)^{|A| - |u|} f(u, 0, v)$ over every field; thus if $\partial_A f|_{B=0}(v) \neq 0$ for some $v \in H$, then $f$ is nonzero at some point in $\mathrm{Ext}_A^B(H)$.

We first record the standard top-down syntactic multilinearization lemma (cf. Raz 2009; Raz–Yehudayoff 2009, Claims 2.3–2.4) in a form that explicitly preserves regularity upper bounds on fan-ins.

### Lemma 0 (Regularity-Preserving Syntactic Multilinearization)
*Let $\Psi$ be a semantically multilinear $(a_1, p_1, \dots, a_\Delta, p_\Delta, a_{\Delta+1})$-regular formula computing a nonzero multilinear polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$. Then there exists a syntactically multilinear alternating $\Sigma_1 \Pi_1 \cdots \Sigma_\Delta \Pi_\Delta \Sigma_{\Delta+1}$ formula $\widetilde{\Psi}$ computing the same polynomial $f$ such that every $\Sigma_k$ gate has fan-in at most $a_k$, every $\Pi_k$ gate has fan-in $p_k$ (with pairwise syntactically variable-disjoint non-zero children), and every subformula rooted at a gate in layer $\Sigma_k$ has total degree at most $\prod_{i=k}^\Delta p_i$.*

**Proof.** We transform $\Psi$ top-down from the root, maintaining at each surviving gate $v$ the invariant that $f_v \not\equiv 0$ and the set of variables appearing syntactically in the subformula $\Psi_v$ equals $\mathrm{var}(f_v)$.
1. At the root $r$, since $f_r = f \not\equiv 0$, replace every leaf labelled by a variable $x \notin \mathrm{var}(f)$ with the constant $0$. Because $f$ does not depend on $x$, substituting $x = 0$ leaves $f$ unchanged and replaces every internal gate $u$ by $f_u|_{x=0}$, which remains multilinear.
2. Inductively at any surviving gate $v$:
   - If $v = u_1 + \dots + u_a$ is a $\Sigma_k$ gate ($a \le a_k$) with $f_v \not\equiv 0$: delete all children $u_i$ computing the identically zero polynomial (at least one child survives since $f_v \not\equiv 0$; the fan-in remains $\le a_k$). For each surviving child $u_i$, replace every variable leaf $x \notin \mathrm{var}(f_{u_i})$ inside the subformula $\Psi_{u_i}$ by $0$ (preserving $f_{u_i}$ and multilinearity of all subgates), and recurse on $u_i$.
   - If $v = w_1 \times \dots \times w_{p_k}$ is a $\Pi_k$ gate with $f_v \not\equiv 0$: every child $w_j$ satisfies $f_{w_j} \not\equiv 0$. Because $\mathbb{F}[x_1, \dots, x_n]$ is an integral domain, for every variable $x$ the $x$-degree of a product of nonzero polynomials is additive: $\deg_x(f_v) = \sum_{j=1}^{p_k} \deg_x(f_{w_j})$ (the leading $x$-coefficient of $f_v$ is the product of the nonzero leading $x$-coefficients of $f_{w_1}, \dots, f_{w_{p_k}}$). Since $f_v$ is multilinear ($\deg_x(f_v) \le 1$), at most one factor $f_{w_j}$ can contain $x$, so the variable sets $\mathrm{var}(f_{w_1}), \dots, \mathrm{var}(f_{w_{p_k}})$ are pairwise disjoint. For each $j \in [p_k]$, replace every variable leaf $x \notin \mathrm{var}(f_{w_j})$ inside $\Psi_{w_j}$ by $0$, and recurse on $w_j$. Then the syntactic variable sets of $\widetilde{\Psi}_{w_1}, \dots, \widetilde{\Psi}_{w_{p_k}}$ equal $\mathrm{var}(f_{w_1}), \dots, \mathrm{var}(f_{w_{p_k}})$ and are pairwise disjoint.

Because every bottom $\Sigma_{\Delta+1}$ gate computes an affine linear form (degree $\le 1$) and each $\Pi_i$ gate has fan-in $p_i$, bottom-up induction gives $\deg(\widetilde{\Psi}_u) \le \prod_{i=k}^\Delta p_i$ for every $\Sigma_k$ gate $u$. $\square$

---

## Section 2: Total-Colliding-Variables Hash Lemma & Improved Small-Support Hitting Set

### Lemma 1 (Total-Colliding-Variables Hash Lemma)
*Let $n \ge 16$, $M \ge 1$, and let $L_M \ge \max(\log_2 M, \log_2 n)$ and $\tau \in [2, n]$ be real parameters satisfying*
$$\mu := \frac{n}{\tau \cdot L_M} \ge 100 \qquad \text{and} \qquad \frac{n L_M}{\tau} \ge 40000.$$
*Set the even integer $k := 2 \lceil L_M + 4 \log_2 n \rceil$ and let $m := 2^{\lceil \log_2(100 \sqrt{n\tau / L_M}) \rceil}$ (so $100\sqrt{n\tau/L_M} \le m < 200\sqrt{n\tau/L_M} \le n$). Let $q := 2^{\lceil \log_2 n \rceil}$ and let $\mathcal{F} = \{h : [n] \to [m]\}$ be the explicit $k$-wise independent hash family of size $|\mathcal{F}| = q^k < (2n)^k$ obtained by evaluating all degree-$<k$ polynomials over $\mathbb{F}_q$ on $[n] \subseteq \mathbb{F}_q$ and projecting $\mathbb{F}_q \cong \mathbb{F}_2^{\log_2 q} \to \mathbb{F}_2^{\log_2 m} \cong [m]$ onto the first $\log_2 m$ coordinates.*

*Then for any subset $U \subseteq [n]$ and any $M$ families $\mathcal{A}_1, \dots, \mathcal{A}_M$, each consisting of pairwise disjoint subsets of $U$ of size at most $\tau$, there exists $h \in \mathcal{F}$ such that for every $i \in [M]$ and every $j \in [m]$,*
$$\sum_{\substack{A \in \mathcal{A}_i \\ |h^{-1}(j) \cap A| \ge 2}} |h^{-1}(j) \cap A| < k \cdot \lceil \log_2 \tau \rceil < k \log_2 n.$$

**Proof.** First note that $\mathcal{F}$ is exactly $k$-wise independent: for any $k$ distinct inputs $a_1, \dots, a_k \in [n] \subseteq \mathbb{F}_q$, polynomial interpolation gives a bijection between degree-$<k$ polynomials over $\mathbb{F}_q$ and their evaluations in $\mathbb{F}_q^k$; since $m \mid q$ (both are powers of $2$ with $m \le n \le q$), the linear projection $\mathbb{F}_q \to [m]$ is $(q/m)$-to-$1$, so $(h(a_1), \dots, h(a_k))$ is uniformly distributed in $[m]^k$.

We show that a uniformly random $h \in \mathcal{F}$ satisfies the desired bound with probability $> 2/3$. Since $\tau \le n / (100 L_M) \le n / 400 < n / 2$, we have $R := \lceil \log_2 \tau \rceil < \log_2 n$. For each $i \in [M]$, partition $\{A \in \mathcal{A}_i : |A| \ge 2\}$ into $R$ dyadic buckets:
$$\mathcal{B}_{i, r} := \left\{ A \in \mathcal{A}_i : \frac{\tau}{2^r} < |A| \le \frac{\tau}{2^{r-1}} \right\}, \qquad r = 1, \dots, R.$$
Since $\tau / 2^R \le 1 < 2$, every set $A \in \mathcal{A}_i$ with $|A| \ge 2$ belongs to a unique $\mathcal{B}_{i, r}$. Because sets in $\mathcal{B}_{i, r}$ are pairwise disjoint subsets of $U \subseteq [n]$ of size $> \tau / 2^r$,
$$|\mathcal{B}_{i, r}| < \frac{|U|}{\tau / 2^r} \le \frac{n}{\tau} \cdot 2^r.$$
Fix $i \in [M]$, $j \in [m]$, and $r \in [R]$, and let $E_{i,j,r}$ be the bad event
$$E_{i, j, r} := \left\{ \sum_{\substack{A \in \mathcal{B}_{i,r} \\ |h^{-1}(j) \cap A| \ge 2}} |h^{-1}(j) \cap A| \ge k \right\}.$$

**Claim (Exact Witness Extraction).** *Whenever $E_{i,j,r}$ occurs, there exist an integer $k' \in [k/2, k]$, an integer $q' \in [1, \lfloor k'/2 \rfloor]$, a $q'$-element subset $\{A_1, \dots, A_{q'}\} \subseteq \mathcal{B}_{i,r}$ (listed in a fixed canonical order on $\mathcal{B}_{i,r}$), integers $s_1, \dots, s_{q'} \ge 2$ with $\sum_{\ell=1}^{q'} s_\ell = k'$, and subsets $S_\ell \subseteq A_\ell$ with $|S_\ell| = s_\ell$ such that $h(x) = j$ for all $x \in \bigsqcup_{\ell=1}^{q'} S_\ell$.*

*Proof of Claim.* Let $A_1, \dots, A_t \in \mathcal{B}_{i,r}$ be all sets with $c_\ell := |h^{-1}(j) \cap A_\ell| \ge 2$, so $\sum_{\ell=1}^t c_\ell \ge k$.
- *Case A:* Some $c_{\ell_0} \ge k/2$. Set $q' = 1$, $k' = s_1 = k/2$ (note $k/2 \ge 2$ since $L_M \ge \log_2 16 = 4$), and choose any subset $S_1 \subseteq h^{-1}(j) \cap A_{\ell_0}$ of size $k/2$.
- *Case B:* Every $c_\ell \in [2, k/2 - 1]$. Let $q' \in [1, t]$ be the smallest index with $\sum_{\ell=1}^{q'} c_\ell \ge k/2$. Then $\sum_{\ell=1}^{q'-1} c_\ell < k/2$ and $c_{q'} < k/2$, so $k' := \sum_{\ell=1}^{q'} c_\ell \in [k/2, k - 2] \subseteq [k/2, k]$. Setting $s_\ell = c_\ell \ge 2$ and $S_\ell = h^{-1}(j) \cap A_\ell$ (and sorting $\{A_1, \dots, A_{q'}\}$ in canonical order) yields the witness. $\blacksquare$

Now we bound $\Pr_{h \in \mathcal{F}}[E_{i,j,r}]$ by a union bound over all witnesses. For fixed $k' \in [k/2, k]$, $q' \in [1, \lfloor k'/2 \rfloor]$, and composition $(s_1, \dots, s_{q'})$ of $k'$ with $s_\ell \ge 2$:
1. The number of $q'$-element subsets $\{A_1, \dots, A_{q'}\} \subseteq \mathcal{B}_{i,r}$ is at most
   $$\binom{|\mathcal{B}_{i,r}|}{q'} \le \left(\frac{e |\mathcal{B}_{i,r}|}{q'}\right)^{q'} \le \left(\frac{e (n/\tau) 2^r}{q'}\right)^{q'}.$$
2. Given $\{A_1, \dots, A_{q'}\}$ in canonical order, since $|A_\ell| \le \tau / 2^{r-1}$ and $s_\ell \ge 2$, the number of choices for $(S_1, \dots, S_{q'})$ is at most
   $$\prod_{\ell=1}^{q'} \binom{|A_\ell|}{s_\ell} \le \prod_{\ell=1}^{q'} \left(\frac{e |A_\ell|}{s_\ell}\right)^{s_\ell} \le \prod_{\ell=1}^{q'} \left(\frac{e \tau}{2^{r-1} \cdot 2}\right)^{s_\ell} = e^{k'} \tau^{k'} 2^{-r k'}.$$
3. Since $|\bigsqcup_{\ell=1}^{q'} S_\ell| = k' \le k$ and $\mathcal{F}$ is $k$-wise independent, $\Pr[h(x) = j \text{ for all } x \in \bigsqcup S_\ell] = m^{-k'} \le \left(100\sqrt{n\tau/L_M}\right)^{-k'}$.

Multiplying (1), (2), and (3), the contribution of a fixed $(k', q', s_1, \dots, s_{q'})$ is at most
$$\left(\frac{e}{100}\right)^{k'} e^{q'} \cdot 2^{r(q' - k')} \cdot \left(\frac{n/\tau}{q'}\right)^{q'} \cdot \left(\frac{\tau L_M}{n}\right)^{k'/2}.$$
Since $q' \le k'/2$ and $r \ge 1$, we have $2^{r(q' - k')} \le 2^{-r k'/2} \le 1$ and $e^{q'} \le e^{k'/2}$. Next, check the monotonicity of $g(x) := x \ln\left(\frac{n/\tau}{x}\right)$ on $[1, k'/2]$: its derivative is $g'(x) = \ln\left(\frac{n/\tau}{x}\right) - 1$. Since $L_M \ge \log_2 n \ge 4$, we have $k/2 = \lceil L_M + 4\log_2 n \rceil \le 5 L_M + 1 \le 6 L_M$, hence
$$\frac{n/\tau}{x} \ge \frac{n/\tau}{k/2} \ge \frac{\mu L_M}{6 L_M} = \frac{\mu}{6} \ge \frac{100}{6} > e.$$
Thus $g'(x) > 0$ on $[1, k'/2]$, so $g(q') \le g(k'/2)$, giving the **exact cancellation** of $n/\tau$:
$$\left(\frac{n/\tau}{q'}\right)^{q'} \cdot \left(\frac{\tau L_M}{n}\right)^{k'/2} \le \left(\frac{n/\tau}{k'/2}\right)^{k'/2} \cdot \left(\frac{\tau L_M}{n}\right)^{k'/2} = \left(\frac{2 L_M}{k'}\right)^{k'/2} \le 2^{k'/2},$$
where the final inequality uses $k' \ge k/2 \ge L_M$. Therefore each composition contributes at most $(e\sqrt{2e}/100)^{k'}$.

For each $k'$, the total number of compositions $(s_1, \dots, s_{q'})$ of $k'$ into positive parts (summed over all $q'$) is $2^{k' - 1} < 2^{k'}$. Since $2e\sqrt{2e} < 13 < 25$, we have $2e\sqrt{2e}/100 < 1/4$, and hence
$$\Pr_{h \in \mathcal{F}}[E_{i,j,r}] \le \sum_{k' = k/2}^{k} \left(\frac{2e\sqrt{2e}}{100}\right)^{k'} < \sum_{k' = k/2}^{\infty} 4^{-k'} = \frac{4}{3} \cdot 2^{-k}.$$
Taking a union bound over all $i \in [M]$, $j \in [m]$, and $r \in [R]$ (using $M \le 2^{L_M}$, $m \le n$, $R \le \log_2 n$, and $k \ge 2 L_M + 8\log_2 n$):
$$\Pr_{h \in \mathcal{F}}\!\left[\bigcup_{i,j,r} E_{i,j,r}\right] \le M \cdot m \cdot R \cdot \frac{4}{3} \cdot 2^{-k} \le \frac{4 \log_2 n}{3 \cdot 2^{L_M} \cdot n^7} < \frac{1}{3}.$$
Hence some $h \in \mathcal{F}$ avoids all $E_{i,j,r}$. For this $h$, every $i \in [M]$ and $j \in [m]$ satisfy
$$\sum_{\substack{A \in \mathcal{A}_i \\ |h^{-1}(j) \cap A| \ge 2}} |h^{-1}(j) \cap A| = \sum_{r=1}^R \sum_{\substack{A \in \mathcal{B}_{i,r} \\ |h^{-1}(j) \cap A| \ge 2}} |h^{-1}(j) \cap A| \le R(k - 1) < k R \le k \log_2 n. \quad \square$$

### Lemma 2 (Improved Hitting Set for Small-Support Depth-4 Multilinear Formulas)
*Under the hypotheses of Lemma 1, let $U \subseteq [n]$ and let $\mathcal{C}_{U}(M, \tau)$ be the class of multilinear $\Sigma^{[M]}\Pi(\Sigma\Pi)^{\{\tau\}}$ formulas on the variable set $U$ over a field $\mathbb{F}$ of size $|\mathbb{F}| \ge \mathrm{poly}(n, 2^{k \log_2 n}) = 2^{O(L_M \log n)}$ (or allowing queries from an extension field of that size). Then there is an explicit hitting set $\mathcal{H}_{U}(M, \tau)$ for $\mathcal{C}_{U}(M, \tau)$ of size*
$$|\mathcal{H}_{U}(M, \tau)| = 2^{O\left(\sqrt{n \tau L_M} \cdot \log^2 n\right)},$$
*constructible in time $\mathrm{poly}(|\mathcal{H}_{U}(M, \tau)|)$.*

**Proof.** Let $\mathcal{F} = \{h : [n] \to [m]\}$ be the hash family of Lemma 1. Set $W := M \cdot 2^{k \lceil \log_2 \tau \rceil} \le 2^{L_M + 12 L_M \log_2 n} = 2^{O(L_M \log n)}$. For each $h \in \mathcal{F}$, let $T_j := h^{-1}(j) \cap U$ ($j \in [m]$), and let $\mathcal{H}_j \subseteq \mathbb{F}^{|T_j|}$ be the explicit hitting set of Forbes–Shpilka (2013) / Agrawal–Gurjar–Korwar–Saxena (2015) (OSV14 Theorem 4.1) for $|T_j|$-variate multilinear ROABPs of width at most $W$, which has size $|\mathcal{H}_j| = \mathrm{poly}(n, W)^{O(\log n)} = 2^{O(L_M \log^2 n)}$ over any field of size $\ge \mathrm{poly}(n, W)$. Define
$$\mathcal{H}_{U}(M, \tau) := \bigcup_{h \in \mathcal{F}} \left( \mathcal{H}_1^{T_1} \times \mathcal{H}_2^{T_2} \times \cdots \times \mathcal{H}_m^{T_m} \right).$$

**Correctness.** Let $f = \sum_{i=1}^M \prod_{r=1}^{t_i} f_{i,r} \in \mathcal{C}_{U}(M, \tau)$ be nonzero. Apply Lemma 1 to $\mathcal{A}_i = \{\mathrm{var}(f_{i,r}) : r \in [t_i]\}$ ($i \in [M]$) to obtain $h \in \mathcal{F}$ such that for every $i \in [M]$ and $j \in [m]$, the total number of variables in colliding factors $C_{i, j} := \{r \in [t_i] : |T_j \cap \mathrm{var}(f_{i,r})| \ge 2\}$ satisfies
$$\sum_{r \in C_{i, j}} |T_j \cap \mathrm{var}(f_{i,r})| < k \lceil \log_2 \tau \rceil.$$
We inductively choose $\alpha_1 \in \mathcal{H}_1, \dots, \alpha_m \in \mathcal{H}_m$ so that $f_\ell := f|_{T_1 = \alpha_1, \dots, T_{\ell-1} = \alpha_{\ell-1}} \not\equiv 0$ for $\ell = 1, \dots, m + 1$. For step $\ell$, view $f_\ell$ as a polynomial in the variables $T_\ell$ over the extension field $\mathbb{K}_\ell := \mathbb{F}(T_{\ell+1} \sqcup \cdots \sqcup T_m)$. In each summand $i \in [M]$, the product $g_{i, \ell} := \prod_{r \in C_{i, \ell}} f_{i, r}|_{T_{<\ell} = \alpha_{<\ell}}$ is a multilinear polynomial in strictly fewer than $k \lceil \log_2 \tau \rceil$ variables of $T_\ell$ over $\mathbb{K}_\ell$, so its sparsity as a polynomial in $T_\ell$ is at most $2^{k \lceil \log_2 \tau \rceil}$. Expanding $g_{i, \ell}$ into its at most $2^{k \lceil \log_2 \tau \rceil}$ monomials in $T_\ell$, each monomial multiplied by the remaining isolated factors $\prod_{r \notin C_{i, \ell}} f_{i, r}|_{T_{<\ell} = \alpha_{<\ell}}$ (each of which depends on at most one variable of $T_\ell$, all disjoint from one another and from $\mathrm{var}_{T_\ell}(g_{i,\ell})$) is a product of univariate affine functions in distinct variables of $T_\ell$, hence computable by a width-$1$ ROABP in any fixed order of $T_\ell$. Summing over all $\le 2^{k\lceil \log_2 \tau \rceil}$ monomials and all $i \in [M]$ yields an ROABP for $f_\ell$ over $\mathbb{K}_\ell$ of width at most $M \cdot 2^{k\lceil \log_2 \tau \rceil} = W$. By OSV14 Theorem 4.1 (which holds over any extension field of $\mathbb{F}$), there exists $\alpha_\ell \in \mathcal{H}_\ell$ such that $f_{\ell+1} = f_\ell|_{T_\ell = \alpha_\ell} \not\equiv 0$. At $\ell = m + 1$, $f(\alpha_1, \dots, \alpha_m) \neq 0$.

**Size and explicitness.** Using $|\mathcal{F}| < (2n)^k = 2^{O(L_M \log n)}$ and $m < 200\sqrt{n\tau / L_M}$,
$$|\mathcal{H}_U(M, \tau)| \le |\mathcal{F}| \cdot \prod_{j=1}^m |\mathcal{H}_j| \le 2^{O(L_M \log n)} \cdot 2^{O(m \cdot L_M \log^2 n)} = 2^{O\left(\sqrt{n\tau L_M} \cdot \log^2 n\right)}$$
(noting $L_M \le \sqrt{n\tau L_M}$ since $L_M \le n / (100\tau) \le n\tau$). Construction time is clearly $\mathrm{poly}(|\mathcal{H}_U(M, \tau)|)$. $\square$

---

## Section 3: Upgraded Depth-4 Hitting Set (Proof of Theorem 2 & Corollary 2)

**Proof of Theorem 2.** Let $n \ge 2^{20}$, $M \ge 1$, $S \ge 2$, $L_M = \max(\log_2 M, \log_2 n)$, $L_S = \max(\log_2 S, \log_2 n)$, with $L_M \cdot L_S \le n / 1000$. Set
$$\tau := \frac{n^{1/3} L_S^{2/3}}{L_M^{1/3}}, \qquad r := \left\lceil \frac{2n}{\tau} \ln S \right\rceil + 1.$$
We verify every hypothesis of Lemma 2:
1. **$\tau \in [2, n]$:** Since $L_M \le n / (1000 L_S)$, we have $\tau \ge n^{1/3} L_S^{2/3} / (n / (1000 L_S))^{1/3} = 10 L_S \ge 10\log_2 n > 2$. Since $L_S \le n / (1000 L_M) \le n$ and $L_M \ge 1$, we have $L_S^2 \le n^2 L_M$, hence $\tau \le n$.
2. **$\mu \ge 100$ and $n L_M / \tau \ge 40000$:**
   $$\mu = \frac{n}{\tau L_M} = \left(\frac{n}{L_M L_S}\right)^{2/3} \ge 1000^{2/3} = 100,$$
   and $\frac{n L_M}{\tau} = \mu L_M^2 \ge 100 (\log_2 n)^2 \ge 100 \cdot 20^2 = 40000$ for all $n \ge 2^{20}$.
3. **Exact balance of $r$ and $\sqrt{n\tau L_M}$:**
   $$\frac{n}{\tau} L_S = \sqrt{n\tau L_M} = n^{2/3} L_M^{1/3} L_S^{1/3}.$$
   Since $\ln S = (\ln 2)\log_2 S < 0.7 L_S$ and $\frac{n}{\tau} L_S \ge \mu L_M L_S \ge 100$, we have $r \le 2 n^{2/3} L_M^{1/3} L_S^{1/3}$.

Construct the explicit hitting set
$$\mathcal{H} := \bigcup_{\substack{A, B \subseteq [n] \text{ disjoint} \\ |A| + |B| \le r}} \mathrm{Ext}_A^B\!\left(\mathcal{H}_{[n] \setminus (A \sqcup B)}(M, \tau)\right).$$

**Correctness.** Let $\Phi$ be a multilinear $\Sigma^{[M]}\Pi\Sigma\Pi$ formula of size at most $S$ computing a nonzero multilinear polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$. At the start and before each iteration step below (since variables may cancel after $\partial_x$ or $x = 0$), we first set every variable $x \notin \mathrm{var}(f_k)$ to $0$ everywhere in the current formula $\Phi_k$ (preserving $f_k$, not increasing $|\Phi_k|$, keeping $\Phi_k$ a multilinear $\Sigma^{[M]}\Pi\Sigma\Pi$ formula, and ensuring $\mathrm{var}(\Phi_k) = \mathrm{var}(f_k)$) and then apply OSV14 Proposition 2.6 to obtain a simple multilinear $\Sigma^{[M]}\Pi\Sigma\Pi$ formula $\Phi'_k$ of size $|\Phi'_k| \le |\Phi_k| \le S$ computing $f_k$ with $\mathrm{var}(\Phi'_k) = \mathrm{var}(f_k)$. (By simplicity and $\mathrm{var}(\Phi'_k) = \mathrm{var}(f_k)$, every factor $g = f_{i,j}$ of $\Phi'_k$ with $|\mathrm{var}(g)| > 1$ satisfies $\mathrm{var}(g) \subseteq \mathrm{var}^*(f_k)$, since any $x \in \mathrm{var}(f_k) \setminus \mathrm{var}^*(f_k)$ divides $f_k$ and therefore appears as a singleton factor $x$ in product gate $i$, disjoint from $g$.)

By repeated application of OSV14 Lemma 3.4 (`lem:red4`, as in OSV14 Corollary 3.5, `cor:depth4`), starting from total bad-factor sparsity $\Delta_0 \le |\Phi'_0| \le S$, after at most $t \le r$ steps we find disjoint sets $A, B \subseteq [n]$ with $|A| + |B| \le r$ such that $f' := \partial_A f|_{B=0} \not\equiv 0$ and its distance to $\mathcal{C}_{[n] \setminus (A \sqcup B)}(M, \tau)$ is at most
$$\Delta_t \le S \left(1 - \frac{\tau}{2n}\right)^r \le S \cdot e^{-r \tau / (2n)} \le S \cdot e^{-\ln S - \tau/(2n)} = e^{-\tau / (2n)} < 1,$$
whence $\Delta_t = 0$, i.e., $f' \in \mathcal{C}_{[n] \setminus (A \sqcup B)}(M, \tau)$. By Lemma 2, there exists $v \in \mathcal{H}_{[n] \setminus (A \sqcup B)}(M, \tau)$ such that $f'(v) \neq 0$. By the lifting identity of Section 1 (OSV14 Definition 5.1), $f$ does not vanish identically on $\mathrm{Ext}_A^B(\mathcal{H}_{[n]\setminus(A\sqcup B)}(M, \tau)) \subseteq \mathcal{H}$.

**Size and explicitness.** The number of disjoint pairs $(A, B)$ with $|A| + |B| \le r$ is at most $\sum_{t=0}^r \binom{n}{t} 2^t \le \sum_{t=0}^r (2n)^t < 2(2n)^r \le (3n)^r = 2^{O(r \log n)}$ (as $r \ge 2$). Each $\mathrm{Ext}_A^B$ multiplies size by $2^{|A|} \le 2^r$. Combining with Lemma 2 gives
$$|\mathcal{H}| \le (3n)^r \cdot 2^r \cdot 2^{O\left(\sqrt{n\tau L_M}\log^2 n\right)} = 2^{O\left(n^{2/3} L_M^{1/3} L_S^{1/3} \log^2 n\right)},$$
constructible in time $\mathrm{poly}(|\mathcal{H}|)$. $\square$

**Proof of Corollary 2.** Setting $M = S = 2^{n^\delta}$ with any constant $0 < \delta < 1/2$ gives $L_M = L_S = n^\delta$ (for large $n$), so $L_M \cdot L_S = n^{2\delta} \le n / 1000$ for all sufficiently large $n$. Theorem 2 yields an explicit hitting set of size $2^{O(n^{2/3 + 2\delta/3}\log^2 n)} = 2^{o(n)}$ (over $\mathbb{F}$, or over an extension field $\mathbb{K}/\mathbb{F}$ of degree $d_F = O(L_M \log n) = O(n^\delta \log n)$ when $|\mathbb{F}|$ is small). Choosing $\delta = \frac{1}{2} - \frac{C\log_2\log_2 n}{\log_2 n}$ for a sufficiently large constant $C$ ensures $L_M L_S = n/(\log_2 n)^{2C} \le n/1000$ and $d_F |\mathcal{H}| = 2^{O(n (\log_2 n)^{2 - 2C/3})} < 2^n$ (since Theorem 2's implicit $O(\cdot)$ constant is universal). Expanding each evaluation in an $\mathbb{F}$-basis of $\mathbb{K}$ yields a homogeneous linear system over $\mathbb{F}$ with $d_F |\mathcal{H}| < 2^n$ equations in $2^n$ multilinear monomial coefficients; by Heintz–Schnorr / Agrawal (OSV14 Theorem 7.1), computing a nonzero kernel vector yields in $2^{O(n)}$ time a nonzero multilinear polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$ requiring depth-4 multilinear formula size $\exp(\tilde{\Omega}(n^{1/2}))$. Finally, because the product of two variable-disjoint multilinear $\Sigma\Pi\Sigma\Pi$ formulas of size $2^{n^\delta}$ is a multilinear $\Sigma\Pi\Sigma\Pi$ formula of size $2^{2n^\delta}$, Shpilka–Volkovich (2010, Theorem 1.1; cf. OSV14 Corollary 1.7) yields deterministic factorization in time $2^{O(n^{2/3 + 2\delta/3}\log^2 n)}$ for all $\delta < 1/2$. $\square$

---

## Section 4: Resolution of Open Question 1 (Proof of Theorem 1 & Corollary 1)

### Lemma 3 (Pigeonhole Cut Lemma for Prefix-Product Cancellation)
*Let $\Delta \ge 1$ be an integer, and let $\delta \ge 0$ and $\eta > 0$ satisfy*
$$(\Delta + 1)\delta + \left(3\Delta + \frac{3}{2}\right)\eta \le \frac{1}{2}.$$
*Set $B := \frac{1}{2} - \delta - \frac{3}{2}\eta$. Then $B > 0$, $1 - 3\eta > B$, and for every tuple of nonnegative real numbers $(\gamma_1, \dots, \gamma_\Delta) \in \mathbb{R}_{\ge 0}^\Delta$ with partial sums $\Gamma_t := \sum_{i=1}^t \gamma_i$ ($\Gamma_0 = 0$) satisfying $\Gamma_\Delta \le 1$, at least one of the following holds:*
- ***Case 1:*** $\Gamma_\Delta \le 1 - 3\eta$.
- ***Case 2:*** *There exists an index $t \in \{0, 1, \dots, \Delta - 1\}$ such that*
  $$\Gamma_t \le B \qquad \text{and} \qquad \gamma_{t+1} > \delta + 3\eta.$$

**Proof.** Since $\Delta \ge 1$, $\delta \ge 0$, and $\eta > 0$:
$$\delta + \frac{3}{2}\eta < (\Delta + 1)\delta + \left(3\Delta + \frac{3}{2}\right)\eta \le \frac{1}{2},$$
so $B > 0$. Also $(3\Delta + \frac{3}{2})\eta \le \frac{1}{2}$ implies $\frac{9}{2}\eta \le \frac{1}{2}$, i.e., $\eta \le \frac{1}{9}$, so $1 - 3\eta - B = \frac{1}{2} + \delta - \frac{3}{2}\eta \ge \frac{1}{2} - \frac{1}{6} = \frac{1}{3} > 0$.

Now suppose Case 1 does not hold, so $\Gamma_\Delta > 1 - 3\eta > B$. Because $0 = \Gamma_0 \le B < \Gamma_\Delta$ and the partial sums are nondecreasing ($\Gamma_0 \le \Gamma_1 \le \dots \le \Gamma_\Delta$), there is a unique index $t^* \in \{0, 1, \dots, \Delta - 1\}$ such that
$$\Gamma_{t^*} \le B < \Gamma_{t^* + 1}.$$
Since $\sum_{j=1}^{t^* + 1} \gamma_j = \Gamma_{t^* + 1} > B$ and $1 \le t^* + 1 \le \Delta$, by the pigeonhole principle there exists $j^* \in \{1, \dots, t^* + 1\}$ such that
$$\gamma_{j^*} \ge \frac{\Gamma_{t^* + 1}}{t^* + 1} > \frac{B}{\Delta} = \frac{\frac{1}{2} - \delta - \frac{3}{2}\eta}{\Delta} \ge \delta + 3\eta,$$
where the last inequality is equivalent to $(\Delta + 1)\delta + (3\Delta + \frac{3}{2})\eta \le \frac{1}{2}$. Setting $t := j^* - 1 \in \{0, 1, \dots, t^*\}$, we have $\Gamma_t \le \Gamma_{t^*} \le B$ and $\gamma_{t+1} = \gamma_{j^*} > \delta + 3\eta$. $\square$

### Proof of Theorem 1

Fix $\Delta \ge 1$ and constants $\delta \ge 0$, $\eta > 0$ satisfying $(\Delta + 1)\delta + (3\Delta + \frac{3}{2})\eta \le \frac{1}{2}$. (If $\delta = 0$, we handle polynomial-size formulas $S \le n^c$ for any fixed constant $c \ge 1$ by replacing $n^\delta$ with $c \log_2 n$ below; we write $K_S := n^\delta$ when $\delta > 0$ and $K_S := c \log_2 n$ when $\delta = 0$, so $S \le 2^{K_S}$ in both cases.) Set $B := \frac{1}{2} - \delta - \frac{3}{2}\eta > 0$.

**Explicit Hitting Set Construction.** Let $C_1 := 16$ be an absolute constant. For sufficiently large $n$:
1. **Case-1 component $\mathcal{H}^{(0)}$:** Invoke Theorem 2 with parameters
   $$M_0 := 1, \qquad S_0 := \left\lceil C_1 n^2 (n+1)^{\lfloor n^{1 - 3\eta} \rfloor} \right\rceil.$$
   Here $L_{M, 0} = \log_2 n$ and $L_{S, 0} \le n^{1-3\eta}\log_2(n+1) + O(\log n)$, so $L_{M, 0} \cdot L_{S, 0} = O(n^{1-3\eta}\log^2 n) \le n / 1000$ for sufficiently large $n$. Theorem 2 produces an explicit hitting set $\mathcal{H}^{(0)}$ of size
   $$|\mathcal{H}^{(0)}| = 2^{O\left(n^{2/3} (n^{1-3\eta}\log^2 n)^{1/3} \log^2 n\right)} = 2^{O\left(n^{1 - \eta} \log^{8/3} n\right)}$$
   requiring field size $|\mathbb{F}| \ge 2^{O(\log^2 n)}$.
2. **Case-2 components $\mathcal{H}^{(\pi)}$ ($\pi = 1, 2, \dots, \lfloor n^B \rfloor$):** For each integer $\pi \in \{1, 2, \dots, \lfloor n^B \rfloor\}$, invoke Theorem 2 with parameters
   $$M_\pi := \left\lceil 2^{\pi \cdot K_S} \right\rceil, \qquad S_\pi := \left\lceil C_1 n^2 \cdot M_\pi \cdot (n+1)^{\lfloor n / (\pi \cdot n^{\delta + 3\eta}) \rfloor} \right\rceil.$$
   Check the product $L_{M, \pi} \cdot L_{S, \pi}$:
   - We have $L_{M, \pi} = \max(\log_2 M_\pi, \log_2 n) = \max(\pi K_S, \log_2 n) + O(1)$, and
     $$L_{S, \pi} \le \pi K_S + \frac{n}{\pi \cdot n^{\delta + 3\eta}}\log_2(n+1) + O(\log n).$$
   - If $\pi K_S \ge \log_2 n$: then since $\pi \le n^B = n^{\frac{1}{2} - \delta - \frac{3}{2}\eta}$, we have $\pi^2 n^{2\delta} \le n^{1 - 3\eta}$ (and when $\delta = 0$, $\pi^2 K_S^2 \le c^2 n^{1 - 3\eta}\log_2^2 n$). Moreover, in the cross term $\pi$ cancels **identically**:
     $$(\pi K_S) \cdot \frac{n}{\pi \cdot n^{\delta + 3\eta}} \log_2(n+1) = \begin{cases} n^{1 - 3\eta} \log_2(n+1) & \text{if } \delta > 0, \\ c \, n^{1 - 3\eta} \log_2 n \cdot \log_2(n+1) & \text{if } \delta = 0. \end{cases}$$
     Hence $L_{M, \pi} \cdot L_{S, \pi} = O(n^{1 - 3\eta}\log^2 n) \le n / 1000$ for all sufficiently large $n$.
   - If $\pi K_S < \log_2 n$: then $L_{M, \pi} = \log_2 n + O(1)$ and $L_{S, \pi} \le \log_2 n + n^{1 - \delta - 3\eta}\log_2(n+1) + O(\log n) = O(n^{1 - 3\eta}\log n)$, so again $L_{M, \pi} \cdot L_{S, \pi} = O(n^{1 - 3\eta}\log^2 n) \le n / 1000$ for all sufficiently large $n$.
   - In both cases, Theorem 2 produces an explicit hitting set $\mathcal{H}^{(\pi)}$ of size
     $$|\mathcal{H}^{(\pi)}| = 2^{O\left(n^{2/3} (n^{1 - 3\eta}\log^2 n)^{1/3} \log^2 n\right)} = 2^{O\left(n^{1 - \eta}\log^{8/3} n\right)}$$
     requiring field size $|\mathbb{F}| \ge 2^{O(L_{M, \pi} \log n)} \le 2^{O(n^{\frac{1}{2} - \frac{3}{2}\eta}\log^2 n)} \le 2^{O(n^{1/2}\log n)}$.
3. **Final black-box union:** Define
   $$\mathcal{H}_\Delta := \mathcal{H}^{(0)} \cup \bigcup_{\pi = 1}^{\lfloor n^B \rfloor} \mathcal{H}^{(\pi)}.$$
   Because $\lfloor n^B \rfloor \le n^{1/2}$, the total size is
   $$|\mathcal{H}_\Delta| \le (1 + n^{1/2}) \cdot 2^{O\left(n^{1-\eta}\log^{8/3} n\right)} = 2^{O\left(n^{1-\eta}\log^{8/3} n\right)},$$
   constructible in deterministic time $\mathrm{poly}(|\mathcal{H}_\Delta|)$.

**Correctness.** Let $\Psi$ be any multilinear $(a_1, p_1, \dots, a_\Delta, p_\Delta, a_{\Delta+1})$-regular formula of size $S = \left(\prod_{i=1}^{\Delta+1} a_i\right)\left(\prod_{i=1}^\Delta p_i\right) \le 2^{K_S}$ and formal degree $\prod_{i=1}^\Delta p_i \le n$ computing a nonzero multilinear polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$. By Lemma 0, we may replace $\Psi$ (in the analysis) by a syntactically multilinear formula $\widetilde{\Psi}$ computing $f$ with $\Sigma_k$ fan-ins $\le a_k$ and $\Pi_k$ fan-ins $= p_k$.

Set $\gamma_i := \log_n p_i \ge 0$ for $i = 1, \dots, \Delta$, and $\Gamma_t := \sum_{i=1}^t \gamma_i$ so $\pi_t := \prod_{i=1}^t p_i = n^{\Gamma_t}$ (with $\pi_0 = 1$). Since $\prod_{i=1}^\Delta p_i \le n$, we have $\Gamma_\Delta \le 1$. Apply Lemma 3 to $(\gamma_1, \dots, \gamma_\Delta)$:

- **If Case 1 holds ($\Gamma_\Delta \le 1 - 3\eta$):** Then $\deg(f) \le \prod_{i=1}^\Delta p_i \le n^{1 - 3\eta}$. Note that for any integers $n \ge 1$ and $D \ge 0$, $\sum_{r=0}^D \binom{n}{r} \le \sum_{r=0}^D \binom{D}{r} n^r = (n+1)^D$ (since $\binom{n}{r} \le n^r$ and $\binom{D}{r} \ge 1$). Expanding $f$ as a sum of multilinear monomials of degree $\le \lfloor n^{1 - 3\eta} \rfloor$ yields a multilinear $\Sigma^{[1]}\Pi\Sigma\Pi$ formula of size at most
  $$4 n^2 \cdot (n+1)^{\lfloor n^{1 - 3\eta} \rfloor} \le S_0.$$
  Hence $\mathcal{H}^{(0)} \subseteq \mathcal{H}_\Delta$ hits $f$.

- **If Case 2 holds:** There exists $t \in \{0, 1, \dots, \Delta - 1\}$ with $\Gamma_t \le B$ and $\gamma_{t+1} > \delta + 3\eta$, meaning $\pi_t \in \{1, 2, \dots, \lfloor n^B \rfloor\}$ and $p_{t+1} > n^{\delta + 3\eta}$. Write $\widetilde{\Psi}$ by cutting immediately below layer $\Pi_{t+1}$:
  $$\widetilde{\Psi} = \sum_{i_1 \le a_1} \prod_{j_1=1}^{p_1} \cdots \sum_{i_{t+1} \le a_{t+1}} \prod_{j_{t+1}=1}^{p_{t+1}} f_{i_1, \dots, i_{t+1}, j_1, \dots, j_{t+1}},$$
  where each $f_{\dots}$ is the subformula rooted at a $\Sigma_{t+2}$ gate (or a leaf linear form when $t = \Delta - 1$). Repeatedly applying distributivity to the top $t + 1$ alternating $\Sigma\Pi$ layers (OSV14 Lemma 6.2, `lem:squeeze`) expands $\widetilde{\Psi}$ into a multilinear depth-4 formula
  $$\Phi = \sum_{u=1}^{M} \prod_{v=1}^{\pi_{t+1}} f_{u, v}$$
  computing $f$. Because $\widetilde{\Psi}$ is syntactically multilinear, within every summand $u \in [M]$ the factors $f_{u, 1}, \dots, f_{u, \pi_{t+1}}$ are supported on pairwise disjoint variable sets. Furthermore:
  1. **Top fan-in:** Since $\pi_0 \le \pi_1 \le \dots \le \pi_t$ and $a_i \ge 1$,
     $$M \le \prod_{i=1}^{t+1} a_i^{\pi_{i-1}} \le \left(\prod_{i=1}^{t+1} a_i\right)^{\pi_t} \le S^{\pi_t} \le 2^{\pi_t \cdot K_S} \le M_{\pi_t}.$$
  2. **Exact bottom degree bound (retaining $\pi_t$):** By Lemma 0 and $\prod_{i=1}^\Delta p_i \le n$, every bottom factor $f_{u, v}$ has total degree at most
     $$D_{t+1} := \prod_{i=t+2}^{\Delta} p_i = \frac{\prod_{i=1}^{\Delta} p_i}{\prod_{i=1}^{t+1} p_i} \le \frac{n}{\pi_t \cdot p_{t+1}} < \frac{n}{\pi_t \cdot n^{\delta + 3\eta}},$$
     where the empty product for $t = \Delta - 1$ equals $1 \le \frac{n}{\pi_{\Delta-1} p_\Delta}$. Because $f_{u,v}$ is multilinear of degree $\le \lfloor D_{t+1} \rfloor$, its sparsity is at most $\sum_{r=0}^{\lfloor D_{t+1} \rfloor} \binom{n}{r} \le (n+1)^{\lfloor D_{t+1} \rfloor}$.
  3. **Depth-4 formula size:** Representing each $f_{u, v}$ as a $\Sigma\Pi$ sum of monomials (each monomial of degree $\le n$ uses at most $n + 2$ gates and wires), the total size of $\Phi$ is at most
     $$|\Phi| \le 1 + M + M \pi_{t+1} + M \pi_{t+1}(n+2)(n+1)^{\lfloor D_{t+1} \rfloor} \le 4 n^2 \cdot M \cdot (n+1)^{\lfloor D_{t+1} \rfloor} \le C_1 n^2 \cdot M_{\pi_t} \cdot (n+1)^{\lfloor n / (\pi_t \cdot n^{\delta + 3\eta}) \rfloor} \le S_{\pi_t}.$$
  Therefore $\Phi$ is hit by $\mathcal{H}^{(\pi_t)} \subseteq \mathcal{H}_\Delta$. $\square$

**Proof of Corollary 1.** Fix $\Delta \ge 1$ (total depth $d = 2\Delta + 1$, or $d = 2\Delta$ with $a_{\Delta+1} = 1$, so $\Delta = \lfloor d/2 \rfloor$). Set $\varepsilon' := C (\log_2 \log_2 n) / \log_2 n$ for a sufficiently large constant $C > 0$, $\delta := \frac{1}{2(\Delta + 1)} - \varepsilon'$, and $\eta := \frac{\frac{1}{2} - (\Delta + 1)\delta}{3\Delta + 3/2} = \frac{(\Delta + 1)\varepsilon'}{3\Delta + 3/2} = \frac{2(\Delta+1)C}{6\Delta+3}\cdot\frac{\log_2\log_2 n}{\log_2 n} > 0$. Because the implicit constant in Theorem 2's $O(\cdot)$ bound is universal (independent of $\delta$ and $\eta$) and $n^{3\eta} = (\log_2 n)^{\frac{6(\Delta+1)C}{6\Delta+3}} \gg \log_2^2 n$ while $n^{\eta} = (\log_2 n)^{\frac{2(\Delta+1)C}{6\Delta+3}} \gg \log_2^{8/3} n$ for large $C$ and sufficiently large $n$, the proof of Theorem 1 applies verbatim to this shrinking $\eta(n)$ and produces an explicit hitting set $\mathcal{H}_\Delta \subseteq \mathbb{K}^n$ (where $\mathbb{K} = \mathbb{F}$ if $|\mathbb{F}|$ is large, or an explicit extension field $\mathbb{K}/\mathbb{F}$ of degree $d_F = O(n^{1/2}\log n)$ when $|\mathbb{F}|$ is small) of size $|\mathcal{H}_\Delta| = 2^{O(n^{1-\eta}\log^{8/3} n)}$ satisfying $d_F |\mathcal{H}_\Delta| < 2^n$ for all regular depth-$d$ multilinear formulas of size $2^{n^\delta}$. Expanding each evaluation in an $\mathbb{F}$-basis of $\mathbb{K}$ gives a homogeneous linear system over $\mathbb{F}$ with $d_F |\mathcal{H}_\Delta| < 2^n$ equations in the $2^n$ multilinear monomial coefficients; by Heintz–Schnorr / Agrawal (OSV14 Theorem 7.1), finding a nonzero kernel vector yields (in $2^{O(n)}$ time) a nonzero multilinear polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$ vanishing on $\mathcal{H}_\Delta$, which therefore requires regular depth-$d$ multilinear formula size $> 2^{n^\delta} = \exp(\tilde{\Omega}(n^{\frac{1}{2\Delta + 2}})) = \exp(\tilde{\Omega}(n^{\frac{1}{2\lfloor d/2 \rfloor + 2}}))$ (i.e., $\exp(\tilde{\Omega}(n^{\frac{1}{d + 1}}))$ for odd $d = 2\Delta + 1$ and $\exp(\tilde{\Omega}(n^{\frac{1}{d + 2}}))$ for even $d = 2\Delta$). $\square$

---

## Section 5: Characteristic-Free Subexponential Hitting Sets for Arbitrary Constant-Depth Multilinear Circuits/Formulas (Proof of Theorem 3)

We now prove Theorem 3, extending subexponential hitting sets to **arbitrary (non-regular)** constant-depth multilinear formulas (and more generally, arbitrary constant-depth algebraic circuits computing multilinear polynomials) of polynomial and quasi-polynomial size over **every field $\mathbb{F}$ of arbitrary characteristic**.

We invoke Michael Forbes's characteristic-free constant-depth lower bound:

> **Fact (Forbes, CCC 2024, Theorem 10, `DOI:10.4230/LIPIcs.CCC.2024.31`):** *Let $\mathbb{K}$ be any field (arbitrary characteristic), let $\Delta' \ge 1$ be an integer, and let $D = o(\log N)$. Then every algebraic circuit over $\mathbb{K}$ of product-depth $\Delta'$ computing $\mathrm{IMM}_{N, D}$ (the $(1,1)$-entry of the product of $D$ symbolic $N \times N$ matrices) has size at least*
> $$N^{\Theta\left( D^{\frac{1}{F_{2\Delta' + 2} - 1}} / \Delta' \right)},$$
> *where $F_k$ is the $k$-th Fibonacci number ($F_0 = 0, F_1 = F_2 = 1, F_3 = 2, \dots$).*

*(Why characteristic $p > 0$ fails in DSY09 / CKS19 / LST21, and why multilinearity completely bypasses it:)* In standard hardness-to-randomness reductions for constant-depth circuits (Dvir–Shpilka–Yehudayoff 2009, Chou–Kumar–Solomon 2019), extracting a root $P$ of $H_{i-1}(y, P) \equiv 0$ relies on Hensel lifting / Newton iteration, which divides by $\partial_{x_i} H_{i-1}$ and breaks in characteristic $p > 0$ whenever $\deg_{x_i}(H_{i-1}) \ge p$ (e.g. $x_i^p - P^p$). For **multilinear** polynomials $f$, we have $\deg_{x_i}(f) \le 1 < p$ for **every** prime $p \ge 2$! Thus $H_{i-1}$ is strictly linear in $x_i$: $H_{i-1} = A \cdot x_i + B$, yielding $P = -B / A$ directly with zero derivatives and zero multiplicity obstructions; Strassen's truncated geometric series and Vandermonde Lagrange homogenization then hold identically in every characteristic.

**Proof of Theorem 3.** Fix constants $\Delta \ge 1$ and $\varepsilon \in (0, 1)$, and let $\mathbb{F}$ be any field. Let $n$ be sufficiently large.

**Step 1 (Hard Polynomial & Explicit Nisan–Wigderson Design).** Set
$$\ell := \lceil n^{\varepsilon/3} \rceil, \qquad D := \lfloor \sqrt{\log_2 \ell} \rfloor, \qquad N := \left\lfloor \sqrt{\frac{\ell}{D}} \right\rfloor.$$
Let $P(z_1, \dots, z_{\ell'}) := \mathrm{IMM}_{N, D}(z)$ be the $(1, 1)$-entry of the product of a $1 \times N$ row vector, $D - 2$ matrices of size $N \times N$, and an $N \times 1$ column vector of distinct indeterminates; thus $P$ has $\ell' = (D - 2)N^2 + 2N \le D N^2 \le \ell$ variables, is homogeneous of degree $D$ with $\{0, 1\}$-coefficients (hence well-defined over every field), and satisfies $D = \Theta(\sqrt{\log N}) = o(\log N)$.

Let $q$ be the smallest prime with $q \ge \ell'$ (by Bertrand's postulate, $\ell' \le q \le 2\ell'$, found deterministically in $\mathrm{poly}(\ell')$ time). Set $a := \lceil \log_q n \rceil \le \lceil 3/\varepsilon \rceil + 1$ (a constant depending only on $\varepsilon$), and let $U := \mathbb{F}_q \times \mathbb{F}_q$ be a universe of size $m := q^2 \le 4\ell^2 = O(n^{2\varepsilon/3})$. Fix a subset $I \subseteq \mathbb{F}_q$ of size $\ell'$, enumerate the first $n$ distinct polynomials $p_1, \dots, p_n \in \mathbb{F}_q[T]$ of degree at most $a$ (possible since $q^{a+1} \ge n$), and define
$$S_i := \{ (u, p_i(u)) : u \in I \} \subseteq U \qquad (i = 1, \dots, n).$$
Then $|S_i| = \ell'$ for all $i \in [n]$, and for every $i \neq j$, $|S_i \cap S_j| \le a$ because $p_i - p_j \not\equiv 0$ has degree $\le a$ and hence at most $a$ roots in $\mathbb{F}_q$.

**Step 2 (Explicit Hitting Set Construction).** Define the polynomial map $G : \mathbb{K}^m \to \mathbb{K}^n$ by $G_i(y) := P(y|_{S_i})$ for $i = 1, \dots, n$, where $\mathbb{K} = \mathbb{F}$ if $|\mathbb{F}| \ge n D + 1$, and otherwise $\mathbb{K}$ is an explicit finite extension $\mathbb{F}_{|\mathbb{F}|^k}$ of degree $k = \lceil \log_{|\mathbb{F}|}(n D + 1) \rceil = O(\log n)$ (an irreducible polynomial of degree $k$ over $\mathbb{F}$ is found deterministically in $\mathrm{poly}(n)$ time). Fix an explicit subset $E \subseteq \mathbb{K}$ of size $|E| = n D + 1$ and define
$$\mathcal{H}_{n, \Delta, \varepsilon} := \{ G(\mathbf{y}) : \mathbf{y} \in E^m \} \subseteq \mathbb{K}^n.$$
Each $G(\mathbf{y})$ is computed in time $O(n D N^3) = \mathrm{poly}(n)$, and the size is
$$|\mathcal{H}_{n, \Delta, \varepsilon}| \le |E|^m = (n D + 1)^{O(n^{2\varepsilon/3})} = 2^{O(n^{2\varepsilon/3} \log n)} \le 2^{O(n^\varepsilon)}$$
for all sufficiently large $n$, constructible in deterministic time $\mathrm{poly}(|\mathcal{H}_{n, \Delta, \varepsilon}|)$.

**Step 3 (Characteristic-Free Linear Hybrid Root Extraction).** Suppose for contradiction that there exists a product-depth-$\Delta$ algebraic circuit $C$ over $\mathbb{F}$ of size $S$ computing a nonzero multilinear polynomial $f(x_1, \dots, x_n) \in \mathbb{F}[x_1, \dots, x_n]$ that vanishes on $\mathcal{H}_{n, \Delta, \varepsilon}$. Since $f$ is multilinear, $\deg(f) \le n$, so $\deg(f(G(y))) \le n D < |E|$. By the DeMillo–Lipton–Schwartz–Zippel lemma over $\mathbb{K}$, $f(G(y)) \equiv 0$ as a formal polynomial in $\mathbb{K}[y_1, \dots, y_m]$, hence also in $\overline{\mathbb{F}}[y_1, \dots, y_m]$ (where $\overline{\mathbb{F}}$ is the algebraic closure of $\mathbb{K}$).

For $i = 0, 1, \dots, n$, define the hybrid polynomial
$$H_i(y, x_{i+1}, \dots, x_n) := f(G_1(y), \dots, G_i(y), x_{i+1}, \dots, x_n) \in \overline{\mathbb{F}}[y, x_{i+1}, \dots, x_n].$$
Since $H_0 = f \not\equiv 0$ and $H_n = f(G(y)) \equiv 0$, let $i \in \{1, \dots, n\}$ be the smallest index with $H_i \equiv 0$, so $H_{i-1} \not\equiv 0$. Because $f$ is **multilinear**, $\deg_{x_i}(f) \le 1$, so writing $f = f_1(x_{\neq i}) x_i + f_0(x_{\neq i})$ yields
$$H_{i-1}(y, x_i, x_{>i}) = A(y, x_{>i}) \cdot x_i + B(y, x_{>i}),$$
where
$$A(y, x_{>i}) = H_{i-1}|_{x_i = 1} - H_{i-1}|_{x_i = 0}, \qquad B(y, x_{>i}) = H_{i-1}|_{x_i = 0}.$$
Evaluating at $x_i = G_i(y) = P(y|_{S_i})$ gives $A(y, x_{>i}) \cdot P(y|_{S_i}) + B(y, x_{>i}) = H_i \equiv 0$. Moreover, $A \not\equiv 0$: if $A \equiv 0$, then $H_{i-1} = B = H_i \equiv 0$, contradicting $H_{i-1} \not\equiv 0$. Note that this step requires **no partial derivatives and no assumption on $\mathrm{char}(\mathbb{F})$**.

Write $z := y|_{S_i}$ (length $\ell'$) and $w := (y_{U \setminus S_i}, x_{>i})$. Since $\overline{\mathbb{F}}$ is infinite and $A(z, w) \not\equiv 0$, there exist $\mathbf{c} = (\mathbf{c}_y, \mathbf{c}_x) \in \overline{\mathbb{F}}^{|w|}$ and $\mathbf{u} \in \overline{\mathbb{F}}^{\ell'}$ such that $A(\mathbf{u}, \mathbf{c}) \neq 0$. Define the shifted, normalized polynomials in $\overline{\mathbb{F}}[z]$:
$$a(z) := \frac{A(z + \mathbf{u}, \mathbf{c})}{A(\mathbf{u}, \mathbf{c})}, \qquad b(z) := -\frac{B(z + \mathbf{u}, \mathbf{c})}{A(\mathbf{u}, \mathbf{c})}.$$
Then $a(\mathbf{0}) = 1$ (so $1 - a(z)$ has zero constant term) and $a(z) \cdot P(z + \mathbf{u}) = b(z)$ identically in $\overline{\mathbb{F}}[z]$.

**Step 4 (Truncated Strassen Geometric Series & Exact Lagrange Homogenization).** Define
$$Q(z) := b(z) \cdot \sum_{r=0}^{D} (1 - a(z))^r \in \overline{\mathbb{F}}[z].$$
In $\overline{\mathbb{F}}[z]$, using $b(z) = a(z) P(z + \mathbf{u})$ and the telescoping identity $a \sum_{r=0}^D (1 - a)^r = 1 - (1 - a)^{D+1}$,
$$Q(z) - P(z + \mathbf{u}) = -(1 - a(z))^{D+1} P(z + \mathbf{u}).$$
Since $1 - a(\mathbf{0}) = 0$, every monomial in $(1 - a(z))^{D+1}$ has total degree at least $D + 1$. Since $\deg(P(z + \mathbf{u})) = D$, the sum of all homogeneous components of $Q(z)$ of degree at most $D$ equals $P(z + \mathbf{u})$ identically in $\overline{\mathbb{F}}[z]$:
$$\mathrm{Hom}_{\le D}(Q(z)) = P(z + \mathbf{u}).$$
Moreover, since $f$ is multilinear ($\deg(f) \le n$) and $\deg(G_r) = D$, we have $\deg_z(a(z)) \le n D$ and $\deg_z(b(z)) \le n D$, whence
$$M_Q := \deg_z(Q(z)) \le (D + 1) n D \le 2 n D^2.$$
Write $Q(z) = \sum_{k=0}^{M_Q} Q_k(z)$ where $Q_k$ is homogeneous of degree $k$. Pick $M_Q + 1$ distinct scalars $\alpha_0, \dots, \alpha_{M_Q} \in \overline{\mathbb{F}}$ (possible since $\overline{\mathbb{F}}$ is infinite). Because the Vandermonde matrix $V = (\alpha_j^k)_{0 \le j, k \le M_Q}$ has determinant $\prod_{0 \le r < s \le M_Q} (\alpha_s - \alpha_r) \neq 0$ over $\overline{\mathbb{F}}$ (in **every characteristic**), there exists a unique vector $(\lambda_0, \dots, \lambda_{M_Q}) \in \overline{\mathbb{F}}^{M_Q + 1}$ such that $\sum_{j=0}^{M_Q} \lambda_j \alpha_j^k = 1$ for $0 \le k \le D$ and $0$ for $D < k \le M_Q$. Consequently,
$$P(z + \mathbf{u}) = \sum_{k=0}^{D} Q_k(z) = \sum_{j=0}^{M_Q} \lambda_j Q(\alpha_j z) \implies P(z) = \sum_{j=0}^{M_Q} \lambda_j Q(\alpha_j(z - \mathbf{u})).$$

**Step 5 (Constant-Depth Circuit Construction & Contradiction).** For each $j \in \{0, \dots, M_Q\}$ and each $r < i$, consider the polynomial $g_{r, j}(z) := G_r(\alpha_j(z - \mathbf{u}) + \mathbf{u}, \mathbf{c}_y)$. Because $|S_r \cap S_i| \le a$, after fixing $y_{U \setminus S_i} = \mathbf{c}_y$, the polynomial $g_{r, j}(z)$ depends on at most $a$ variables of $z$ and has total degree at most $D$. Expanding $g_{r, j}(z)$ into monomials yields a $\Sigma\Pi$ circuit (product-depth $1$) of size at most $(D + 1)\binom{a + D}{a} \le (D + 1)^{a+1}$.

Substituting $x_r \leftarrow g_{r, j}(z)$ ($r < i$), $x_i \leftarrow 0$ or $1$, and $x_r \leftarrow (\mathbf{c}_x)_r$ ($r > i$) into $C$ yields circuits for $a(\alpha_j(z - \mathbf{u}))$, $1 - a(\alpha_j(z - \mathbf{u}))$, and $b(\alpha_j(z - \mathbf{u}))$ of product-depth at most $\Delta + 1$ and size $O(S + n(D+1)^{a+1})$. Computing $Q(\alpha_j(z - \mathbf{u})) = \sum_{r=0}^D b(\alpha_j(z-\mathbf{u})) (1 - a(\alpha_j(z-\mathbf{u})))^r$ adds one product layer of fan-in $\le D + 1$ (increasing product-depth to $\le \Delta + 2$) and one top sum layer. Taking the outer linear combination $\sum_{j=0}^{M_Q} \lambda_j Q(\alpha_j(z-\mathbf{u}))$ merges into the top sum gate without increasing product-depth. Thus $P(z) = \mathrm{IMM}_{N, D}(z)$ is computed over $\overline{\mathbb{F}}$ by an algebraic circuit $C'$ of **product-depth $\Delta' := \Delta + 2$** and size
$$S' = O\!\left((M_Q + 1)\left(S + n(D+1)^{a+1} + D^2\right)\right) = O\!\left(n D^2 \left(S + n(D+1)^{a+1}\right)\right).$$
Since $a \le \lceil 3/\varepsilon \rceil + 1$ and $D = \Theta(\sqrt{\log n})$, we have $(D+1)^{a+1} = (\log n)^{O(1/\varepsilon)} = n^{o(1)}$ and $N = \Theta(n^{\varepsilon/6} / (\log n)^{1/4})$. Therefore, for any $S = n^{o_{\Delta,\varepsilon}((\log n)^{\beta_\Delta})}$ with $\beta_\Delta := \frac{1}{2(F_{2\Delta+6} - 1)}$,
$$S' \le n^{O(1)} \cdot S = N^{O(1/\varepsilon)} \cdot n^{o_{\Delta,\varepsilon}((\log n)^{\beta_\Delta})} \ll N^{\Theta\left(D^{\frac{1}{F_{2\Delta' + 2} - 1}} / \Delta'\right)} = N^{\Theta\left((\log N)^{\beta_\Delta} / (\Delta + 2)\right)},$$
contradicting Forbes (CCC 2024, Theorem 10) over $\overline{\mathbb{F}}$. Hence $\mathcal{H}_{n, \Delta, \varepsilon}$ hits $f$. $\square$

---

## Section 6: Sharpness of $(\log M)(\log S) = o(n)$ via Unbounded-Depth Multilinear Formula Barrier (Proof of Proposition 4)

**Proof of Proposition 4.** Let $\Phi$ be a syntactically multilinear fan-in-2 formula of size $s$ (number of gates) computing a polynomial $f \in \mathbb{F}[x_1, \dots, x_n]$, and fix any integer threshold $D \in [1, n]$ (below we set $D := \lceil n^{1-\eta} \rceil$). For any subformula $u$, let $V(u) \subseteq [n]$ denote its syntactic variable set.

We claim by induction on $(|V(\Phi)|, s)$ that $\Phi$ can be written identically as a sum of at most $T(|V(\Phi)|, s) \le (2s)^{\lfloor |V(\Phi)| / D \rfloor}$ products of syntactically variable-disjoint multilinear polynomials, each depending on at most $D$ variables (where any constant factors in a product are merged into a single scalar, so each product contains at most $n$ non-constant factors).

- **Base case ($|V(\Phi)| \le D$):** $\Phi$ itself is a single ($1 = (2s)^0$) product of one factor depending on $\le D$ variables.
- **Inductive step ($|V(\Phi)| > D$):** Choose a *minimal* gate $v$ in $\Phi$ with $|V(v)| > D$ (meaning every child of $v$ has $|V| \le D$; since $|V(x_i)| = 1 \le D$, $v$ is not a leaf). Because $\Phi$ is a formula (tree), there is a unique path from $v$ to the root, giving the exact identity (Raz–Shpilka–Yehudayoff 2008, Claim 5.6)
  $$\Phi = \Phi|_{v = 0} + v \cdot Q_v,$$
  where $\Phi|_{v=0}$ has size $\le s - 1$ and $\le |V(\Phi)|$ variables, and $Q_v$ is the product of all sibling subformulas attached to $\times$-gates along the path from $v$ to the root. Because $\Phi$ is syntactically multilinear, $V(Q_v) \subseteq V(\Phi) \setminus V(v)$, so $|V(Q_v)| \le |V(\Phi)| - |V(v)| \le |V(\Phi)| - D - 1 < |V(\Phi)| - D$, and $Q_v$ is a syntactically multilinear fan-in-2 formula of size $\le s - 1$.
  - If $v = v_1 \times v_2$, then $|V(v_1)|, |V(v_2)| \le D$ and $V(v_1), V(v_2), V(Q_v)$ are pairwise disjoint; recursively decomposing $Q_v$ gives at most $T(|V(\Phi)| - D, s - 1)$ products for $v \cdot Q_v$.
  - If $v = v_1 + v_2$, then $|V(v_1)|, |V(v_2)| \le D$ and $V(v_1), V(v_2)$ are both disjoint from $V(Q_v)$; writing $v \cdot Q_v = v_1 Q_v + v_2 Q_v$ and recursively decomposing $Q_v$ gives at most $2 \cdot T(|V(\Phi)| - D, s - 1)$ products.

Thus $T(m, s) \le T(m, s - 1) + 2 \cdot T(m - D, s - 1)$ with $T(m, 0) = 0$. Unrolling the first argument over $s$ gives $T(m, s) \le 2s \cdot T(m - D, s) \le (2s)^{\lfloor m / D \rfloor}$.

Taking $D := \lceil n^{1 - \eta} \rceil$ ensures $\lfloor n / D \rfloor \le n / n^{1-\eta} = n^\eta$ identically for all $n \ge 1$ and $\eta \in (0, 1)$, yielding $M \le (2s)^{\lfloor n/D \rfloor} \le (2s)^{n^\eta}$ (so $\log_2 M = O(n^\eta \log s)$). Merging constant factors inside each product leaves at most $n$ non-constant variable-disjoint factors per summand, and expanding each factor of variable-support $\le D$ into its at most $2^D \le 2 \cdot 2^{n^{1-\eta}}$ monomials (each of size $\le n + 2$) yields a multilinear $\Sigma^{[M]}\Pi\Sigma\Pi$ formula of size $|\Phi| = O(M n^2 2^D) = O(M n^2 2^{n^{1-\eta}})$, so $\log_2 |\Phi| \le n^{1-\eta} + O(n^\eta \log s + \log n)$.

Consequently, suppose there existed an explicit subexponential hitting set (size $< 2^n$) for multilinear $\Sigma^{[M]}\Pi\Sigma\Pi$ formulas whenever $(\log M)^a (\log S) = o(n)$ for some constant $a \in (0, 1)$. Setting $\eta := \frac{1}{2}$ and letting $s := 2^{n^\gamma}$ for any constant $\gamma$ with $0 < \gamma < \frac{1 - a}{2(1 + a)}$, every unbounded-depth syntactically multilinear formula of size $\le s$ (in particular every polynomial-size formula) reduces to $\Sigma^{[M]}\Pi\Sigma\Pi$ with $\log_2 M = O(n^{1/2 + \gamma})$ and $\log_2 |\Phi| = O(n^{1/2 + \gamma})$, satisfying
$$(\log M)^a (\log |\Phi|) = O\!\left(n^{(1 + a)\left(\frac{1}{2} + \gamma\right)}\right) = o(n)$$
(since $(1 + a)(\frac{1}{2} + \gamma) < \frac{1 + a}{2} + \frac{1 - a}{2} = 1$). This would immediately yield explicit subexponential hitting sets for unbounded-depth multilinear formulas of size $2^{n^\gamma}$ and (via Heintz–Schnorr / Agrawal) explicit $\exp(n^{\Omega(1)})$ lower bounds for unbounded-depth multilinear formulas (breaking Raz's $n^{\Omega(\log n)}$ barrier). $\square$

---

## Section 7: Mechanical Verification & Honest Scope Assessment

### Mechanical Verification (`verify.py`)
All algebraic identities, exact rational inequalities, witness-extraction bounds, finite-field constructions, and symbolic decompositions in this paper have been checked in `verify.py` using **pure Python standard library only** (`fractions`, `itertools`, `random`), with **zero `float`, zero `complex`, zero `ast.Div` (`/`), and zero negative `ast.Pow`**, passing `.venv/bin/python -B -W error -u targets/oliveira-1411.7492-regular-multilinear-hs/verify.py`:
- **Suite 1:** Witness extraction (10,000 sequences), exact integer/`Fraction` verification of all Lemma 1 constants & union bound ($e < 272/100$), exact full enumeration of $k$-wise independent polynomial hashing $\mathbb{F}_{2^3} \to [4]$, and exact $\mathbb{Q}$-rank ROABP width verification on concrete depth-4 multilinear polynomials.
- **Suite 2:** Exact rational exponent-vector verification of Theorem 2's balance $\tau = n^{1/3} L_S^{2/3}/L_M^{1/3}$, $\mu = (n/(L_M L_S))^{2/3} \ge 100$ threshold, depth-4 threshold $\delta < 1/2$, and binomial sum bound $\sum_{r=0}^D \binom{n}{r} \le (n+1)^D$.
- **Suite 3:** Exact rational verification of $(\Delta+1)\delta + (3\Delta+3/2)\eta \le 1/2$ for all $\Delta \in [1, 50]$, stress-test of Lemma 3 & exact $\pi_t \cdot \pi_t^{-1} = 1$ cancellation over $40,072$ adversarial and random profiles, and exact depth-7 regular multilinear formula squeezing over $\mathbb{Z}[x_0, \dots, x_7]$.
- **Suite 4:** Explicit Reed–Solomon NW design verification and end-to-end exact symbolic recovery of 8-variable $\mathrm{IMM}_{2,3}$ over $\mathbb{F}_{2^5}$ (char 2), $\mathbb{F}_{3^3}$ (char 3), and $\mathbb{F}_{5^2}$ (char 5) via linear hybrid root extraction, Strassen geometric series, and Vandermonde Lagrange homogenization.
- **Suite 5:** Exact verification of Proposition 4's centroid decomposition on 40 random unbounded-depth fan-in-2 syntactically multilinear formulas over $\mathbb{Z}[x_0, \dots, x_9]$.

### Honest Scope & What Remains Open
- **Resolved verbatim (unconditional & self-contained):** **Open Question 1** of Oliveira–Shpilka–Volk (`arXiv:1411.7492v1` §8, L1750) — improving the hitting set size for regular depth-$d$ multilinear formulas from $\exp(n^{1 - 1/\exp(d)})$ to $\exp(\tilde{O}(n^{1 - \Omega(1/d)}))$ in the full subexponential-size ($2^{n^{\Omega(1/d)}}$), arbitrary-characteristic setting — together with the §8 L1748 question of matching Raz–Yehudayoff's $\exp(\tilde{\Omega}(n^{1/2}))$ depth-4 and $\exp(\tilde{\Omega}(n^{\Omega(1/d)}))$ regular depth-$d$ lower bounds via explicit hitting sets (Theorems 1 & 2, Corollaries 1 & 2).
- **Resolved in the polynomial & quasi-polynomial size regime over arbitrary fields (citing Forbes CCC 2024 Theorem 10):** **Open Question 2** (`arXiv:1411.7492v1` §8, L1752) for arbitrary (non-regular) depth-$d$ multilinear formulas and circuits of size $S = n^{o((\log n)^{\beta_\Delta})}$ over every field of arbitrary characteristic, achieving hitting set size $2^{O(n^\varepsilon)}$ for every $\varepsilon > 0$ (Theorem 3).
- **Still open:** Constructing explicit subexponential hitting sets for *arbitrary (non-regular)* depth-$d$ ($d \ge 5$) multilinear formulas of *subexponential size* $S = 2^{n^{\delta_d}}$ (which would also yield explicit $\exp(n^{\delta_d})$ lower bounds for arbitrary depth-$d$ multilinear formulas via hitting sets, without relying on Forbes CCC 2024).
- **Peer-review disclaimer:** This is a written proof with exact computational verification of its key lemmas and finite-field algebraic steps (`verify.py`); it has not undergone external peer review.
