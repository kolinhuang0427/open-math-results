# $\mathbf{NEXPTIME}$-Hardness of $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ (Refuting the $\mathbf{EXPTIME}$ Conjecture of `arXiv:0806.4130v1`)

## Main Result

**Theorem 1.** *$\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is $\mathbf{NEXPTIME}$-hard, even when restricted to formulas containing **at most one nominal** (and no $@$ operator).*

**Corollary 2.** *Via a corrected spy-point reduction $f_{\mathrm{corr}}$ (Section 4, repairing `MSSW.tex` L1699–1719), $\mathrm{HL}^{@}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is also $\mathbf{NEXPTIME}$-hard (with two nominals). Consequently, assuming $\mathbf{EXPTIME} \neq \mathbf{NEXPTIME}$, neither $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ nor $\mathrm{HL}^{@}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ belongs to $\mathbf{EXPTIME}$, disproving the $\mathbf{EXPTIME}$-completeness conjecture of Section 7 (`MSSW.tex` L1932–1934).*

---

## 1. Preliminaries & Abbreviations

A hybrid model $\mathfrak{M} = (M, R, V)$ over a **transitive frame** $(M, R)$ satisfies $\forall x, y, z \in M\, (x R y \land y R z \implies x R z)$, with $M$ an arbitrary nonempty set (possibly infinite, reflexive, or dense). For each nominal $d \in \mathrm{NOM}$, $V(d)$ is a singleton subset $\{m_d\} \subseteq M$ (our formula below also explicitly asserts $\mathrm{E}(d \land \dots)$, so even under the weaker convention $|V(d)| \le 1$, $V(d)$ is forced to be a unique singleton).

We use the standard abbreviations in $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}$:
- $\mathrm{A}\alpha := \neg\mathrm{E}\neg\alpha$ (universal modality: $\alpha$ holds at every $x \in M$),
- $\Diamond \alpha := \mathrm{U}(\alpha, \top)$ and $\Box \alpha := \neg\Diamond\neg\alpha$ ($\mathfrak{M}, x \models \Box\alpha \iff \forall y \in M\, (x R y \implies \mathfrak{M}, y \models \alpha)$),
- $\Diamond^- \alpha := \mathrm{S}(\alpha, \top)$ and $\Box^- \alpha := \neg\Diamond^-\neg\alpha$ ($\mathfrak{M}, y \models \Box^-\alpha \iff \forall x \in M\, (x R y \implies \mathfrak{M}, x \models \alpha)$).

Note that $\Box\alpha$ and $\Box^-\alpha$ hold universally over $R$-successors / $R$-predecessors on **all** transitive frames (whether reflexive or irreflexive, finite or infinite, discrete or dense).

---

## 2. Reduction from Succinct Graph $3$-Colorability

Let $C$ be a Boolean circuit with $2n$ input bits $(x_0, \dots, x_{n-1}, x'_0, \dots, x'_{n-1})$ (taking $n \ge 1$ and $m \ge 1$ without loss of generality: for $n = 0$, pad by one dummy bit $x_0$ so isolated vertices are preserved without changing 3-colorability for both loopless and self-looped 1-vertex graphs, ensuring $zt_0 \neq zt_n = z_{\mathrm{leaf}}$; for $m = 0$, insert one dummy gate), internal gates $g_1, \dots, g_m$ (say $\neg, \land, \lor$ of fan-in $\le 2$), and output gate $g_m$. It succinctly represents a graph $G_C = (\{0,1\}^n, E_C)$ on $2^n$ vertices, where $(w, w') \in E_C \iff C(w, w') = 1$ (Galperin–Wigderson 1983). Deciding whether $G_C$ admits a proper $3$-coloring $\chi: \{0,1\}^n \to \{0, 1, 2\}$ (such that $\chi(w) \neq \chi(w')$ whenever $C(w, w') = 1$) is $\mathbf{NEXPTIME}$-complete (Papadimitriou–Yannakakis 1986, *Inf. Control* 71(3):181–185).

