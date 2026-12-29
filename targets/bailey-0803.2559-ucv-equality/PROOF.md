# Proof: Satisfiability of $\mathrm{UCV}$ with Equality ($\mathrm{UCV}^{=}$) Is Decidable

**Target:** `targets/bailey-0803.2559-ucv-equality/` — James Bailey, Guozhu Dong, and Anthony Widjaja To, *"Logical Queries over Views: Decidability and Expressiveness"*, `arXiv:0803.2559v1` (`2008-03-17`; *ACM TOCL* 11(2), Article 9, 2010, `doi:10.1145/1656242.1656243`), §8 (ll. 2455–2463).

---

## Theorem

Let $\sigma$ be a finite relational vocabulary (no constant symbols), let $\mathcal{V} = \{V_1, \dots, V_n\}$ be a finite set of equality-free unary conjunctive views over $\sigma$, and let $\Phi$ be a sentence of $\mathrm{UCV}^{=}(\sigma, \mathcal{V})$ (first-order logic with equality $=$ over the unary predicates $V_1, \dots, V_n$).

Then:
1. **$\Phi$ is satisfiable iff $\Phi$ is finitely satisfiable** (finite model property).
2. **Both unrestricted and finite satisfiability of $\mathrm{UCV}^{=}$ are decidable**, via a computable reduction to finitely many instances of equality-free $\mathrm{UCV}$ satisfiability (decidable by Theorem 4.1 of `arXiv:0803.2559v1`, ll. 680–687).

*(As in `arXiv:0803.2559v1` ll. 326–329, satisfiability of formulas with free variables reduces to sentences by existential closure. If $\sigma$ also contains constant symbols $d_1, \dots, d_c$, they are simply placed into the fixed finite set $F$ in Step 3 below.)*

---

## Proof

Write $\mathcal{T} := \mathcal{P}(\{1, \dots, n\})$ for the set of all $2^n$ *view types*. For any $\sigma$-structure $\mathbf{D}$ (with non-empty universe $D$) and any element $a \in D$, define
$$\mathrm{type}_{\mathbf{D}}(a) := \{i \in \{1, \dots, n\} \mid \mathbf{D} \models V_i(a)\} \in \mathcal{T},$$
and for each $S \in \mathcal{T}$, write
$$c_S(\mathbf{D}) := |\{a \in D \mid \mathrm{type}_{\mathbf{D}}(a) = S\}| \in \mathbb{N} \cup \{\infty\}.$$
For any $S \in \mathcal{T}$, define the $\mathrm{UCV}$ formula
$$\tau_S(x) := \bigwedge_{i\in S} V_i(x) \wedge \bigwedge_{i\notin S} \neg V_i(x)$$
(empty conjunction means $\top$, e.g. $V_1(x) \vee \neg V_1(x)$; if $\mathcal{V} = \varnothing$, $\Phi$ is a pure equality sentence over non-empty domains, trivially decidable by checking finite structures of size $1, \dots, \max(1, \mathrm{qr}(\Phi))$).

Assume $\mathcal{V} \neq \varnothing$ and let $q := \max(1, \mathrm{qr}(\Phi))$ be the quantifier rank of $\Phi$ (with $\mathrm{qr}(\text{atom}) = 0$, $\mathrm{qr}(\neg\phi) = \mathrm{qr}(\phi)$, $\mathrm{qr}(\phi\wedge\psi) = \max(\mathrm{qr}(\phi), \mathrm{qr}(\psi))$, $\mathrm{qr}(\exists x\,\phi) = 1 + \mathrm{qr}(\phi)$).

---

### Step 1: Reduction to Cardinality Profiles

A *profile* is a function $\pi : \mathcal{T} \to \{0, 1, \dots, q\}$ that is not identically zero. For a profile $\pi$, partition $\mathcal{T}$ into:
$$\mathcal{Z}_\pi := \{S \in \mathcal{T} \mid \pi(S) = 0\}, \qquad \mathcal{F}_\pi := \{S \in \mathcal{T} \mid 1 \le \pi(S) < q\}, \qquad \mathcal{I}_\pi := \{S \in \mathcal{T} \mid \pi(S) = q\}.$$
Say that a $\sigma$-structure $\mathbf{D}$ *realizes* $\pi$ if:
- $c_S(\mathbf{D}) = 0$ for all $S \in \mathcal{Z}_\pi$,
- $c_S(\mathbf{D}) = \pi(S)$ for all $S \in \mathcal{F}_\pi$, and
- $c_S(\mathbf{D}) \ge q$ for all $S \in \mathcal{I}_\pi$.

