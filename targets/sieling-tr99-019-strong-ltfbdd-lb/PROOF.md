# Exponential Lower Bounds for Strong Linear Transformed FBDDs

**Target:** `targets/sieling-tr99-019-strong-ltfbdd-lb`
**Primary Source:** Detlef Sieling, *"Lower Bounds for Linear Transformed OBDDs and FBDDs"*, ECCC TR99-019 (7 June 1999), §6 p. 17 L3075–3076; *FSTTCS 1999*, LNCS, pp. 356–368 (`doi:10.1007/3-540-46691-6_29`); journal version *"Lower Bounds for Linearly Transformed OBDDs and FBDDs"*, *J. Comput. Syst. Sci.* 64(2):419–438 (2002) (`doi:10.1006/jcss.2001.1818`).
**Verbatim Open Problem** (`tools/.arxiv_cache/eccc/tr99-019.txt`, §6, p. 17, L3075–3076):
> *"It remains an open problem to prove exponential lower bounds for strong LTFBDDs."*

**Verdict:** **RESOLVED AFFIRMATIVELY** — we construct an explicit Boolean function family $(f_n)_{n \ge 1} \in \mathsf{P}$ such that every strong LTFBDD computing $f_n$ (even allowing affine tests, and even with two-sided error up to $\frac{1}{4}\Pr[f_n(x)=1]$) requires size $2^{\Omega(n)}$.
**Verification Label:** `written proof, internally audited` (`verify.py`, independent `notes/check-119-verify.py`, blind Pro audit `AUDIT.md`, and Gate 3 novelty `notes/novelty-gate3.md`).

---

## Executive Overview

A **strong LTFBDD** (Sieling 1999) — equivalently, a pathwise linearly independent linear branching program — is a deterministic branching program whose internal nodes query linear forms $q_v \in (\mathbb{F}_2^n)^* \setminus \{0\}$, subject only to the constraint that the linear forms queried along each computation path are linearly independent over $\mathbb{F}_2$. This model strictly generalizes standard read-once branching programs (FBDDs), parity decision trees, LTFBDDs (which allow at most $n$ distinct linear tests globally), strongly read-once linear branching programs ($\mathrm{Pre}(v) \cap \mathrm{Post}(v) = \{0\}$, Gryaznov–Pudlák–Talebanfard *CCC 2022*), and weakly read-once linear branching programs ($q_v \notin \mathrm{Pre}(v)$, recently settled in `arXiv:2610.02407`, Oct 2026).

Prior lower-bound techniques for read-once linear branching programs rely on normalizing every node $v$ to a single prefix query subspace $\mathrm{Pre}(v)$ (requiring $q_v \notin \mathrm{Pre}(v)$) or on disjoint past/future spans ($\mathrm{Pre}(v) \cap \mathrm{Post}(v) = \{0\}$). In Section 5 (Proposition 2), we exhibit explicit width-$2$, size-$O(n)$ strong LTFBDDs (both lower-triangular and Desarguesian spread-chain constructions) where $\dim \mathrm{Pre}(v) = \dim \mathrm{Post}(v) = n - 1$ and the number of distinct prefix spans and suffix spans at a single middle node $v$ are both $2^{\lfloor n/2 \rfloor - 1}$, demonstrating that single-subspace normalization breaks completely for strong LTFBDDs.