Given $(n, C)$, we construct in deterministic polynomial time a formula $\varphi_C \in \mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}$ using:
- **One nominal:** $d$,
- **Atomic propositions:**
  - $yt_0, \dots, yt_n$ ($Y$-tree depth markers) and $y_{\mathrm{leaf}}$ ($= yt_n$),
  - $zt_0, \dots, zt_n$ ($Z$-tree depth markers) and $z_{\mathrm{leaf}}$ ($= zt_n$),
  - $b_0, \dots, b_{n-1}$ and $b'_0, \dots, b'_{n-1}$ ($n$-bit vertex addresses),
  - $\mathrm{col}_0, \mathrm{col}_1, \mathrm{col}_2$ and $\mathrm{col}'_0, \mathrm{col}'_1, \mathrm{col}'_2$ ($3$-color one-hot bits),
  - $\mathrm{byp}$ (bypass marker),
  - $g_1, \dots, g_m$ (Tseitin atoms for the gates of $C$).

Define the **role invariants** $\Phi_{\mathrm{role}}$ as the conjunction of:
1. Pairwise mutual exclusion $\mathrm{A}\neg(r \land r')$ for all distinct $r, r' \in \{d, \mathrm{byp}, yt_0, \dots, yt_n, zt_1, \dots, zt_n\}$ and all distinct $r, r' \in \{\mathrm{byp}, yt_0, \dots, yt_n, zt_0, \dots, zt_n\}$ (allowing $d$ and $zt_0$ to coincide, while keeping $d, \mathrm{byp}, y_{\mathrm{leaf}}, z_{\mathrm{leaf}}$ mutually disjoint),
2. $\mathrm{A}(y_{\mathrm{leaf}} \leftrightarrow yt_n) \land \mathrm{A}(z_{\mathrm{leaf}} \leftrightarrow zt_n)$.

Define the **$Y$-tree clauses** $\Phi_Y$:
1. $yt_0$ (evaluated at the root world $m_0$),
2. For each $k = 0, \dots, n - 1$:
   $$\mathrm{A}\!\left(yt_k \to \mathrm{U}(yt_{k+1} \land \neg b_k, \neg\mathrm{byp}) \land \mathrm{U}(yt_{k+1} \land b_k, \neg\mathrm{byp}) \land \bigwedge_{j=0}^{k-1} \mathrm{Lock}^+_{b_j}(yt_{k+1})\right),$$
   where $\mathrm{Lock}^+_\alpha(\gamma) := (\alpha \to \Box(\gamma \to \alpha)) \land (\neg\alpha \to \Box(\gamma \to \neg\alpha))$.
3. At $y_{\mathrm{leaf}}$:
   $$\mathrm{A}\!\left(y_{\mathrm{leaf}} \to \mathrm{ExactOne}(\mathrm{col}_0, \mathrm{col}_1, \mathrm{col}_2) \land \mathrm{U}(d, \neg\mathrm{byp}) \land \neg\mathrm{U}(z_{\mathrm{leaf}}, \neg\mathrm{byp}) \land \bigwedge_{j=0}^{n-1} \mathrm{Lock}^+_{b_j}(\mathrm{byp}) \land \bigwedge_{c=0}^2 \mathrm{Lock}^+_{\mathrm{col}_c}(\mathrm{byp})\right),$$
   where $\mathrm{ExactOne}(p_0, p_1, p_2) := \bigvee_{c=0}^2 (p_c \land \bigwedge_{c'\neq c}\neg p_{c'})$.

Define the **$Z$-tree clauses** $\Phi_Z$ symmetrically rooted at nominal $d$:
1. $\mathrm{E}(d \land zt_0)$,
2. For each $k = 0, \dots, n - 1$:
   $$\mathrm{A}\!\left(zt_k \to \mathrm{U}(zt_{k+1} \land \neg b'_k, \neg\mathrm{byp}) \land \mathrm{U}(zt_{k+1} \land b'_k, \neg\mathrm{byp}) \land \bigwedge_{j=0}^{k-1} \mathrm{Lock}^+_{b'_j}(zt_{k+1})\right),$$
3. At $z_{\mathrm{leaf}}$:
   $$\mathrm{A}\!\left(z_{\mathrm{leaf}} \to \mathrm{ExactOne}(\mathrm{col}'_0, \mathrm{col}'_1, \mathrm{col}'_2) \land \mathrm{S}(d, \neg\mathrm{byp}) \land \bigwedge_{j=0}^{n-1} \mathrm{Lock}^-_{b'_j}(\mathrm{byp}) \land \bigwedge_{c=0}^2 \mathrm{Lock}^-_{\mathrm{col}'_c}(\mathrm{byp})\right),$$
   where $\mathrm{Lock}^-_\alpha(\gamma) := (\alpha \to \Box^-(\gamma \to \alpha)) \land (\neg\alpha \to \Box^-(\gamma \to \neg\alpha))$.

Define the **Tseitin & bypass clauses** $\Phi_{\mathrm{byp}}$:
1. For each gate $g_r = \mathrm{op}_r(\dots)$ of $C$ (with inputs mapped to $b_0, \dots, b_{n-1}, b'_0, \dots, b'_{n-1}$ or earlier gates): $\mathrm{A}(g_r \leftrightarrow \mathrm{op}_r(\dots))$.
2. Letting $\mathrm{SameAddr} := \bigwedge_{j=0}^{n-1}(b_j \leftrightarrow b'_j)$ and $\mathrm{SameCol} := \bigwedge_{c=0}^2(\mathrm{col}_c \leftrightarrow \mathrm{col}'_c)$:
   $$\mathrm{A}\!\left(\mathrm{byp} \to (\mathrm{SameAddr} \to \mathrm{SameCol}) \land (g_m \to \neg\mathrm{SameCol})\right).$$

Finally, set:
$$\varphi_C := \Phi_{\mathrm{role}} \land \Phi_Y \land \Phi_Z \land \Phi_{\mathrm{byp}}.$$

---

## 3. Correctness Proof

### Lemma 1 (Polynomial Size & Time)
$\Phi_{\mathrm{role}}$ has size $O(n^2)$; $\Phi_Y$ and $\Phi_Z$ have size $\sum_{k=0}^{n-1} O(k + 1) + O(n) = O(n^2)$; and $\Phi_{\mathrm{byp}}$ has size $O(n + |C|)$. Hence $|\varphi_C| = O(n^2 + |C|)$ and $\varphi_C$ is computable in deterministic polynomial time (in fact logspace) from $(n, C)$. $\square$

### Lemma 2 (Soundness Over Arbitrary Transitive Frames)
*If $\varphi_C$ is satisfiable in any (possibly infinite, reflexive, or dense) transitive model $\mathfrak{M} = (M, R, V)$ at a state $m_0 \in M$, then $G_C$ is $3$-colorable.*

**Proof.** Assume $\mathfrak{M}, m_0 \models \varphi_C$.
1. **Existence of all $2^n$ $Y$-leaves:** By induction on $k = 0, \dots, n$, we prove that for every $w \in \{0,1\}^k$ there exists $u \in M$ satisfying $yt_k \land \bigwedge_{j=0}^{k-1} b_j^{w_j}$ (where $p^1 := p$, $p^0 := \neg p$).
   - Base $k = 0$: $\mathfrak{M}, m_0 \models yt_0$.
   - Step $k \to k+1$: Given $u \in M$ with $\mathfrak{M}, u \models yt_k \land \bigwedge_{j=0}^{k-1} b_j^{w_j}$, the universal clause in $\Phi_Y$ for $yt_k$ ensures $\mathfrak{M}, u \models \mathrm{U}(yt_{k+1} \land b_k^a, \neg\mathrm{byp})$ for each $a \in \{0, 1\}$. Thus there exist $u_0, u_1 \in M$ with $u R u_a$ and $\mathfrak{M}, u_a \models yt_{k+1} \land b_k^a$. Because $\mathrm{Lock}^+_{b_j}(yt_{k+1})$ holds at $u$ for all $j < k$ and $u R u_a$, we have $\mathfrak{M}, u_a \models b_j^{w_j}$ for all $j < k$ as well.
   Taking $k = n$ yields for every $w \in \{0,1\}^n$ at least one node $y_w \in M$ with $\mathfrak{M}, y_w \models y_{\mathrm{leaf}} \land \bigwedge_{j=0}^{n-1} b_j^{w_j}$.
2. **Existence of all $2^n$ $Z$-leaves:** Since $\mathfrak{M}, m_0 \models \mathrm{E}(d \land zt_0)$, the unique state $m_d \in M$ satisfying nominal $d$ satisfies $zt_0$. By the exact same induction on $k = 0, \dots, n$ using $\Phi_Z$, for every $w' \in \{0,1\}^n$ there exists at least one node $z_{w'} \in M$ with $\mathfrak{M}, z_{w'} \models z_{\mathrm{leaf}} \land \bigwedge_{j=0}^{n-1} {b'_j}^{w'_j}$.
3. **Forced reachability $y_w R z_{w'}$ via nominal $d$:** For every $w \in \{0,1\}^n$, since $\mathfrak{M}, y_w \models y_{\mathrm{leaf}}$, $\Phi_Y$ forces $\mathfrak{M}, y_w \models \mathrm{U}(d, \neg\mathrm{byp})$. Because $m_d$ is the unique state satisfying nominal $d$, we obtain $y_w R m_d$. Symmetrically, for every $w' \in \{0,1\}^n$, $\mathfrak{M}, z_{w'} \models z_{\mathrm{leaf}}$ and $\Phi_Z$ force $\mathfrak{M}, z_{w'} \models \mathrm{S}(d, \neg\mathrm{byp})$, yielding $m_d R z_{w'}$. By **transitivity of $R$**, we conclude:
   $$\forall w, w' \in \{0,1\}^n,\qquad y_w R z_{w'}.$$
4. **Forced bypass witness $s$ for every $(w, w')$:** At $y_w$, $\Phi_Y$ forces $\mathfrak{M}, y_w \models \neg\mathrm{U}(z_{\mathrm{leaf}}, \neg\mathrm{byp})$. Since $y_w R z_{w'}$ and $\mathfrak{M}, z_{w'} \models z_{\mathrm{leaf}}$, the semantics of $\mathrm{U}$ directly gives a state $s \in M$ such that:
   $$y_w R s \quad \land \quad s R z_{w'} \quad \land \quad \mathfrak{M}, s \models \mathrm{byp}.$$
5. **Address & color propagation to $s$:** By $\Phi_Y$, $y_w$ has a unique color $c(y_w) \in \{0, 1, 2\}$ satisfying $\mathrm{col}_{c(y_w)}$. Since $y_w R s$ and $\mathfrak{M}, s \models \mathrm{byp}$, the $\Box$-locks $\mathrm{Lock}^+_{b_j}(\mathrm{byp})$ and $\mathrm{Lock}^+_{\mathrm{col}_c}(\mathrm{byp})$ at $y_w$ force:
   $$\mathfrak{M}, s \models \bigwedge_{j=0}^{n-1} b_j^{w_j} \;\land\; \mathrm{col}_{c(y_w)} \;\land\; \bigwedge_{c \neq c(y_w)} \neg\mathrm{col}_c.$$
   Symmetrically, $z_{w'}$ has a unique color $c'(z_{w'}) \in \{0, 1, 2\}$, and $s R z_{w'}$ with $\mathrm{Lock}^-_{b'_j}(\mathrm{byp})$ and $\mathrm{Lock}^-_{\mathrm{col}'_c}(\mathrm{byp})$ at $z_{w'}$ forces:
   $$\mathfrak{M}, s \models \bigwedge_{j=0}^{n-1} {b'_j}^{w'_j} \;\land\; \mathrm{col}'_{c'(z_{w'})} \;\land\; \bigwedge_{c \neq c'(z_{w'})} \neg\mathrm{col}'_c.$$
6. **Extracting the $3$-coloring:** Fix one witness $z_{w'}$ for each $w' \in \{0,1\}^n$, and define $\chi(w') := c'(z_{w'}) \in \{0, 1, 2\}$.
   - Applying Step 4–5 to $(y_w, z_w)$: at the resulting bypass $s$, $\mathrm{SameAddr}$ holds, so $\Phi_{\mathrm{byp}}$ forces $\mathrm{SameCol}$ at $s$, hence $c(y_w) = c'(z_w) = \chi(w)$.
   - Applying Step 4–5 to any $(y_w, z_{w'})$ with $(w, w') \in E_C$: at the resulting bypass $s$, the global Tseitin clauses force $\mathfrak{M}, s \models g_m$ (because $s$ carries $(w, w')$ on $(b, b')$ and $C(w, w') = 1$). Hence $\Phi_{\mathrm{byp}}$ forces $\neg\mathrm{SameCol}$ at $s$, so $\chi(w) = c(y_w) \neq c'(z_{w'}) = \chi(w')$.

Thus $\chi: \{0,1\}^n \to \{0, 1, 2\}$ is a proper $3$-coloring of $G_C$. $\square$

### Lemma 3 (Completeness)
*If $G_C$ admits a proper $3$-coloring $\chi: \{0,1\}^n \to \{0, 1, 2\}$, then $\varphi_C$ is satisfiable on a finite transitive frame.*

**Proof.** Construct $\mathfrak{M}_C = (M, E^+, V)$ with $|M| = 2(2^{n+1} - 1) + 2^{2n}$ nodes:
- A binary $Y$-tree of nodes $u_{k, w}$ ($0 \le k \le n$, $w \in \{0,1\}^k$) with edges $u_{k, w} \to u_{k+1, w a}$ ($a \in \{0,1\}$); $u_{k, w}$ satisfies $yt_k$, $b_j$ iff $w_j = 1$ (for $j < k$), and for $k = n$ also $y_{\mathrm{leaf}}$ and $\mathrm{col}_{\chi(w)}$.
- A nominal node $m_d$ satisfying $d$ and $zt_0$, with edges $u_{n, w} \to m_d$ for all $w \in \{0,1\}^n$.
- A binary $Z$-tree of nodes $v_{k, w'}$ ($1 \le k \le n$, $w' \in \{0,1\}^k$, identifying $v_{0,\varepsilon} := m_d$) with edges $v_{k, w'} \to v_{k+1, w' a}$ ($a \in \{0,1\}$); $v_{k, w'}$ satisfies $zt_k$, $b'_j$ iff $w'_j = 1$ (for $j < k$), and for $k = n$ also $z_{\mathrm{leaf}}$ and $\mathrm{col}'_{\chi(w')}$.
- For every pair $(w, w') \in \{0,1\}^n \times \{0,1\}^n$, a bypass node $s_{w, w'}$ satisfying $\mathrm{byp}$, $b_j \leftrightarrow w_j$, $b'_j \leftrightarrow w'_j$, $\mathrm{col}_{\chi(w)}$, and $\mathrm{col}'_{\chi(w')}$, with edges $u_{n, w} \to s_{w, w'} \to v_{n, w'}$.
- On every node $u \in M$, all unspecified role/address/color propositions among $\{yt_k, zt_k, y_{\mathrm{leaf}}, z_{\mathrm{leaf}}, \mathrm{byp}, b_j, b'_j, \mathrm{col}_c, \mathrm{col}'_c\}$ are set to $\bot$, and each Tseitin gate atom $g_1, \dots, g_m$ is evaluated bottom-up on $u$'s truth assignment for $(b, b')$.
- Let $R = E^+$ be the transitive closure of these directed edges (a strict DAG, so irreflexive and transitive).

Check every conjunct of $\varphi_C$ at root $u_{0, \varepsilon}$:
- $\Phi_{\mathrm{role}}$ holds by construction (disjoint node classes, $y_{\mathrm{leaf}} \leftrightarrow yt_n$, $z_{\mathrm{leaf}} \leftrightarrow zt_n$, unique nominal node $m_d$).
- In $\Phi_Y$: for every $u_{k, w}$ ($k < n$), its immediate child $u_{k+1, w a}$ has no intermediate states in $I(u_{k,w}, u_{k+1,wa}) = \emptyset$, so $\mathrm{U}(yt_{k+1} \land b_k^a, \neg\mathrm{byp})$ holds; every $R$-reachable $yt_{k+1}$ node from $u_{k, w}$ is in its subtree and shares prefix $w$, so $\mathrm{Lock}^+_{b_j}(yt_{k+1})$ holds. At each $u_{n, w}$: $I(u_{n, w}, m_d) = \emptyset$ so $\mathrm{U}(d, \neg\mathrm{byp})$ holds; every $R$-reachable $z_{\mathrm{leaf}}$ is $v_{n, w'}$ for some $w'$ and has $s_{w, w'}$ between $u_{n, w}$ and $v_{n, w'}$ satisfying $\mathrm{byp}$, so $\neg\mathrm{U}(z_{\mathrm{leaf}}, \neg\mathrm{byp})$ holds; and the only $R$-reachable $\mathrm{byp}$ nodes from $u_{n, w}$ are $\{s_{w, w'} : w' \in \{0,1\}^n\}$, all matching $(w, \chi(w))$, so $\mathrm{Lock}^+_{b_j}(\mathrm{byp})$ and $\mathrm{Lock}^+_{\mathrm{col}_c}(\mathrm{byp})$ hold.
- In $\Phi_Z$: $m_d$ satisfies $d \land zt_0$; $Z$-tree propagation holds symmetrically; for each $v_{n, w'}$, $I(m_d, v_{n, w'}) = \{v_{1, w'|_{1}}, \dots, v_{n-1, w'|_{n-1}}\}$ contains no $\mathrm{byp}$ node, so $\mathrm{S}(d, \neg\mathrm{byp})$ holds; and the only $\mathrm{byp}$ nodes preceding $v_{n, w'}$ are $\{s_{w, w'} : w \in \{0,1\}^n\}$, all matching $(w', \chi(w'))$, so $\mathrm{Lock}^-_{b'_j}(\mathrm{byp})$ and $\mathrm{Lock}^-_{\mathrm{col}'_c}(\mathrm{byp})$ hold.
- In $\Phi_{\mathrm{byp}}$: Tseitin gate clauses hold everywhere (and can be evaluated directly on every node's $(b, b')$ truth values); at every $s_{w, w'}$, $\mathrm{SameAddr}$ implies $w = w'$ hence $\chi(w) = \chi(w')$ ($\mathrm{SameCol}$), while $g_m$ implies $(w, w') \in E_C$ hence $\chi(w) \neq \chi(w')$ ($\neg\mathrm{SameCol}$).

Hence $\mathfrak{M}_C, u_{0, \varepsilon} \models \varphi_C$. $\square$

---

## 4. Proof of Theorem 1, Corrected Spy-Point Reduction (Corollary 2), and `theo:US_ub` Erratum

### Proof of Theorem 1
By Lemmas 1–3, the map $(n, C) \mapsto \varphi_C$ is a polynomial-time reduction from Succinct Graph $3$-Colorability ($\mathbf{NEXPTIME}$-complete) to $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ using only a single nominal $d$. Hence $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is $\mathbf{NEXPTIME}$-hard.

### Proof of Corollary 2 (Corrected Spy-Point Reduction $f_{\mathrm{corr}}$)
Given $\varphi \in \mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}$ with nominal set $\mathrm{NOM}(\varphi)$, choose a fresh nominal $i \notin \mathrm{NOM}(\varphi)$ and define in polynomial time:
$$f_{\mathrm{corr}}(\varphi) := i \land \neg\Diamond i \land \bigwedge_{j \in \mathrm{NOM}(\varphi)} \Diamond j \land \Diamond \varphi^\dagger,$$
where $(\cdot)^\dagger$ preserves atoms, nominals, and boolean connectives, sets $(\mathrm{U}(\alpha, \beta))^\dagger := \mathrm{U}(\alpha^\dagger, \beta^\dagger)$, and translates:
$$(\mathrm{E}\alpha)^\dagger := @_{i} \Diamond \alpha^\dagger, \qquad (\mathrm{S}(\alpha, \beta))^\dagger := \mathrm{S}\big(\mathrm{S}(i, \top) \land \alpha^\dagger,\; \beta^\dagger\big).$$
- **($\Rightarrow$) Completeness:** If $\mathfrak{M} = (M, R, V)$ is a transitive model with $\mathfrak{M}, m_0 \models \varphi$, adjoin one fresh state $s \notin M$ with $V'(i) = \{s\}$, $V'(p) = V(p)$ for all $p \in \mathrm{PROP} \cup \mathrm{NOM}(\varphi)$, and $R' := R \cup (\{s\} \times M)$. Then $R'$ is transitive with $(s, s) \notin R'$ and $R'(s) = M$. Since $s$ has no $R'$-predecessors, $\mathfrak{M}', n \models \mathrm{S}(i, \top) \iff n \in M$, and for $n, m \in M$ every intermediate state $z$ with $n R' z R' m$ satisfies $s R' n R' z \implies z \in M$. Induction on subformulas $\psi$ shows $\mathfrak{M}, m \models \psi \iff \mathfrak{M}', m \models \psi^\dagger$ for all $m \in M$. Thus $\mathfrak{M}', s \models f_{\mathrm{corr}}(\varphi)$.
- **($\Leftarrow$) Soundness:** Conversely, if $\mathfrak{M}' = (M', R', V')$ is a transitive model with $\mathfrak{M}', s \models f_{\mathrm{corr}}(\varphi)$, then $V'(i) = \{s\}$, $s \not R' s$ (from $\neg\Diamond i$), and $M := \{m \in M' : s R' m\}$ is nonempty (from $\Diamond\varphi^\dagger$, with $\mathfrak{M}', m_0 \models \varphi^\dagger$ for some $m_0 \in M$) and contains $V'(j)$ for every $j \in \mathrm{NOM}(\varphi)$ (from $\bigwedge_j \Diamond j$). Restricting gives a valid transitive model $\mathfrak{M} := (M, R' \cap (M \times M), V'|_M)$. By transitivity of $R'$, $M = R'(s)$ is upward-closed ($m \in M \land m R' w \implies w \in M$) and convex ($n, m \in M \land n R' z R' m \implies z \in M$). Moreover, for any $m \in M$ and $n \in M'$, we have $n R' m \land \mathfrak{M}', n \models \mathrm{S}(i, \top) \iff n \in M \land n R' m$. Structural induction gives $\mathfrak{M}, m \models \psi \iff \mathfrak{M}', m \models \psi^\dagger$ for all $m \in M$; hence $\mathfrak{M}, m_0 \models \varphi$.

Applying $f_{\mathrm{corr}}$ to $\varphi_C$ introduces a second nominal $i$, so $\mathrm{HL}^{@}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ is $\mathbf{NEXPTIME}$-hard with $2$ nominals. Under $\mathbf{EXPTIME} \neq \mathbf{NEXPTIME}$, neither problem is in $\mathbf{EXPTIME}$, refuting `MSSW.tex` L1932–1934.

### Remark (Erratum to `MSSW.tex` Theorem `theo:US_ub` and L1722–1736)
In `MSSW.tex` (`theo:US_ub`, L1677–1736), the authors claimed a $\mathbf{2EXPTIME}$ upper bound for $\mathrm{HL}^{\mathrm{E}}_{\mathrm{U},\mathrm{S}}\text{-trans-SAT}$ and an $\mathbf{EXPTIME}$ upper bound when the number of nominals is bounded (`L1729–1731`), which would contradict Theorem 1 ($1$ nominal $\implies \mathbf{NEXPTIME}$-hard) unless $\mathbf{EXPTIME} = \mathbf{NEXPTIME}$. Both parts of `theo:US_ub` in `MSSW.tex` are defective:
1. **Invalid $\mu\mathrm{LGF}$ guards (`L1680–1691`):** `MSSW.tex` defines $x R^+ y \equiv [\mathrm{LFP}\, W(x, y).\, (x R y \lor \exists z\,(z R y \land x W z))]xy$, which uses the fixed-point variable $W$ inside a loose guard (`z R y \land x W z`), and then uses derived fixed-point relations $x R^+ y$ and $x R^+ z \land z R^+ y$ as loose guards (`L1680–1682`). Grädel and Walukiewicz (*LICS 1999*, §2) forbid fixed-point predicates and derived fixed-point formulas from acting as guards in $\mu\mathrm{GF}$ / $\mu\mathrm{LGF}$. Hence `MSSW.tex` does not establish a valid $\mu\mathrm{LGF}$ reduction or $\mathbf{EXPTIME}/\mathbf{2EXPTIME}$ upper bound.
2. **Broken spy-point reduction (`L1699–1719`):** Leaving $\mathrm{S}(\alpha, \beta)$ unguarded in $f(\varphi) := i \land \neg\Diamond i \land \Diamond\varphi^t$ breaks both directions: $\varphi_1 = \neg\mathrm{S}(\top, \top)$ is satisfiable on a $1$-state irreflexive frame while $f(\varphi_1)$ is unsatisfiable, and $\varphi_2 = \mathrm{S}(p, \top) \land \mathrm{A}\neg p$ is unsatisfiable while $f(\varphi_2)$ is satisfiable on $s \to m \leftarrow w$ ($V(i)=\{s\}, V(p)=\{w\}$). Our $f_{\mathrm{corr}}$ repairs this defect cleanly. $\blacksquare$