#### Lemma 1 (Monadic $\mathrm{FO}^{=}$ Profile Characterization)
A $\sigma$-structure $\mathbf{D}$ satisfies $\Phi$ iff its unique profile $\pi_{\mathbf{D}}$ (defined by $\pi_{\mathbf{D}}(S) := \min(q, c_S(\mathbf{D}))$) belongs to the computable set $\Pi(\Phi)$ of profiles $\pi$ such that $\mathbf{J}_\pi \models \Phi$, where $\mathbf{J}_\pi$ is the finite monadic $\mathcal{V}$-structure with $|\{a \in J_\pi : \mathrm{type}_{\mathbf{J}_\pi}(a) = S\}| = \pi(S)$ for every $S \in \mathcal{T}$.

*Proof.* View $\Phi$ as a sentence of $\mathrm{FO}(\mathcal{V}, =)$ evaluated on the monadic structure $\Lambda(\mathbf{D}) = (D; V_1(\mathbf{D}), \dots, V_n(\mathbf{D}))$, so $\mathbf{D} \models \Phi \iff \Lambda(\mathbf{D}) \models \Phi$. Since $\Lambda(\mathbf{D})$ and $\mathbf{J}_{\pi_{\mathbf{D}}}$ have the exact same truncated type counts $\min(q, c_S)$, Duplicator wins the $q$-round Ehrenfeucht–Fraïssé game between $\Lambda(\mathbf{D})$ and $\mathbf{J}_{\pi_{\mathbf{D}}}$: in round $r \le q$, if Spoiler selects a previously pebbled element $a$, Duplicator responds with its paired pebble; if Spoiler selects a fresh element $a$ of type $S$, since fewer than $q$ pebbles have been placed in prior rounds, either $c_S(\Lambda(\mathbf{D})) = c_S(\mathbf{J}_{\pi_{\mathbf{D}}}) < q$ (so both structures have the same positive number of unpebbled elements of type $S$) or both have at least $q$ elements of type $S$ (so at least one unpebbled element of type $S$ remains). This maintains a partial isomorphism of monadic structures with equality for all $q$ rounds, so $\Lambda(\mathbf{D}) \models \Phi \iff \mathbf{J}_{\pi_{\mathbf{D}}} \models \Phi$. Finally, since there are at most $(q+1)^{2^n} - 1$ profiles and each $\mathbf{J}_\pi$ has size at most $q \cdot 2^n$, the set $\Pi(\Phi)$ is computable by brute-force evaluation. $\square$

Hence $\Phi$ is (finitely) satisfiable iff some profile $\pi \in \Pi(\Phi)$ is (finitely) realizable by a $\sigma$-structure $\mathbf{D}$. Fix one profile $\pi \in \Pi(\Phi)$ and write $\mathcal{Z} = \mathcal{Z}_\pi$, $\mathcal{F} = \mathcal{F}_\pi$, $\mathcal{I} = \mathcal{I}_\pi$.

---

### Step 2: Amalgamation-Retraction Lemma (Eliminating Threshold $q$)

Say that a $\sigma$-structure $\mathbf{D}$ *weakly realizes* $\pi$ if:
- $c_S(\mathbf{D}) = 0$ for all $S \in \mathcal{Z}$,
- $c_S(\mathbf{D}) = \pi(S)$ for all $S \in \mathcal{F}$, and
- $c_S(\mathbf{D}) \ge 1$ for all $S \in \mathcal{I}$.

#### Lemma 2 (Amalgamation-Retraction)
A profile $\pi$ is realizable (resp. finitely realizable) iff $\pi$ is weakly realizable (resp. finitely weakly realizable).

*Proof.* ($\Rightarrow$) Immediate since $q \ge 1$.
($\Leftarrow$) Suppose $\mathbf{D}$ (with universe $D$) weakly realizes $\pi$. Let
$$F := \{a \in D \mid \mathrm{type}_{\mathbf{D}}(a) \in \mathcal{F}\}, \qquad L := D \setminus F = \{a \in D \mid \mathrm{type}_{\mathbf{D}}(a) \in \mathcal{I}\}.$$
If $L = \varnothing$, then $\mathcal{I} = \varnothing$, so $\mathbf{D}$ already realizes $\pi$. Otherwise, define a new $\sigma$-structure $\mathbf{D}^{(q)}$ with universe
$$D^{(q)} := F \sqcup \big(L \times \{1, \dots, q\}\big).$$
Let $\rho : D^{(q)} \to D$ be the retraction $\rho(c) := c$ for $c \in F$ and $\rho(x, j) := x$ for $(x, j) \in L \times \{1, \dots, q\}$. For each $j \in \{1, \dots, q\}$, let $\iota_j : D \to D^{(q)}$ be the section $\iota_j(c) := c$ for $c \in F$ and $\iota_j(x) := (x, j)$ for $x \in L$.