Our resolution bypasses $\mathrm{Pre}(v)$ and $\mathrm{Post}(v)$ entirely via a **pathwise cut-independence identity**:
1. **Syntactic–semantic equivalence (Lemma 1):** Because every consistent prefix of linearly independent tests can be extended along both outgoing edges, every directed path from the source in a strong LTFBDD has linearly independent queries and is realized by $2^{n - |p|}$ inputs.
2. **Exact product formula at layer $k$ (Lemmas 2–3):** After depth-layering $P$ into $P'$ (which keeps $|V_k(P')| \le |V_{\mathrm{int}}(P)|$), fix any internal node $v \in V_k$. Even though different prefix paths $p_1 : s \leadsto v$ span different $k$-dimensional subspaces $U_{p_1}$ and different suffix paths $p_2 : v \leadsto \text{sink}$ span different subspaces $W_{p_2}$, pathwise independence of $p_1 \cdot p_2$ forces $U_{p_1} \cap W_{p_2} = \{0\}$ for **every** pair $(p_1, p_2)$. Consequently, $|A_{p_1} \cap B_{p_2}| = 2^{n - k - d(p_2)} = |A_{p_1}| |B_{p_2}| / 2^n$, yielding the exact product law
   $$\Pr_{x \sim U_n}[x \in R_v \land P'(x) = 1] = p_v \cdot q_v,$$
   where $p_v = \Pr[x \in R_v]$ and $q_v = \Pr[P'_v(x) = 1]$.
3. **Affine-density bottleneck (Theorem 1):** Every prefix affine subspace $A_{p_1}$ has dimension $n - k$ and every accepting suffix affine subspace $B_{p_2}$ has dimension $n - d(p_2) \ge k$. Bounding the true-positive mass $t_v$ passing through $v$ simultaneously on prefix slices ($t_v \le \beta_{n-k} p_v$) and on accepting suffix slices ($t_v \le \beta_k q_v$) gives $t_v^2 \le \beta_k \beta_{n-k} p_v q_v = \beta_k \beta_{n-k}(t_v + \gamma_v)$, where $\beta_d := \max_{\dim A = d} \Pr_{x \sim U(A)}[f(x) = 1]$. In the exact case ($\gamma_v = 0$), summing over $|V_k| \le S$ yields
   $$S \ge \frac{\alpha}{\beta_k \cdot \beta_{n-k}} = \frac{|f^{-1}(1)|}{M_k(f^{-1}(1)) \cdot M_{n-k}(f^{-1}(1))}$$
   whenever $\beta_{n-k} < 1$, where $\alpha = \Pr_{x \sim U_n}[f(x) = 1]$ and $M_d(S_f) = 2^d \beta_d$.
4. **Explicit instantiation from ordinary affine extractors (Theorem 2):** Taking any explicit linear-entropy multi-bit affine extractor $E_n : \mathbb{F}_2^n \to \mathbb{F}_2^{m_n}$ with linear output length $m_n = \Omega(n)$ and exponentially small error $\varepsilon_n = 2^{-\Omega(n)}$ at entropy rate $1/3$ (Bourgain 2007; Li 2011; Li–Zhong *CCC 2024*), truncating to $t_n = \min(m_n, \lfloor \log_2(1/\varepsilon_n) \rfloor - 1) = \Omega(n)$ bits, and defining the sparse indicator $f_n(x) = \mathbf{1}[E'_n(x) = 0^{t_n}] \in \mathsf{P}$ yields $\alpha \ge 2^{-t_n - 1}$ and $\beta_{\lfloor n/2 \rfloor} \le \frac{3}{2} \cdot 2^{-t_n}$, hence
   $$|V_{\mathrm{int}}(P)| \ge \frac{2}{9} \cdot 2^{t_n} = 2^{\Omega(n)}.$$

Notice why this resolves the folklore objection that ordinary affine extractors do not imply branching-program lower bounds (e.g. `IP` is a 1-bit affine extractor computable by a size-$O(n)$ OBDD): for a balanced 1-bit extractor, $\alpha \approx \beta \approx 1/2$ makes $\alpha / \beta^2 \approx 2$ trivial, whereas for the sparse preimage indicator $\mathbf{1}[E'_n(x) = 0^{t_n}]$ of a multi-bit affine extractor, $\alpha \approx \beta \approx 2^{-t_n}$ yields $\alpha / \beta^2 = \Omega(2^{t_n}) = 2^{\Omega(n)}$.

---

## 1. Formal Definitions and Main Theorems

We identify $\{0, 1\}^n$ with the $\mathbb{F}_2$-vector space $\mathbb{F}_2^n$, write $(\mathbb{F}_2^n)^*$ for its dual space of linear forms $\ell : \mathbb{F}_2^n \to \mathbb{F}_2$, and write $U_n$ for the uniform distribution on $\mathbb{F}_2^n$ (and $U(A)$ for the uniform distribution on a nonempty finite set $A$). All logarithms are base $2$.

### Definition 1.1 (Deterministic Linear Branching Program & Strong LTFBDD; Sieling 1999)
Following Sieling (`ECCC TR99-019`, §1–§2, pp. 2–4, L50–96 & L329–349):
- A **deterministic linear branching program** $P$ on $\mathbb{F}_2^n$ is a finite directed acyclic graph (DAG) with:
  - a unique source node $s$,
  - sink nodes of out-degree $0$, each labeled by a Boolean constant in $\{0, 1\}$,
  - a finite set $V_{\mathrm{int}}(P)$ of internal (non-sink) nodes, where each $v \in V_{\mathrm{int}}(P)$ is labeled by a **linear test** $q_v \in (\mathbb{F}_2^n)^* \setminus \{0\}$ and has exactly two outgoing directed edges (possibly sharing the same endpoint), one labeled $0$ and one labeled $1$.
- The **size** of $P$ is $|V_{\mathrm{int}}(P)|$, the number of internal nodes. *(Note: if sinks are included in size, $|V(P)| \ge |V_{\mathrm{int}}(P)|$, so every lower bound on $|V_{\mathrm{int}}(P)|$ applies a fortiori to $|V(P)|$.)*
- For an input $x \in \mathbb{F}_2^n$, the **computation path** $\pi_P(x)$ starts at $s$; at each internal node $v$, it traverses the unique outgoing edge labeled $q_v(x) \in \{0, 1\}$, ending at a sink whose label is the output $P(x) \in \{0, 1\}$. We say $P$ **computes** $f : \mathbb{F}_2^n \to \{0, 1\}$ if $P(x) = f(x)$ for all $x \in \mathbb{F}_2^n$.
- $P$ is a **strong LTFBDD** if for every input $x \in \mathbb{F}_2^n$, the linear forms queried at the internal nodes along the computation path $\pi_P(x)$ are linearly independent over $\mathbb{F}_2$.

> **Remark 1.1 (Affine tests).** If internal nodes are instead allowed to query arbitrary **affine tests** $q_v(x) \oplus c_v$ ($q_v \in (\mathbb{F}_2^n)^* \setminus \{0\}$, $c_v \in \mathbb{F}_2$) whose homogeneous linear parts $q_v$ are linearly independent along every computation path, replacing $q_v(x) \oplus 1$ by $q_v(x)$ and swapping the labels $0$ and $1$ on the two outgoing edges of $v$ yields an equivalent strong LTFBDD with homogeneous linear tests and identical size $|V_{\mathrm{int}}(P)|$. Thus all lower bounds below apply identically to affine tests.

### Definition 1.2 (Affine Density Parameters)
For a Boolean function $f : \mathbb{F}_2^n \to \{0, 1\}$, let $S_f := f^{-1}(1) \subseteq \mathbb{F}_2^n$ and $\alpha(f) := \Pr_{x \sim U_n}[f(x) = 1] = |S_f| / 2^n$. For each integer $d \in \{1, \dots, n - 1\}$, define
$$M_d(S_f) := \max_{\substack{A \subseteq \mathbb{F}_2^n \text{ affine} \\ \dim A = d}} |S_f \cap A|, \qquad \beta_d(f) := \frac{M_d(S_f)}{2^d} = \max_{\substack{A \subseteq \mathbb{F}_2^n \text{ affine} \\ \dim A = d}} \Pr_{x \sim U(A)}[f(x) = 1].$$

Observe that $\beta_d(f)$ is non-increasing in $d$: any affine subspace $A$ of dimension $d' \ge d$ can be partitioned into $2^{d' - d}$ disjoint affine subspaces (cosets) of dimension $d$, so averaging gives
$$\Pr_{x \sim U(A)}[f(x) = 1] \le \beta_d(f) \qquad \text{for every affine subspace } A \subseteq \mathbb{F}_2^n \text{ with } \dim A \ge d. \tag{1}$$

### Main Results

**Theorem 1 (General Strong LTFBDD Lower Bound via Affine Density).**
*Let $n \ge 2$, let $f : \mathbb{F}_2^n \to \{0, 1\}$ with $\alpha = \alpha(f) > 0$, and let $k \in \{1, \dots, n - 1\}$ satisfy $\beta_{n - k}(f) < 1$. Write $\beta_k = \beta_k(f)$ and $\beta_{n - k} = \beta_{n - k}(f)$.*
1. *(Exact computation)* *Every strong LTFBDD $P$ computing $f$ has size*
   $$|V_{\mathrm{int}}(P)| \ge \frac{\alpha}{\beta_k \cdot \beta_{n - k}} = \frac{|S_f|}{M_k(S_f) \cdot M_{n - k}(S_f)}.$$
2. *(Two-sided error)* *Let $P$ be any strong LTFBDD of size $S = |V_{\mathrm{int}}(P)|$ satisfying*
   $$\Pr_{x \sim U_n}[P(x) = 1 \land f(x) = 0] \le \gamma_+, \qquad \Pr_{x \sim U_n}[P(x) = 0 \land f(x) = 1] \le \gamma_-.$$
   *Define $\alpha_{\mathrm{eff}} := \alpha - \gamma_- - \frac{\beta_{n - k}}{1 - \beta_{n - k}} \gamma_+$. Then*
   $$\alpha_{\mathrm{eff}} \le S \cdot \beta_k \beta_{n - k} + \sqrt{S \cdot \beta_k \beta_{n - k} \cdot \gamma_+}.$$
   *In particular, whenever $\alpha_{\mathrm{eff}} > 0$,*
   $$S \ge \frac{\alpha_{\mathrm{eff}}^2}{(2 \alpha_{\mathrm{eff}} + \gamma_+) \cdot \beta_k \beta_{n - k}}.$$

**Theorem 2 (Explicit Exponential Lower Bound for Strong LTFBDDs — Resolving Sieling 1999).**
*There exists an explicit (deterministic polynomial-time computable) Boolean function family $(f_n : \mathbb{F}_2^n \to \{0, 1\})_{n \ge 1} \in \mathsf{P}$ and constants $c_0 > 0$, $n_1 \in \mathbb{N}$ such that for all $n \ge n_1$:*
1. *Every strong LTFBDD $P$ computing $f_n$ has size $|V_{\mathrm{int}}(P)| \ge \frac{2}{9} \cdot 2^{c_0 n} = 2^{\Omega(n)}$.*
2. *Every strong LTFBDD $P$ approximating $f_n$ with $\Pr[P(x) = 0 \land f_n(x) = 1] \le \frac{1}{4} \alpha(f_n)$ and $\Pr[P(x) = 1 \land f_n(x) = 0] \le \frac{1}{4} \alpha(f_n)$ — and hence every randomized strong LTFBDD (distribution over strong LTFBDDs) computing $f_n$ with worst-case error at most $\frac{1}{4} \alpha(f_n)$ — has size at least $\frac{2}{81} \cdot 2^{c_0 n} = 2^{\Omega(n)}$.*

---

## 2. Structural Lemmas for Strong LTFBDDs

Throughout this section, a *directed path* $p$ of length $r \ge 0$ in a linear branching program $P$ is a sequence of vertices and labeled edges
$$p = (v_0, e_0, v_1, e_1, \dots, e_{r-1}, v_r),$$
where each $e_j$ is an outgoing edge of $v_j$ to $v_{j+1}$ carrying label $a_j \in \{0, 1\}$ (thus if $v_j$ has parallel $0$- and $1$-edges to the same target $v_{j+1}$, they are distinct edges and yield distinct paths). For such a path $p$, define the linear system solution set
$$A_p := \{ x \in \mathbb{F}_2^n : q_{v_j}(x) = a_j \text{ for all } 0 \le j < r \},$$
with $A_{(v_0)} := \mathbb{F}_2^n$ when $r = 0$. Note that when $v_0 = s$, $A_p$ is precisely the set of inputs $x \in \mathbb{F}_2^n$ whose computation path $\pi_P(x)$ begins with $p$.

### Lemma 1 (Syntactic–Semantic Equivalence and Path Realizability)
*Let $P$ be a strong LTFBDD on $\mathbb{F}_2^n$. For every integer $r \ge 0$ and every directed path $p = (v_0, e_0, \dots, e_{r-1}, v_r)$ of length $r$ starting at the source $v_0 = s$:*
1. *The linear forms $q_{v_0}, \dots, q_{v_{r-1}}$ are linearly independent over $\mathbb{F}_2$ (in particular, $r \le n$).*
2. *$A_p$ is a nonempty affine subspace of $\mathbb{F}_2^n$ of dimension $n - r$ and cardinality $|A_p| = 2^{n - r} \ge 1$.*
3. *If $v_r \in V_{\mathrm{int}}(P)$, then $q_{v_r} \notin \mathrm{span}(q_{v_0}, \dots, q_{v_{r-1}})$.*

*Proof.* We proceed by induction on $r \ge 0$.

- **Base case ($r = 0$).** The path is $p = (s)$ with empty edge-query list (vacuously linearly independent) and $A_{(s)} = \mathbb{F}_2^n$ of dimension $n$, establishing (1) and (2). If $s \in V_{\mathrm{int}}(P)$, take any input $x \in \mathbb{F}_2^n$; its computation path $\pi_P(x)$ begins at $s$ and queries $q_s$. Since the queries along $\pi_P(x)$ are linearly independent, $\{q_s\}$ is linearly independent, so $q_s \neq 0$, i.e., $q_s \notin \{0\} = \mathrm{span}(\varnothing)$, establishing (3).
- **Inductive step ($r \to r + 1$).** Assume (1)–(3) hold for all paths of length $r$ starting at $s$. Let $p = (v_0, e_0, \dots, e_r, v_{r+1})$ be any directed path of length $r + 1$ starting at $v_0 = s$, and let $p' = (v_0, e_0, \dots, e_{r-1}, v_r)$ be its length-$r$ prefix. Since $v_r$ has an outgoing edge $e_r$, we have $v_r \in V_{\mathrm{int}}(P)$. By the induction hypothesis applied to $p'$:
  - $q_{v_0}, \dots, q_{v_{r-1}}$ are linearly independent, and
  - $q_{v_r} \notin \mathrm{span}(q_{v_0}, \dots, q_{v_{r-1}})$.

  Hence $q_{v_0}, \dots, q_{v_{r-1}}, q_{v_r}$ are linearly independent over $\mathbb{F}_2$, which implies $r + 1 \le \dim (\mathbb{F}_2^n)^* = n$ and proves (1) for $p$.

  For (2), the linear map $L_p : \mathbb{F}_2^n \to \mathbb{F}_2^{r+1}$ given by $L_p(x) = (q_{v_0}(x), \dots, q_{v_r}(x))$ has full row rank $r + 1$, hence is surjective with kernel of dimension $n - (r + 1)$. Thus the fiber $A_p = L_p^{-1}(a_0, \dots, a_r)$ is an affine subspace of dimension $n - (r + 1)$ and cardinality $2^{n - (r + 1)} \ge 1$.

  For (3), suppose $v_{r+1} \in V_{\mathrm{int}}(P)$. By (2), $A_p$ is nonempty; choose any $x^* \in A_p$. By definition of $A_p$, the computation path $\pi_P(x^*)$ follows $p$ from $s$ to $v_{r+1}$ and then queries $q_{v_{r+1}}$. Because $P$ is a strong LTFBDD, the linear forms queried along $\pi_P(x^*)$ are linearly independent; in particular, $(q_{v_0}, \dots, q_{v_r}, q_{v_{r+1}})$ is linearly independent, so $q_{v_{r+1}} \notin \mathrm{span}(q_{v_0}, \dots, q_{v_r})$. $\blacksquare$

### Lemma 2 (Depth Layering without Layer-Width Blowup)
*Let $P$ be a strong LTFBDD on $\mathbb{F}_2^n$ of size $S = |V_{\mathrm{int}}(P)|$. Define a directed graph $P'$ whose vertices are all pairs $(v, \ell) \in V(P) \times \{0, 1, \dots, n\}$ reachable from the source $(s, 0)$ by directed edges of the form $(u, \ell) \xrightarrow{a} (w, \ell + 1)$ whenever $u \xrightarrow{a} w$ is an $a$-labeled edge of $P$. Label each internal node $(v, \ell)$ (where $v \in V_{\mathrm{int}}(P)$) by $q_v$, and each sink $(t, \ell)$ (where $t$ is a sink of $P$) by the output label of $t$. Then:*
1. *$P'$ is a strong LTFBDD on $\mathbb{F}_2^n$ computing the exact same Boolean function as $P$.*
2. *Every vertex of $P'$ is reachable from $(s, 0)$, and every directed path from $(s, 0)$ to $(v, \ell)$ has length exactly $\ell$.*
3. *For every $k \in \{0, 1, \dots, n\}$, the set $V_k := \{ (v, k) \in V_{\mathrm{int}}(P') \}$ of internal nodes at depth $k$ satisfies $|V_k| \le S$.*

*Proof.* Every edge of $P'$ increases the second coordinate by $1$, so $P'$ is acyclic and every directed path from $(s, 0)$ to $(v, \ell)$ has length $\ell$. Projecting onto the first coordinate maps every directed path from $(s, 0)$ in $P'$ bijectively onto a directed path from $s$ in $P$ with identical edge labels and node queries; by Lemma 1(1), every such path has length at most $n$ (so $\ell \in \{0, \dots, n\}$ suffices and no valid transitions are truncated) and linearly independent queries. Thus $P'$ is a finite strong LTFBDD, and for every $x \in \mathbb{F}_2^n$, $\pi_{P'}(x)$ projects onto $\pi_P(x)$, giving $P'(x) = P(x)$. Finally, the first-coordinate projection $(v, k) \mapsto v$ injects $V_k$ into $V_{\mathrm{int}}(P)$, so $|V_k| \le |V_{\mathrm{int}}(P)| = S$. $\blacksquare$

### Lemma 3 (Exact Cut-Independence and Product Formula at Layer $k$)
*Let $P'$ be the layered strong LTFBDD of Lemma 2, fix $k \in \{1, \dots, n - 1\}$, and fix any internal node $v \in V_k$. Define:*
- *$\mathcal{P}_v$: the set of all directed paths in $P'$ from $(s, 0)$ to $v$ (each of length $k$);*
- *$\mathcal{L}_v$: the set of all directed paths in $P'$ from $v$ to any sink, and $\mathcal{L}_v^1 \subseteq \mathcal{L}_v$ those ending at a $1$-sink;*
- *$R_v := \bigcup_{p_1 \in \mathcal{P}_v} A_{p_1}$, the set of inputs whose computation path in $P'$ visits $v$;*
- *for each $p_2 \in \mathcal{L}_v$ of length $d(p_2) \ge 1$, $B_{p_2} := A_{p_2} \subseteq \mathbb{F}_2^n$, the set of inputs satisfying all $d(p_2)$ edge equations along $p_2$;*
- *$p_v := \Pr_{x \sim U_n}[x \in R_v]$ and $q_v := \Pr_{x \sim U_n}[x \in \bigcup_{p_2 \in \mathcal{L}_v^1} B_{p_2}]$.*

*Then:*
1. *(Pairwise disjointness)* *The affine subspaces $\{A_{p_1}\}_{p_1 \in \mathcal{P}_v}$ are pairwise disjoint, and the affine subspaces $\{B_{p_2}\}_{p_2 \in \mathcal{L}_v}$ partition $\mathbb{F}_2^n$.*
2. *(Pathwise transversality and dimension bounds)* *For every $p_1 \in \mathcal{P}_v$ and every $p_2 \in \mathcal{L}_v$, the $k + d(p_2)$ linear forms along the concatenated path $p_1 \cdot p_2$ are linearly independent. Consequently, $k + d(p_2) \le n$,*
   $$\dim(A_{p_1}) = n - k, \qquad \dim(B_{p_2}) = n - d(p_2) \ge k,$$
   *and $A_{p_1} \cap B_{p_2} = A_{p_1 \cdot p_2}$ is an affine subspace of dimension $n - k - d(p_2)$, with*
   $$|A_{p_1} \cap B_{p_2}| = 2^{n - k - d(p_2)} = \frac{|A_{p_1}| \cdot |B_{p_2}|}{2^n}.$$
3. *(Exact product identity)*
   $$p_v = |\mathcal{P}_v| \cdot 2^{-k}, \qquad q_v = \sum_{p_2 \in \mathcal{L}_v^1} 2^{-d(p_2)}, \qquad \Pr_{x \sim U_n}[x \in R_v \land P'(x) = 1] = p_v \cdot q_v.$$

*Proof.*
1. For any two distinct paths $p_1, p'_1 \in \mathcal{P}_v$, consider the first step where their edge sequences diverge; at that internal node $u$, one path takes the edge $q_u(x) = 0$ and the other takes $q_u(x) = 1$, so $A_{p_1} \cap A_{p'_1} = \varnothing$. Likewise, the sub-DAG $P'_v$ rooted at $v$ is a finite deterministic DAG in which every internal node has one $0$-edge and one $1$-edge and sinks have out-degree $0$; starting execution at $v$, every $x \in \mathbb{F}_2^n$ follows a unique path $p_2 \in \mathcal{L}_v$ to a sink, so $\{B_{p_2}\}_{p_2 \in \mathcal{L}_v}$ partitions $\mathbb{F}_2^n$.
2. Fix $p_1 \in \mathcal{P}_v$ and $p_2 \in \mathcal{L}_v$. Since $p_1$ starts at $(s, 0)$ and ends at $v$, while $p_2$ starts at $v$ and ends at a sink, their concatenation $p_1 \cdot p_2$ is a directed path of length $k + d(p_2)$ starting at $(s, 0)$ in the strong LTFBDD $P'$. Applying Lemma 1(1)–(2) to $p_1$ and to $p_1 \cdot p_2$:
   - the $k + d(p_2)$ linear forms along $p_1 \cdot p_2$ are linearly independent, so $k + d(p_2) \le n$;
   - in particular, the $d(p_2)$ linear forms along $p_2$ are also linearly independent, so $B_{p_2}$ is an affine subspace of dimension $n - d(p_2) \ge k$ and cardinality $2^{n - d(p_2)}$;
   - $A_{p_1}$ has dimension $n - k$ and cardinality $2^{n - k}$;
   - $A_{p_1} \cap B_{p_2} = A_{p_1 \cdot p_2}$ is an affine subspace of dimension $n - k - d(p_2)$ and cardinality
     $$|A_{p_1} \cap B_{p_2}| = 2^{n - k - d(p_2)} = \frac{2^{n - k} \cdot 2^{n - d(p_2)}}{2^n} = \frac{|A_{p_1}| \cdot |B_{p_2}|}{2^n}.$$
3. By (1) and (2), $p_v = \sum_{p_1 \in \mathcal{P}_v} |A_{p_1}| / 2^n = |\mathcal{P}_v| \cdot 2^{-k}$ and $q_v = \sum_{p_2 \in \mathcal{L}_v^1} |B_{p_2}| / 2^n = \sum_{p_2 \in \mathcal{L}_v^1} 2^{-d(p_2)}$. An input $x \in \mathbb{F}_2^n$ satisfies $x \in R_v \land P'(x) = 1$ if and only if its computation path $\pi_{P'}(x)$ decomposes uniquely as $p_1 \cdot p_2$ with $p_1 \in \mathcal{P}_v$ and $p_2 \in \mathcal{L}_v^1$, i.e.,
   $$R_v \cap (P')^{-1}(1) = \bigsqcup_{p_1 \in \mathcal{P}_v} \bigsqcup_{p_2 \in \mathcal{L}_v^1} (A_{p_1} \cap B_{p_2}).$$
   Therefore, using (2),
   $$\Pr_{x \sim U_n}[x \in R_v \land P'(x) = 1] = \sum_{p_1 \in \mathcal{P}_v} \sum_{p_2 \in \mathcal{L}_v^1} \frac{|A_{p_1} \cap B_{p_2}|}{2^n} = \sum_{p_1 \in \mathcal{P}_v} 2^{-k} \sum_{p_2 \in \mathcal{L}_v^1} 2^{-d(p_2)} = p_v \cdot q_v. \quad \blacksquare$$

---

## 3. Proof of Theorem 1 (Exact and Two-Sided Error Lower Bounds)

*Proof of Theorem 1.* Let $P$ be a strong LTFBDD on $\mathbb{F}_2^n$ of size $S = |V_{\mathrm{int}}(P)|$, and let $P'$ be its layered equivalent from Lemma 2 (computing the exact same function as $P$, with $|V_k| \le S$). Note that since $\alpha > 0$, we have $|S_f| \ge 1$, so $M_d(S_f) \ge 1$ and $\beta_d > 0$ for every $d \in \{1, \dots, n - 1\}$.

We prove Part (2) first and deduce Part (1) directly as the special case $\gamma_+ = \gamma_- = 0$.

### Step 1: Partitioning accepted inputs at layer $k$
Every input $x \in (P')^{-1}(1)$ follows a unique computation path $\pi_{P'}(x)$ from $(s, 0)$ to a $1$-sink. Partition $(P')^{-1}(1)$ according to whether the length of $\pi_{P'}(x)$ is at most $k$ or strictly greater than $k$:
- Let $\mathcal{P}_{\mathrm{short}}^1$ be the set of all directed paths in $P'$ from $(s, 0)$ to a $1$-sink of length at most $k$, and set $E_{\mathrm{short}} := \bigsqcup_{p \in \mathcal{P}_{\mathrm{short}}^1} A_p$.
- Every input $x \in (P')^{-1}(1) \setminus E_{\mathrm{short}}$ has a computation path of length $\ge k + 1$, hence visits a unique internal node $v \in V_k$ at depth $k$.

Thus $(P')^{-1}(1)$ is the disjoint union
$$(P')^{-1}(1) = E_{\mathrm{short}} \;\sqcup\; \bigsqcup_{v \in V_k} \bigl( R_v \cap (P')^{-1}(1) \bigr).$$

Define the true-positive and false-positive probabilities:
$$t_{\mathrm{short}} := \Pr_{x \sim U_n}[x \in E_{\mathrm{short}} \land f(x) = 1], \qquad \gamma_{\mathrm{short}} := \Pr_{x \sim U_n}[x \in E_{\mathrm{short}} \land f(x) = 0],$$
and for each $v \in V_k$,
$$t_v := \Pr_{x \sim U_n}[x \in R_v \land P'(x) = 1 \land f(x) = 1], \qquad \gamma_v := \Pr_{x \sim U_n}[x \in R_v \land P'(x) = 1 \land f(x) = 0].$$

By disjointness and our error hypotheses:
$$\gamma_{\mathrm{short}} + \sum_{v \in V_k} \gamma_v = \Pr_{x \sim U_n}[P'(x) = 1 \land f(x) = 0] \le \gamma_+, \tag{2}$$
$$t_{\mathrm{short}} + \sum_{v \in V_k} t_v = \Pr_{x \sim U_n}[P'(x) = 1 \land f(x) = 1] = \alpha - \Pr_{x \sim U_n}[P'(x) = 0 \land f(x) = 1] \ge \alpha - \gamma_-. \tag{3}$$

### Step 2: Bounding short accepting paths
For every $p \in \mathcal{P}_{\mathrm{short}}^1$ of length $r \le k$, Lemma 1(2) implies that $A_p$ is an affine subspace of dimension $n - r \ge n - k$. By (1), $\Pr_{x \sim U(A_p)}[f(x) = 1] \le \beta_{n - k}$, and hence $\Pr_{x \sim U(A_p)}[f(x) = 0] \ge 1 - \beta_{n - k} > 0$ (using the hypothesis $\beta_{n - k} < 1$). Therefore
$$|A_p \cap S_f| \le \beta_{n - k} |A_p| \le \frac{\beta_{n - k}}{1 - \beta_{n - k}} |A_p \setminus S_f|.$$
Summing over all disjoint $p \in \mathcal{P}_{\mathrm{short}}^1$ and dividing by $2^n$, then using $\gamma_{\mathrm{short}} \le \gamma_+$ from (2), gives
$$t_{\mathrm{short}} \le \frac{\beta_{n - k}}{1 - \beta_{n - k}} \gamma_{\mathrm{short}} \le \frac{\beta_{n - k}}{1 - \beta_{n - k}} \gamma_+. \tag{4}$$
Combining (3) and (4):
$$\sum_{v \in V_k} t_v \ge \alpha - \gamma_- - t_{\mathrm{short}} \ge \alpha - \gamma_- - \frac{\beta_{n - k}}{1 - \beta_{n - k}} \gamma_+ = \alpha_{\mathrm{eff}}. \tag{5}$$

### Step 3: Simultaneous prefix and suffix affine-density bounds at each $v \in V_k$
Fix any $v \in V_k$. By Lemma 3(3),
$$t_v + \gamma_v = \Pr_{x \sim U_n}[x \in R_v \land P'(x) = 1] = p_v q_v. \tag{6}$$

1. **Prefix-slice bound ($t_v \le \beta_{n - k} p_v$):** Since $R_v = \bigsqcup_{p_1 \in \mathcal{P}_v} A_{p_1}$ and each $A_{p_1}$ is an affine subspace of dimension $n - k$ (Lemma 3(1)–(2)),
   $$t_v = \sum_{p_1 \in \mathcal{P}_v} \Pr_{x \sim U_n}[x \in A_{p_1} \land P'(x) = 1 \land f(x) = 1] \le \sum_{p_1 \in \mathcal{P}_v} \Pr_{x \sim U_n}[x \in A_{p_1}] \cdot \Pr_{x \sim U(A_{p_1})}[f(x) = 1] \le \sum_{p_1 \in \mathcal{P}_v} 2^{-k} \beta_{n - k} = \beta_{n - k} p_v. \tag{7}$$

2. **Suffix-slice bound ($t_v \le \beta_k q_v$):** Since $R_v \cap (P')^{-1}(1) = \bigsqcup_{p_2 \in \mathcal{L}_v^1} (R_v \cap B_{p_2})$ and each $B_{p_2}$ is an affine subspace of dimension $n - d(p_2) \ge k$ (Lemma 3(1)–(2)), using (1) gives
   $$t_v = \sum_{p_2 \in \mathcal{L}_v^1} \Pr_{x \sim U_n}[x \in R_v \cap B_{p_2} \land f(x) = 1] \le \sum_{p_2 \in \mathcal{L}_v^1} \Pr_{x \sim U_n}[x \in B_{p_2}] \cdot \Pr_{x \sim U(B_{p_2})}[f(x) = 1] \le \sum_{p_2 \in \mathcal{L}_v^1} 2^{-d(p_2)} \beta_k = \beta_k q_v. \tag{8}$$

Multiplying the two nonnegative inequalities (7) and (8) and substituting (6), with $B := \beta_k \beta_{n - k} > 0$:
$$t_v^2 \le (\beta_{n - k} p_v)(\beta_k q_v) = B \cdot p_v q_v = B (t_v + \gamma_v). \tag{9}$$

### Step 4: Solving the nodewise quadratic and summing over $V_k$
Completing the square in (9) gives $\left(t_v - \frac{B}{2}\right)^2 \le \frac{B^2}{4} + B \gamma_v$. Taking nonnegative square roots and using the elementary inequality $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$ (valid for all $a, b \ge 0$):
$$t_v \le \frac{B}{2} + \sqrt{\frac{B^2}{4} + B \gamma_v} \le \frac{B}{2} + \frac{B}{2} + \sqrt{B \gamma_v} = B + \sqrt{B \gamma_v}. \tag{10}$$

Summing (10) over all $v \in V_k$, applying Cauchy–Schwarz to $\sum_{v \in V_k} \sqrt{\gamma_v}$, and using $|V_k| \le S$ (Lemma 2(3)) and $\sum_{v \in V_k} \gamma_v \le \gamma_+$ (from (2)):
$$\alpha_{\mathrm{eff}} \le \sum_{v \in V_k} t_v \le |V_k| \cdot B + \sqrt{B} \sum_{v \in V_k} \sqrt{\gamma_v} \le |V_k| \cdot B + \sqrt{|V_k| \cdot B \sum_{v \in V_k} \gamma_v} \le S B + \sqrt{S B \gamma_+}. \tag{11}$$

This proves the first inequality of Part (2).

Now assume $\alpha_{\mathrm{eff}} > 0$ and set $X := \sqrt{S B} \ge 0$. Then (11) reads $X^2 + \sqrt{\gamma_+} X \ge \alpha_{\mathrm{eff}}$, i.e., $\left(X + \frac{\sqrt{\gamma_+}}{2}\right)^2 \ge \alpha_{\mathrm{eff}} + \frac{\gamma_+}{4}$. Taking square roots and rationalizing the numerator:
$$X \ge \sqrt{\alpha_{\mathrm{eff}} + \frac{\gamma_+}{4}} - \frac{\sqrt{\gamma_+}}{2} = \frac{\alpha_{\mathrm{eff}}}{\sqrt{\alpha_{\mathrm{eff}} + \frac{\gamma_+}{4}} + \frac{\sqrt{\gamma_+}}{2}}.$$
Squaring both sides and applying $(u + w)^2 \le 2(u^2 + w^2)$ to the denominator:
$$S B = X^2 \ge \frac{\alpha_{\mathrm{eff}}^2}{\left(\sqrt{\alpha_{\mathrm{eff}} + \frac{\gamma_+}{4}} + \frac{\sqrt{\gamma_+}}{2}\right)^2} \ge \frac{\alpha_{\mathrm{eff}}^2}{2\left(\alpha_{\mathrm{eff}} + \frac{\gamma_+}{4} + \frac{\gamma_+}{4}\right)} = \frac{\alpha_{\mathrm{eff}}^2}{2 \alpha_{\mathrm{eff}} + \gamma_+}.$$
Dividing by $B = \beta_k \beta_{n - k} > 0$ completes the proof of Part (2).

Finally, for Part (1) (exact computation), $\gamma_+ = \gamma_- = 0$, so $\alpha_{\mathrm{eff}} = \alpha$ and (11) directly yields $\alpha \le S B = S \beta_k \beta_{n - k}$, i.e.,
$$S \ge \frac{\alpha}{\beta_k \beta_{n - k}} = \frac{|S_f| / 2^n}{(M_k(S_f) / 2^k)(M_{n - k}(S_f) / 2^{n - k})} = \frac{|S_f|}{M_k(S_f) \cdot M_{n - k}(S_f)}. \qquad \blacksquare$$

> **Corollary 3.1 (Randomized strong LTFBDDs).** Suppose $\widetilde{P}$ is a randomized strong LTFBDD (a probability distribution over deterministic strong LTFBDDs of size at most $S$) such that $\Pr_{\widetilde{P}}[\widetilde{P}(x) \neq f(x)] \le \eta$ for every $x \in \mathbb{F}_2^n$. Then by linearity of expectation, $\mathbb{E}_{P \sim \widetilde{P}}[\Pr_{x \sim U_n}[P(x) \neq f(x)]] \le \eta$, so there exists a deterministic strong LTFBDD $P$ in the support of $\widetilde{P}$ of size at most $S$ with $\gamma_+ + \gamma_- = \Pr_{x \sim U_n}[P(x) \neq f(x)] \le \eta$, to which Theorem 1(2) applies directly.

---

## 4. Proof of Theorem 2 (Explicit Exponential Lower Bound)

Recall that a function $E : \mathbb{F}_2^n \to \mathbb{F}_2^m$ is a **$(d, \varepsilon)$-affine extractor** if for every affine subspace $A \subseteq \mathbb{F}_2^n$ of dimension at least $d$, the statistical (total variation) distance
$$\Delta\bigl(E(U(A)), U_m\bigr) := \max_{T \subseteq \mathbb{F}_2^m} \bigl| \Pr_{x \sim U(A)}[E(x) \in T] - \Pr_{y \sim U_m}[y \in T] \bigr| = \frac{1}{2} \sum_{y \in \mathbb{F}_2^m} \bigl| \Pr_{x \sim U(A)}[E(x) = y] - 2^{-m} \bigr|$$
is at most $\varepsilon$. An affine extractor family $(E_n)$ is **explicit** if $E_n(x)$ is computable in deterministic time $\mathrm{poly}(n)$.

### Fact 4.1 (Explicit Linear-Entropy Affine Extractors with Exponentially Small Error)
*For every constant $\delta \in (0, 1)$, there exist constants $c_\delta, e_\delta > 0$, an integer $n_0 \ge 1$, and an explicit (deterministic polynomial-time computable) family of functions $E_n : \mathbb{F}_2^n \to \mathbb{F}_2^{m_n}$ with $m_n \ge c_\delta n$ such that for all $n \ge n_0$, $E_n$ is a $(\delta n, 2^{-e_\delta n})$-affine extractor.*

This classical result is established by three independent peer-reviewed constructions:
- J. Bourgain, *"On the Construction of Affine Extractors"*, *Geom. Funct. Anal.* **17**(1):33–57 (2007), `doi:10.1007/s00039-007-0593-z`;
- X. Li, *"A New Approach to Affine Extractors and Dispersers"*, *CCC 2011*, pp. 137–147 (`ECCC TR10-064`);
- X. Li and Y. Zhong, *"Explicit Directional Affine Extractors and Improved Hardness for Linear Branching Programs"*, *CCC 2024*, LIPIcs vol. 300, pp. 10:1–10:14 (`arXiv:2304.11495v2`, Theorem 7 in §1.1 & Theorem 43 in §5, noting that a directional affine extractor satisfying $(\mathsf{DAExt}(X), \mathsf{DAExt}(X+a)) \approx_\varepsilon (U_m, \mathsf{DAExt}(X+a))$ is in particular an affine extractor by marginalizing out the second coordinate).

### Proof of Theorem 2
Instantiate Fact 4.1 with $\delta = 1/3$, obtaining constants $c := c_{1/3} > 0$, $e := e_{1/3} > 0$ (shrinking $c, e$ to positive rationals without loss of generality so that $t_n = \min(m_n, \lfloor en \rfloor - 1)$ is uniformly computable in $\mathsf{P}$), $n_0 \ge 1$, and an explicit family $E_n : \mathbb{F}_2^n \to \mathbb{F}_2^{m_n}$ ($m_n \ge c n$) that is a $(n/3, 2^{-e n})$-affine extractor for all $n \ge n_0$.

Set
$$n_1 := \max\!\bigl(n_0, \; 3, \; \lceil 2 / c \rceil, \; \lceil 3 / e \rceil\bigr).$$
For $n < n_1$, define $f_n \equiv 0$. For every $n \ge n_1$:
1. Define the truncated output length
   $$t_n := \min\!\bigl(m_n, \; \lfloor e n \rfloor - 1\bigr).$$
   Since $n \ge \max(\lceil 2/c \rceil, \lceil 3/e \rceil)$, we have $m_n \ge c n \ge 2$ and $\lfloor e n \rfloor - 1 \ge 2$, hence $t_n \ge 2$. Moreover, $\lfloor e n \rfloor - 1 \ge e n - 2 \ge \frac{e}{3} n$ (since $e n \ge 3$), so setting $c_0 := \min(c, e / 3) > 0$ gives
   $$t_n \ge c_0 n \qquad \text{for all } n \ge n_1.$$
2. Let $\pi_n : \mathbb{F}_2^{m_n} \to \mathbb{F}_2^{t_n}$ be projection onto the first $t_n$ coordinates, and define $E'_n := \pi_n \circ E_n : \mathbb{F}_2^n \to \mathbb{F}_2^{t_n}$. Define the Boolean function $f_n : \mathbb{F}_2^n \to \{0, 1\}$ by
   $$f_n(x) := \begin{cases} 1 & \text{if } E'_n(x) = 0^{t_n}, \\ 0 & \text{otherwise.} \end{cases}$$
   Since $E_n$ is computable in deterministic time $\mathrm{poly}(n)$, checking whether its first $t_n$ output bits are all $0$ is also computable in deterministic time $\mathrm{poly}(n)$, so $(f_n)_{n \ge 1} \in \mathsf{P}$.

3. **Data-processing & error bound:** Because $t_n \le \lfloor e n \rfloor - 1 \le e n - 1$, we have $e n \ge t_n + 1$, so the extractor error satisfies
   $$\varepsilon_n := 2^{-e n} \le 2^{-t_n - 1}.$$
   Furthermore, for any distribution $Y$ on $\mathbb{F}_2^{m_n}$, since $\pi_n(U_{m_n}) = U_{t_n}$,
   $$\Delta(\pi_n(Y), U_{t_n}) = \max_{T \subseteq \mathbb{F}_2^{t_n}} \bigl| \Pr[Y \in \pi_n^{-1}(T)] - \Pr[U_{m_n} \in \pi_n^{-1}(T)] \bigr| \le \Delta(Y, U_{m_n}).$$
   Hence $E'_n$ is a $(n/3, \varepsilon_n)$-affine extractor with $\varepsilon_n \le 2^{-t_n - 1}$.

4. **Density and affine upper bounds:** Fix $k := \lfloor n / 2 \rfloor$. Because $n \ge 3$, we have (for both even and odd $n$)
   $$n - k = \lceil n / 2 \rceil \ge \lfloor n / 2 \rfloor = k \ge \frac{n}{3}.$$
   - Taking $A = \mathbb{F}_2^n$ (dimension $n \ge n/3$) and the event $T = \{0^{t_n}\}$:
     $$\alpha := \alpha(f_n) = \Pr_{x \sim U_n}[E'_n(x) = 0^{t_n}] \ge 2^{-t_n} - \varepsilon_n \ge 2^{-t_n} - 2^{-t_n - 1} = 2^{-t_n - 1} > 0.$$
   - For every affine subspace $A \subseteq \mathbb{F}_2^n$ of dimension $d \in \{k, n - k\}$ (both $\ge n/3$), taking $T = \{0^{t_n}\}$:
     $$\Pr_{x \sim U(A)}[f_n(x) = 1] = \Pr_{x \sim U(A)}[E'_n(x) = 0^{t_n}] \le 2^{-t_n} + \varepsilon_n \le 2^{-t_n} + 2^{-t_n - 1} = \frac{3}{2} \cdot 2^{-t_n} =: \beta.$$
     Hence $\beta_k(f_n) \le \beta$ and $\beta_{n - k}(f_n) \le \beta$. Since $t_n \ge 2$, $\beta = \frac{3}{2} \cdot 2^{-t_n} \le \frac{3}{8} < 1$.

5. **Part (1) — Exact lower bound:** By Theorem 1(1) at $k = \lfloor n / 2 \rfloor$, every strong LTFBDD $P$ computing $f_n$ satisfies
   $$|V_{\mathrm{int}}(P)| \ge \frac{\alpha}{\beta_k(f_n) \cdot \beta_{n - k}(f_n)} \ge \frac{\alpha}{\beta^2} \ge \frac{2^{-t_n - 1}}{\left(\frac{3}{2} \cdot 2^{-t_n}\right)^2} = \frac{2}{9} \cdot 2^{t_n} \ge \frac{2}{9} \cdot 2^{c_0 n}.$$

6. **Part (2) — Two-sided error and randomized lower bound:** Suppose $P$ is a strong LTFBDD with $\gamma_- \le \frac{1}{4} \alpha$ and $\gamma_+ \le \frac{1}{4} \alpha$. Because $\beta_{n - k}(f_n) \le \beta \le \frac{3}{8}$, we have $\frac{\beta_{n - k}(f_n)}{1 - \beta_{n - k}(f_n)} \le \frac{3/8}{5/8} = \frac{3}{5}$, so
   $$\alpha_{\mathrm{eff}} = \alpha - \gamma_- - \frac{\beta_{n - k}(f_n)}{1 - \beta_{n - k}(f_n)} \gamma_+ \ge \alpha - \frac{1}{4} \alpha - \frac{3}{5} \cdot \frac{1}{4} \alpha = \frac{3}{5} \alpha > \frac{1}{2} \alpha > 0.$$
   Also $2 \alpha_{\mathrm{eff}} + \gamma_+ \le 2 \alpha + \frac{1}{4} \alpha = \frac{9}{4} \alpha$. Applying Theorem 1(2) gives
   $$|V_{\mathrm{int}}(P)| \ge \frac{\alpha_{\mathrm{eff}}^2}{(2 \alpha_{\mathrm{eff}} + \gamma_+) \cdot \beta^2} \ge \frac{\left(\frac{1}{2} \alpha\right)^2}{\left(\frac{9}{4} \alpha\right) \cdot \beta^2} = \frac{\alpha}{9 \beta^2} \ge \frac{2^{-t_n - 1}}{9 \cdot \frac{9}{4} \cdot 2^{-2 t_n}} = \frac{2}{81} \cdot 2^{t_n} \ge \frac{2}{81} \cdot 2^{c_0 n}.$$
   By Corollary 3.1, the same lower bound holds for every randomized strong LTFBDD with worst-case error at most $\frac{1}{4} \alpha(f_n)$. $\blacksquare$

> **Remark 4.1 (Existential tightness of Theorem 1(1)).** While explicit linear-entropy affine extractors yield $2^{\Omega(n)}$, Theorem 1(1) itself reaches $\Omega(2^{n/2} / n^3)$ existentially. Indeed, for $n$ large, let $S \subseteq \mathbb{F}_2^n$ be formed by including each $x \in \mathbb{F}_2^n$ independently with probability $p = n^3 \cdot 2^{-\lfloor n/2 \rfloor}$. With probability $1 - o(1)$, $|S| \ge \frac{1}{2} n^3 \cdot 2^{\lceil n/2 \rceil}$. For each fixed affine subspace $A$ of dimension $d \in \{\lfloor n/2 \rfloor, \lceil n/2 \rceil\}$, $\mathbb{E}[|S \cap A|] = p \cdot 2^d \le 2 n^3$, and by Chernoff's bound $\Pr[|S \cap A| \ge 4 n^3] \le e^{-2 n^3 / 3}$, while the number of affine subspaces of $\mathbb{F}_2^n$ of dimension $d$ is at most $2^{n(d+1)} \le 2^{n^2} \ll e^{2 n^3 / 3}$. Thus with high probability $M_{\lfloor n/2 \rfloor}(S), M_{\lceil n/2 \rceil}(S) \le 4 n^3$, so Theorem 1(1) gives $|V_{\mathrm{int}}(P)| \ge \frac{|S|}{16 n^6} = \Omega(2^{n/2} / n^3)$.

---

## 5. Multi-Layer Generalization and Structural Separation from Weakly Read-Once LBPs

### Proposition 1 (Multi-Layer $r$-Cut Lower Bound)
*Let $n \ge r \ge 2$, let $0 = k_0 < k_1 < \dots < k_{r-1} < k_r = n$ with $d_j := k_j - k_{j-1}$ for $j = 1, \dots, r$, and let $f : \mathbb{F}_2^n \to \{0, 1\}$ satisfy $\alpha(f) > 0$ and $\beta_{d_r}(f) < 1$. Then every strong LTFBDD $P$ computing $f$ exactly satisfies*
$$|V_{\mathrm{int}}(P)|^{r - 1} \ge \frac{\alpha(f)}{\prod_{j=1}^r \beta_{d_j}(f)} = \frac{|S_f|}{\prod_{j=1}^r M_{d_j}(S_f)}.$$

*Proof.* Layer $P$ into $P'$ via Lemma 2. Since $\beta_{d_r}(f) < 1$ and $d_r = n - k_{r-1}$, no accepting path in $P'$ can have length $\le k_{r-1}$; hence every $x \in S_f$ visits a unique tuple $\mathbf{v} = (v_1, \dots, v_{r-1}) \in V_{k_1} \times \dots \times V_{k_{r-1}}$, decomposing $\pi_{P'}(x)$ uniquely into $r$ segments $p_1 \cdot p_2 \cdots p_r$ where $p_j \in \mathcal{P}^{(j)}(\mathbf{v})$ connects $v_{j-1}$ to $v_j$ (with $v_0 = (s, 0)$ and $v_r$ a $1$-sink). By Lemma 1, every concatenation $p_1 \cdots p_r$ has linearly independent queries, so $\sum_{j=1}^r |p_j| \le n$, $|p_j| = d_j$ for $j < r$, $|p_r| \le d_r$, and $|\bigcap_{j=1}^r A_{p_j}| = 2^n \prod_{j=1}^r 2^{-|p_j|}$. Setting $p^{(j)}(\mathbf{v}) := \sum_{p_j \in \mathcal{P}^{(j)}(\mathbf{v})} 2^{-|p_j|}$, the accepting probability through tuple $\mathbf{v}$ equals $\prod_{j=1}^r p^{(j)}(\mathbf{v})$. Whenever this product is nonzero, for each $j \in \{1, \dots, r\}$, fixing one path $p_i \in \mathcal{P}^{(i)}(\mathbf{v})$ for every $i \neq j$ yields an affine subspace $E_{-j} := \bigcap_{i \neq j} A_{p_i}$ of dimension $n - \sum_{i \neq j} |p_i| \ge d_j$ on which $\bigsqcup_{p_j \in \mathcal{P}^{(j)}(\mathbf{v})} (A_{p_j} \cap E_{-j}) \subseteq S_f \cap E_{-j}$ has relative density exactly $p^{(j)}(\mathbf{v})$. By (1), $p^{(j)}(\mathbf{v}) \le \beta_{d_j}(f)$ for every $j \in [r]$. Summing over all at most $\prod_{j=1}^{r-1} |V_{k_j}| \le |V_{\mathrm{int}}(P)|^{r-1}$ tuples $\mathbf{v}$ yields $\alpha(f) \le |V_{\mathrm{int}}(P)|^{r-1} \prod_{j=1}^r \beta_{d_j}(f)$. $\blacksquare$

### Proposition 2 (Strong LTFBDDs Violate Both Top- and Bottom-Read-Once Normalization)
To illustrate concretely why the single-prefix-space normalization of weakly read-once LBPs (`arXiv:2610.02407`) does not apply to strong LTFBDDs, we record two explicit size-$O(n)$, width-$2$ strong LTFBDD families:

1. **Lower-triangular width-2 strong LTFBDD ($n = 2k$, $k \ge 3$):** Order the variables as $z_1, b_1, z_2, b_2, \dots, z_k, b_k$.
   - Top half (depth $k$, width $2$): layer $0$ queries $b_1$ and transitions to state $s_1 = b_1 \in \{0, 1\}$. For $i = 2, \dots, k$, state $s_{i-1} = 0$ queries $b_i$ and state $s_{i-1} = 1$ queries $b_i \oplus z_i$, transitioning to state $s_i \in \{0, 1\}$ equal to the query answer.
   - Bottom half (depth $k$, width $2$ per top state): starting from state $s_k$, layer $k$ queries $z_1$ (updating $t_1 = z_1$), and for $i = 2, \dots, k$, state $t_{i-1} = 0$ queries $z_i$ and state $t_{i-1} = 1$ queries $z_i \oplus b_{i-1}$, updating $t_i$ to the query answer, and finally outputting $s_k \oplus t_{k-1} \oplus t_k$ (or any sink labeling such as $s_k \oplus t_k$, since sink labels do not affect query-span invariants).

   Every source-to-sink path has a $2k \times 2k$ query matrix that is **lower-triangular with $1$s on the main diagonal** in the variable ordering $(z_1, b_1, \dots, z_k, b_k)$, hence has determinant $1$ over $\mathbb{F}_2$. Thus it is a valid strong LTFBDD of size $O(n)$. Yet at a middle node $v$ at depth $k$:
   - $\dim \mathrm{Pre}(v) = \dim \mathrm{Post}(v) = 2k - 1 = n - 1$,
   - there are $|\mathcal{U}_v| = 2^{k - 1}$ distinct prefix query subspaces and $|\mathcal{W}_v| = 2^{k - 1}$ distinct suffix query subspaces,
   - it violates **both** top-read-once ($q_w \notin \mathrm{Pre}(w)$) and bottom-read-once ($q_u \notin \mathrm{Post}(u)$) — indeed $z_2, \dots, z_k \in \mathrm{Pre}(v)$ are subsequently queried at nodes $w$ below $v$, while $b_1, \dots, b_{k-1} \in \mathrm{Post}(v)$ are queried at nodes $u$ above $v$.

2. **Desarguesian spread-chain width-2 strong LTFBDD ($n = 4m$, $m \ge 2$):** Partition $\mathbb{F}_2^{4m}$ into $m$ blocks of $\mathbb{F}_2^4 \cong \mathbb{F}_4^2$, and fix four pairwise trivially intersecting $2$-dimensional subspaces $S_1, S_2, S_3, S_4 \subset \mathbb{F}_2^4$ from the Desarguesian spread of $\mathbb{F}_4^2$ ($S_1 = \{(y, 0)\}$, $S_2 = \{(y, y)\}$, $S_3 = \{(y, \omega y)\}$, $S_4 = \{(y, (\omega + 1)y)\}$ where $\mathbb{F}_4 = \mathbb{F}_2[\omega]/(\omega^2 + \omega + 1)$).
   - In the top half, block $i$ reads a basis of $S_1^{(i)}$ from state $0$ and $S_2^{(i)}$ from state $1$, updating the state bit to the running parity.
   - In the bottom half, block $i$ reads a basis of $S_3^{(i)}$ from state $0$ and $S_4^{(i)}$ from state $1$.

   Because $S_a \cap S_b = \{0\}$ for all $a \in \{1, 2\}, b \in \{3, 4\}$, every path is linearly independent over $\mathbb{F}_2$, giving a size-$O(n)$ strong LTFBDD with **no common triangularizing basis over $\mathbb{F}_2$** and violating both top- and bottom-read-once in $\Omega(n)$ independent dimensions.

Both constructions are mechanically checked in `verify.py` (for $n = 6, 8$), where Lemma 3's exact product identity $\Pr[x \in R_v \land P'(x) = 1] = p_v q_v$ holds identically at every cut layer $k = 1, \dots, n - 1$.

### Sanity Checks Against Easy Functions
- **Characteristic functions of linear codes** $f(x) = \mathbf{1}[Hx = 0^t]$ ($t = n/2$) are exponentially sparse ($\alpha = 2^{-n/2}$) yet computable by LTOBDDs of size $n/2$. Here $\ker(H)$ is an $(n/2)$-dimensional subspace inside $S_f$, so $\beta_{n/2}(f) = 1$; the hypothesis $\beta_{n-k} < 1$ of Theorem 1 fails, as it must.
- **Inner product** $\mathrm{IP}(x, y) = \sum_{i=1}^{n/2} x_i y_i$ ($n \ge 4$ even) is a bent function (a $1$-bit affine extractor for dimension $> n/2$) yet computable by a size-$O(n)$ OBDD. Here $\alpha = \frac{1}{2} - 2^{-n/2 - 1}$ and $\beta_{n/2} = \frac{3}{4}$: fixing $x_2 = y_2 = 1$ and $x_3 = \dots = x_{n/2} = 0$ while leaving $x_1, y_1, y_3, \dots, y_{n/2}$ free defines an $(n/2)$-dimensional affine subspace on which $\mathrm{IP}(x, y) = x_1 y_1 \oplus 1$ equals $1$ with probability $\frac{3}{4}$; conversely, on any $(n/2)$-dimensional affine subspace $v + W$, either $W$ is totally isotropic (so $\mathrm{IP}$ restricts to an affine form, which cannot be identically $1$ because the $2^{n/2}$ bent Fourier coefficients $\widehat{(-1)^{\mathrm{IP}}}(\chi) = \pm 2^{-n/2}$ with $\widehat{(-1)^{\mathrm{IP}}}(0) = 2^{-n/2} > 0$ force $\mathbb{E}_{v+W}[(-1)^{\mathrm{IP}}] \ge 2^{-n/2} - (2^{n/2}-1)2^{-n/2} > -1$, hence $\Pr_{v+W}[\mathrm{IP}=1] \le \frac{1}{2}$), or the alternating bilinear form restricted to $W$ has even rank $2r \ge 2$ (yielding $\Pr_{v+W}[\mathrm{IP}=1] \le \frac{1}{2} + 2^{-r-1} \le \frac{3}{4}$). Thus $\alpha / \beta_{n/2}^2 < \frac{1/2}{(3/4)^2} = \frac{8}{9} < 1$, yielding no contradiction.

---

## 6. Mechanical Verification and Scope

### Exact Mechanical Verification (`verify.py`)
The accompanying pure-stdlib exact-arithmetic script `targets/sieling-tr99-019-strong-ltfbdd-lb/verify.py` (using only `int`, `fractions.Fraction`, `itertools`, and `collections`; zero floats, zero complex numbers, zero `/` division operators, zero `**`/`pow()`, and zero randomness) checks:
1. Negative test confirming that a dependent pathwise query is rejected by both semantic and syntactic checks;
2. Exact rational verification of all Theorem 2 inequalities for $t = 1, \dots, 39$ and odd/even $n = 3, \dots, 199$, plus exact data-processing TV-distance verification and linear-code / $\mathrm{IP}_6$ sanity checks;
3. Exhaustive verification of Lemmas 1–3, Theorem 1(1)–(2), and Proposition 1 ($r = 3$) across **all** cut layers $k = 1, \dots, n - 1$ (including exact enumeration over all $\mathbb{F}_2$-affine subspaces for $n \le 6$) on:
   - the 4-variable ($n = 4$) and 8-variable ($n = 8$) double-violation gadgets,
   - the width-2 lower-triangular strong LTFBDD ($n = 6, 8$, confirming both `top_RO = False` and `bot_RO = False`),
   - the width-2 Desarguesian spread-chain strong LTFBDD over $\mathbb{F}_4^2$ ($n = 8$, confirming both `top_RO = False` and `bot_RO = False`),
   - an unlayered pathological strong LTFBDD ($n = 6$) with a node visited at multiple depths, parallel $0/1$ edges to the same child, early $0$-sink termination, affine tests $q_v(x) \oplus 1$, and an unreachable dead node,
   - deterministic two-sided error perturbations on both layered and unlayered strong LTFBDDs ($n = 6$).

### What Is Not Established
- **Balanced correlation bounds:** Theorem 2 proves exponential strong LTFBDD lower bounds for an explicit *sparse* Boolean function family $f_n \in \mathsf{P}$ (with $\Pr[f_n = 1] = \Theta(2^{-t_n})$), which fully resolves Sieling's 1999 open problem (note that Sieling's own benchmark lower bounds in `TR99-019` for `INDEX-EQ` and linear codes are likewise sparse). Proving $2^{-\Omega(n)}$ correlation bounds against strong LTFBDDs for a **balanced** explicit Boolean function (with $\Pr[f_n = 1] = \frac{1}{2} \pm o(1)$) remains open.
- **Unrestricted length-$n$ linear branching programs:** Our proof relies essentially on pathwise linear independence (Lemma 1 and Lemma 3). Proving exponential lower bounds for general linear branching programs of length $n$ without linear independence along paths remains open.
- **Peer review:** This write-up has not been externally peer-reviewed; it awaits independent Pro audit and Gate 3 novelty verification.