For every $r$-ary relation symbol $R \in \sigma$, define $R^{\mathbf{D}^{(q)}}$ to consist of all tuples $(u_1, \dots, u_r) \in (D^{(q)})^r$ such that:
1. all coordinates $u_t$ belonging to $L \times \{1, \dots, q\}$ share the same copy index $j \in \{1, \dots, q\}$; and
2. $(\rho(u_1), \dots, \rho(u_r)) \in R^{\mathbf{D}}$.

*(For any $0$-ary symbol, condition (1) is vacuous and its truth value is preserved.)*

Then:
- $\rho : \mathbf{D}^{(q)} \to \mathbf{D}$ is a homomorphism (by condition (2)).
- For each $j \in \{1, \dots, q\}$, $\iota_j : \mathbf{D} \to \mathbf{D}^{(q)}$ is a homomorphism (by conditions (1) and (2), since $\rho \circ \iota_j = \mathrm{id}_D$ and all non-$F$ entries of $\iota_j(\bar a)$ share index $j$).

Since every $V_i \in \mathcal{V}$ is an equality-free unary conjunctive query (hence preserved under all homomorphisms), for every $u \in D^{(q)}$ — picking $j := 1$ if $u \in F$ and $j$ equal to the copy index of $u$ if $u = (x, j) \in L \times \{1, \dots, q\}$, so $\iota_j(\rho(u)) = u$ — we obtain
$$\mathrm{type}_{\mathbf{D}^{(q)}}(u) \subseteq \mathrm{type}_{\mathbf{D}}(\rho(u)) \subseteq \mathrm{type}_{\mathbf{D}^{(q)}}(\iota_j(\rho(u))) = \mathrm{type}_{\mathbf{D}^{(q)}}(u),$$
hence **$\mathrm{type}_{\mathbf{D}^{(q)}}(u) = \mathrm{type}_{\mathbf{D}}(\rho(u))$** for every $u \in D^{(q)}$.

Counting types in $\mathbf{D}^{(q)}$:
- For $S \in \mathcal{Z}$: $c_S(\mathbf{D}) = 0 \implies c_S(\mathbf{D}^{(q)}) = 0$.
- For $S \in \mathcal{F}$: $\rho^{-1}(F) = F$ and $\rho|_F = \mathrm{id}_F$, so $c_S(\mathbf{D}^{(q)}) = c_S(\mathbf{D}) = \pi(S)$.
- For $S \in \mathcal{I}$: every $x \in D$ with $\mathrm{type}_{\mathbf{D}}(x) = S$ lies in $L$, giving $q$ distinct elements $(x,1), \dots, (x,q)$ of type $S$ in $\mathbf{D}^{(q)}$; hence $c_S(\mathbf{D}^{(q)}) = q \cdot c_S(\mathbf{D}) \ge q$.

Finally, $|D^{(q)}| = |F| + q|L|$, so $\mathbf{D}^{(q)}$ is finite iff $\mathbf{D}$ is finite. Thus $\mathbf{D}^{(q)}$ realizes $\pi$. $\square$

---

### Step 3: Exact Finite-Set $F$-Absorption into Equality-Free $\mathrm{UCV}$

Set $K := \sum_{S\in\mathcal{F}} \pi(S) \in \mathbb{N}$ and fix a finite list of names $F_0 = \{c_1, \dots, c_K\}$ together with a fixed assignment $\theta : F_0 \to \mathcal{F}$ such that $|\theta^{-1}(S)| = \pi(S)$ for every $S \in \mathcal{F}$.

- **Case $L = \varnothing$:** A weak realization with $L = \varnothing$ is possible only if $\mathcal{I} = \varnothing$ (which also forces $K \ge 1$, since $\pi$ is not identically zero). We test directly whether any of the finitely many $\sigma$-structures $\mathbf{D}_F$ on universe $F_0$ satisfies $\mathrm{type}_{\mathbf{D}_F}(c_t) = \theta(c_t)$ for all $t \in \{1, \dots, K\}$. If one does, $\pi$ is finitely realizable.
- **Case $L \neq \varnothing$:** We enumerate all finitely many $\sigma$-structures $\mathbf{D}_F$ on universe $F_0$ (if $K = 0$, $F_0 = \varnothing$ and there is a single empty choice $\mathbf{D}_F$). For each $\mathbf{D}_F$, define an expanded relational vocabulary $\widehat{\sigma}$ containing, for every $r$-ary symbol $R \in \sigma$ and every pattern $\alpha : \{1, \dots, r\} \to \{0, 1, \dots, K\}$ such that $\alpha^{-1}(0) \neq \varnothing$, a fresh relation symbol $R_\alpha$ of arity $|\alpha^{-1}(0)|$.

*(Bijection between $\sigma$-structures on $F_0 \sqcup L$ extending $\mathbf{D}_F$ and $\widehat{\sigma}$-structures on $L$):*
Given any non-empty set $L$ disjoint from $F_0$, there is a bijection between $\sigma$-structures $\mathbf{D}$ on $F_0 \sqcup L$ whose induced substructure on $F_0$ is $\mathbf{D}_F$, and $\widehat{\sigma}$-structures $\widehat{\mathbf{D}}$ on universe $L$, given by
$$\bar u \in R_\alpha^{\widehat{\mathbf{D}}} \iff \mathrm{ins}_\alpha(\bar u) \in R^{\mathbf{D}},$$
where $\mathrm{ins}_\alpha(\bar u) \in (F_0 \sqcup L)^r$ places $c_{\alpha(s)}$ at each position $s$ with $\alpha(s) > 0$, and the entries of $\bar u$ (in increasing order of $s$) at positions $s$ with $\alpha(s) = 0$. (Tuples with all entries in $F_0$ are fixed by $\mathbf{D}_F$.)

*Exact rewriting of every unary conjunctive view $V_i \in \mathcal{V}$:*
Write $V_i(x) \equiv \exists \bar y\; \gamma_i(x, \bar y)$, where $\gamma_i$ is a conjunction of atomic formulas over $\sigma$ (no $=$, no $\neg$); let $\mathrm{vars}(V_i) = \{x\} \cup \bar y$ be the finite set of variables of $V_i$. (If $\gamma_i$ is empty, $V_i(x)$ is tautologically $\top$.)

For every function $\beta : \mathrm{vars}(V_i) \to \{0, 1, \dots, K\}$, partition the atoms of $\gamma_i$ into:
- *Pure-$F_0$ atoms* (all variables mapped by $\beta$ into $\{1, \dots, K\}$): evaluate them directly in $\mathbf{D}_F$ by substituting $c_{\beta(v)}$ for each variable $v$. If any pure-$F_0$ atom is false in $\mathbf{D}_F$, set $\chi_{i,\beta} := \bot$.
- *Remaining atoms* (at least one variable mapped to $0$): replace each atom $R(v_1, \dots, v_r)$ by $R_\alpha(\bar v_0)$, where $\alpha(s) := \beta(v_s)$ and $\bar v_0$ lists the variables $v_s$ with $\beta(v_s) = 0$ in order. Let $\widehat{\gamma}_{i,\beta}$ be the conjunction of these $\widehat{\sigma}$-atoms (over the variables $Y_\beta := \beta^{-1}(0)$).

Partition the resulting conjunction $\widehat{\gamma}_{i,\beta}$ into its connected components over the shared variables in $Y_\beta$ (each component shares no variables with any other component):
- If $\beta(x) = 0$ (so $x \in Y_\beta$): let $C_0$ be the component containing $x$ (if $x$ occurs in $\widehat{\gamma}_{i,\beta}$) and let $C_1, \dots, C_d$ be the remaining components (each non-empty and having at least one variable in $Y_\beta$). Define a unary view $U_{i,\beta,0}(x)$ from $C_0$ (if present; else $\top$), and for each $s \in \{1, \dots, d\}$ pick any variable $z_s$ in $C_s$ and define a unary view $U_{i,\beta,s}(z_s)$ from $C_s$ (existentially quantifying the other variables of $C_s$). Set
  $$\chi_{i,\beta}(x) := U_{i,\beta,0}(x) \wedge \bigwedge_{s=1}^{d} \exists z_s\, U_{i,\beta,s}(z_s)$$
  (omitting $U_{i,\beta,0}(x)$ if $x$ occurs in no atom of $\widehat{\gamma}_{i,\beta}$, and replacing by $\top$ if $\widehat{\gamma}_{i,\beta}$ is empty and all pure-$F_0$ atoms held).
- If $\beta(x) = t \in \{1, \dots, K\}$: every component $C_1, \dots, C_d$ of $\widehat{\gamma}_{i,\beta}$ is closed after existential quantification; pick any $z_s$ in $C_s$ to form a unary view $U_{i,\beta,s}(z_s)$, and set
  $$\chi_{i,\beta} := \bigwedge_{s=1}^{d} \exists z_s\, U_{i,\beta,s}(z_s)$$
  (equal to $\top$ if $\widehat{\gamma}_{i,\beta}$ is empty and all pure-$F_0$ atoms held).

Define the finite $\widehat{\sigma}$-view set $\widehat{\mathcal{V}}$ consisting of all unary conjunctive views $U_{i,\beta,s}$ produced above (together with a dummy view $U_{\mathrm{dum}}(x) := R_\alpha(x)$ only if $\widehat{\mathcal{V}} = \varnothing$, or just evaluate trivially when $\widehat{\mathcal{V}} = \varnothing$). Define the **equality-free $\mathrm{UCV}(\widehat{\sigma}, \widehat{\mathcal{V}})$** formulas:
$$\widehat{V}_i(x) := \bigvee_{\substack{\beta : \mathrm{vars}(V_i)\to\{0,\dots,K\} \\ \beta(x) = 0}} \chi_{i,\beta}(x), \qquad \widehat{B}_{i,t} := \bigvee_{\substack{\beta : \mathrm{vars}(V_i)\to\{0,\dots,K\} \\ \beta(x) = t}} \chi_{i,\beta}$$
(for $i \in \{1, \dots, n\}$ and $t \in \{1, \dots, K\}$; empty disjunction means $\bot$).

Finally, define the **equality-free $\mathrm{UCV}(\widehat{\sigma}, \widehat{\mathcal{V}})$ sentence** $\widehat{\Phi}_{\pi, \mathbf{D}_F}$:
$$\widehat{\Phi}_{\pi, \mathbf{D}_F} := \Big(\bigwedge_{t=1}^{K} \Big(\bigwedge_{i\in\theta(c_t)} \widehat{B}_{i,t} \wedge \bigwedge_{i\notin\theta(c_t)} \neg\widehat{B}_{i,t}\Big)\Big) \;\wedge\; \Big(\bigwedge_{S\in\mathcal{Z}\cup\mathcal{F}} \forall x\,\neg\widehat{\tau}_S(x)\Big) \;\wedge\; \Big(\bigwedge_{S\in\mathcal{I}} \exists x\,\widehat{\tau}_S(x)\Big),$$
where $\widehat{\tau}_S(x) := \bigwedge_{i\in S} \widehat{V}_i(x) \wedge \bigwedge_{i\notin S} \neg\widehat{V}_i(x)$. (All constants $\top, \bot$ eliminate trivially, or stand for $U(x)\vee\neg U(x)$ and $U(x)\wedge\neg U(x)$ when $\widehat{\mathcal{V}} \neq \varnothing$; if $\widehat{\mathcal{V}} = \varnothing$, $\widehat{\Phi}_{\pi,\mathbf{D}_F}$ is purely Boolean and evaluated directly.)

#### Lemma 3 (Exactness of $F$-Absorption)
For every $\sigma$-structure $\mathbf{D}$ on $F_0 \sqcup L$ ($L \neq \varnothing$) extending $\mathbf{D}_F$ and its corresponding $\widehat{\sigma}$-structure $\widehat{\mathbf{D}}$ on $L$:
1. For all $i \in \{1, \dots, n\}$ and $t \in \{1, \dots, K\}$, $\mathbf{D} \models V_i(c_t) \iff \widehat{\mathbf{D}} \models \widehat{B}_{i,t}$.
2. For all $i \in \{1, \dots, n\}$ and $u \in L$, $\mathbf{D} \models V_i(u) \iff \widehat{\mathbf{D}} \models \widehat{V}_i(u)$.
3. Consequently, $\mathbf{D}$ weakly realizes $\pi$ with $F = F_0$ and $\mathrm{type}_{\mathbf{D}}(c_t) = \theta(c_t)$ iff $\widehat{\mathbf{D}} \models \widehat{\Phi}_{\pi, \mathbf{D}_F}$.

*Proof.* For (1) and (2), any assignment $h : \mathrm{vars}(V_i) \to F_0 \sqcup L$ uniquely determines a map $\beta : \mathrm{vars}(V_i) \to \{0, 1, \dots, K\}$ by setting $\beta(v) := t$ if $h(v) = c_t \in F_0$ and $\beta(v) := 0$ if $h(v) \in L$, together with a map $h_L : \beta^{-1}(0) \to L$ given by $h_L := h|_{\beta^{-1}(0)}$. Conversely, every pair $(\beta, h_L)$ defines a unique $h : \mathrm{vars}(V_i) \to F_0 \sqcup L$. Under this bijection, every pure-$F_0$ atom $R(v_1,\dots,v_r)$ holds under $h$ in $\mathbf{D}$ iff $R(c_{\beta(v_1)},\dots,c_{\beta(v_r)}) \in R^{\mathbf{D}_F}$, and every remaining atom $R(v_1,\dots,v_r)$ holds under $h$ in $\mathbf{D}$ iff $R_\alpha(h_L(\bar v_0)) \in R_\alpha^{\widehat{\mathbf{D}}}$ (since $\mathrm{ins}_\alpha(h_L(\bar v_0)) = (h(v_1),\dots,h(v_r))$). Because the connected components $C_s$ share no variables, $\exists h_L\,(\widehat{\mathbf{D}} \models \widehat{\gamma}_{i,\beta}[h_L])$ splits independently over the components $C_s$, yielding (1) for $h(x) = c_t$ and (2) for $h(x) = u \in L$.

*(Note: Distinct variables $v_1, v_2 \in \beta^{-1}(0)$ are permitted to map to the same element of $L$, matching the absence of inequality in $V_i$. Distinct variables mapped to the same $t > 0$ map to the same $c_t$; variables mapped to distinct $t \neq t' > 0$ map to distinct $c_t \neq c_{t'}$.)*

For (3), the first conjunct of $\widehat{\Phi}_{\pi,\mathbf{D}_F}$ enforces $\mathrm{type}_{\mathbf{D}}(c_t) = \theta(c_t)$ for all $t \in \{1,\dots,K\}$ (so $c_S(\mathbf{D}|_{F_0}) = \pi(S)$ for $S \in \mathcal{F}$ and $0$ otherwise); the second conjunct enforces that no element of $L$ has a type in $\mathcal{Z} \cup \mathcal{F}$ (so $c_S(\mathbf{D}) = 0$ for $S \in \mathcal{Z}$ and $c_S(\mathbf{D}) = \pi(S)$ for $S \in \mathcal{F}$); and the third conjunct enforces that every $S \in \mathcal{I}$ occurs at least once in $L$ (so $c_S(\mathbf{D}) \ge 1$). $\square$

---

### Step 4: Putting Everything Together

By Lemmas 1, 2, and 3, a $\mathrm{UCV}^{=}(\sigma, \mathcal{V})$ sentence $\Phi$ is satisfiable (resp. finitely satisfiable) iff there exists a profile $\pi \in \Pi(\Phi)$ such that either:
- $\mathcal{I}_\pi = \varnothing$ and some $\sigma$-structure $\mathbf{D}_F$ on $F_0$ realizes $\pi$; or
- for some $\sigma$-structure $\mathbf{D}_F$ on $F_0$, the equality-free $\mathrm{UCV}(\widehat{\sigma}, \widehat{\mathcal{V}})$ sentence $\widehat{\Phi}_{\pi, \mathbf{D}_F}$ is satisfiable (resp. finitely satisfiable).

By Theorem 4.1 of `arXiv:0803.2559v1` (ll. 680–687), equality-free $\mathrm{UCV}$ has the bounded finite model property and decidable satisfiability (in fact in $2\text{-}\mathsf{NExpTime}$, Theorem 4.3 ll. 698–701). Since the set $\Pi(\Phi)$ and the set of $\sigma$-structures $\mathbf{D}_F$ on $F_0$ (of size $K \le (q-1)2^n$) are both finite and computable, both unrestricted and finite satisfiability of $\mathrm{UCV}^{=}$ are **decidable** and coincide (finite model property). $\square$

---

## References

- J. Bailey, G. Dong, and A. W. To, *"Logical Queries over Views: Decidability and Expressiveness"*, `arXiv:0803.2559v1` (2008); *ACM Trans. Comput. Logic* 11(2), Article 9 (2010), `doi:10.1145/1656242.1656243`.
