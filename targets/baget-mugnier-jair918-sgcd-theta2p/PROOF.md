# Exact Complexity of $\mathcal{SGC}^d$ and $\mathcal{SR}^{rr}\mathcal{C}^d$ Consistency and Deduction

This note resolves both open problems stated in Section 7.3 (p. 458) and Table 1 (p. 459) of Baget and Mugnier (*JAIR* **16**, 2002, pp. 425–465), and identifies and corrects the scope error in Theorem 15 (bullets 1–2, p. 457; repeated as `co-DP-C` in Table 1, p. 459).

## 1. Preliminaries and Paper Definitions

We follow Baget & Mugnier (2002) verbatim (page numbers refer to journal pagination; PDF page = journal page $- 424$):

- **Support and Simple Graphs (Definitions 1–2, pp. 427–428):** A support is $\mathcal{S} = (T_C, T_R, \mathcal{I}, \tau)$ with $T_R = T_R^1 \cup \dots \cup T_R^{k_{\max}}$. A simple graph (SG) $G = (V_C, V_R, U, \lambda)$ over $\mathcal{S}$ is a finite bipartite multigraph whose edges incident on each relation node $r \in V_R$ of arity $a$ are totally ordered $1, \dots, a$, written $(r, i, c) \in U$. Notice that $U$ is a multiset, so a relation node may link to the same concept node at multiple argument positions. A concept node with marker $*$ is *generic*; one with marker $m \in \mathcal{I}$ is *individual*. A SG is in *normal form* if each individual marker occurs at most once.
- **Projection (Definition 3, p. 428):** A projection $\pi : Q \to G$ maps $V_C(Q) \to V_C(G)$ and $V_R(Q) \to V_R(G)$ preserving ordered incidences ($(r, i, c) \in U(Q) \implies (\pi(r), i, \pi(c)) \in U(G)$) and weakly specializing labels ($\lambda(\pi(v)) \le \lambda(v)$). We write $Q \to G$ if such a projection exists. Two SGs are *equivalent* if each projects into the other; $\mathrm{irr}(G)$ denotes the unique (up to isomorphism) irredundant subgraph equivalent to $G$ (Theorem 3, p. 432).
- **Disconnected constraints (Definition 10, p. 441; §7.3, p. 457):** A positive constraint $C$ is a bicolored SG partitioned into trigger $C_{(0)}$ and obligation $C_{(1)}$; it is *disconnected* (written $C \in \mathcal{C}^d$) if no edge connects a node of $C_{(0)}$ to a node of $C_{(1)}$ (so $C = C_{(0)} \sqcup C_{(1)}$ as a disjoint union of two SGs). A SG $G$ $\pi$-violates $C$ if $\pi : C_{(0)} \to \mathrm{irr}(G)$ cannot be extended to a projection $C \to \mathrm{irr}(G)$; $G$ *violates* $C$ if it $\pi$-violates $C$ for some $\pi$, and *satisfies* $C$ otherwise.
- **Consistency and deduction (Definitions 11 & 13, pp. 442, 446):**
  - In $\mathcal{SGC}^d$: $\mathcal{K} = (\mathcal{G}, \mathcal{C})$ is *consistent* if $\mathcal{G}$ satisfies every $C \in \mathcal{C}$; a SG $Q$ is *deduced* from $\mathcal{K}$ if $\mathcal{K}$ is consistent and $Q \to \mathcal{G}$.
  - In $\mathcal{SR}^{rr}\mathcal{C}^d$: $\mathcal{R}$ is a finite set of range-restricted rules (every concept node in the conclusion either is individual or belongs to the frontier shared with the hypothesis; §7.2, pp. 451–452). $\mathcal{K} = (\mathcal{G}, \mathcal{R}, \mathcal{C})$ is *consistent* if for every $\mathcal{R}$-derivable SG $H$ from $\mathcal{G}$, every constraint $C \in \mathcal{C}$, and every $\pi$-violation of $C$ in $H$, $(C, \pi)$ is $\mathcal{R}$-restorable. $Q$ is *deduced* from $\mathcal{K}$ if $\mathcal{K}$ is consistent and $Q$ is deduced from $(\mathcal{G}, \mathcal{R})$.
- **Finite expansion sets and bounded arity (Definition 15, Property 8, p. 449; Properties 11–12, pp. 452–453):** Every range-restricted rule set $\mathcal{R}$ is a finite expansion set (Property 11): for every SG $G$, there exists an $\mathcal{R}$-derivation $G = G_0, G_1, \dots, G_L$ whose irredundant form $\mathrm{irr}(G_L) = G^{\mathcal{R}}$ is full w.r.t. $\mathcal{R}$ (every SG $\mathcal{R}$-derivable from $G$ projects into $G^{\mathcal{R}}$). Moreover, $L \le N + M$, where $M = |\mathcal{R}| \cdot \max_{R \in \mathcal{R}} |R_{(1)}|$ and $N = \sum_{a=1}^{k_{\max}} P_a (|V_C(G)| + M)^a$ ($P_a$ being the number of relation types of arity $a$ appearing in conclusions of $\mathcal{R}$). Under the paper's standing assumption (§7.2, p. 453) that $k_{\max} = \max\{a : T_R^a \neq \emptyset\}$ is bounded by a constant, $N + M$ is polynomial in $|(G, \mathcal{R})|$ (Property 12). By Property 8 (p. 449), $(\mathcal{G}, \mathcal{R}, \mathcal{C})$ is consistent iff $(\{\mathcal{G}^{\mathcal{R}}\}, \mathcal{C})$ is consistent, and $Q$ is deduced from $(\mathcal{G}, \mathcal{R})$ iff $Q \to \mathcal{G}^{\mathcal{R}}$.
- **Complexity classes:** $\Theta_2^P = \mathrm{P}^{\mathrm{NP}}_{\parallel}$ is the class of languages decided by a polynomial-time deterministic Turing machine making a single parallel (non-adaptive) batch of polynomially many queries to an $\mathrm{NP}$ oracle (equivalently $\mathrm{P}^{\mathrm{NP}[O(\log n)]}$, Wagner 1990). For $r \ge 1$, the $r$-th level of the Boolean hierarchy (Wechsung 1985; Cai et al. 1988) is
  $$\mathrm{BH}_r = \bigl\{ L : \exists L_1, \dots, L_r \in \mathrm{NP},\ L_1 \supseteq L_2 \supseteq \dots \supseteq L_r,\ x \in L \iff \max(\{0\} \cup \{i \in [r] : x \in L_i\}) \text{ is odd} \bigr\},$$
  and $\mathrm{coBH}_r = \{\overline{L} : L \in \mathrm{BH}_r\}$ replaces *"is odd"* by *"is even"*. In particular, $\mathrm{BH}_1 = \mathrm{NP}$, $\mathrm{BH}_2 = \mathrm{DP} = \{L_1 \setminus L_2 : L_1, L_2 \in \mathrm{NP}\}$, $\mathrm{coBH}_2 = \mathrm{coDP} = \{\overline{L_1} \cup L_2 : L_1, L_2 \in \mathrm{NP}\}$, and $\mathrm{BH}_3 = \{(L_1 \setminus L_2) \cup L_3 : L_1, L_2, L_3 \in \mathrm{NP}\}$.

## 2. Main Theorems

**Theorem A (Exact complexity for unbounded $|\mathcal{C}|$).** Under the standing bounded-arity assumption of §7.2 (p. 453), all four problems
$$\mathcal{SGC}^d\text{-CONSISTENCY}, \quad \mathcal{SGC}^d\text{-DEDUCTION}, \quad \mathcal{SR}^{rr}\mathcal{C}^d\text{-CONSISTENCY}, \quad \mathcal{SR}^{rr}\mathcal{C}^d\text{-DEDUCTION}$$
are **$\Theta_2^P$-complete**. Hardness already holds for $\mathcal{R} = \emptyset$ and a single fixed constant support $\mathcal{S}_0$ with $|T_C| = 1$, $|T_R| = 7$ (maximum arity $3$), and $\mathcal{I} = \emptyset$.

**Theorem B (Exact fixed-$k$ Boolean-hierarchy classification).** Assume $\mathcal{G}$ is a single SG (as in Definitions 11 and 13 and Property 8) and fix an integer $k \ge 1$. Under the standing bounded-arity assumption of §7.2, when instances are restricted to $|\mathcal{C}| \le k$:
1. $\mathcal{SGC}^d$-CONSISTENCY and $\mathcal{SR}^{rr}\mathcal{C}^d$-CONSISTENCY are **$\mathrm{coBH}_{2k}$-complete** (in particular, $\mathrm{coDP}$-complete at $k = 1$).
2. $\mathcal{SGC}^d$-DEDUCTION and $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION are **$\mathrm{BH}_{2k+1}$-complete** (in particular, $\mathrm{BH}_3$-complete at $k = 1$; for $k = 0$, deduction reduces to $\mathcal{SG}$- or $\mathcal{SR}^{rr}$-DEDUCTION, which is $\mathrm{NP} = \mathrm{BH}_1$-complete by Theorem 12, p. 453).

Hardness holds for $\mathcal{R} = \emptyset$ over the same fixed constant support $\mathcal{S}_0$.

**Corollary C (Correction of Theorem 15, p. 457, and Table 1, p. 459).** Bullets 1 and 2 of Theorem 15 (claiming that $\mathcal{SGC}^d$-CONSISTENCY and $\mathcal{SR}^{rr}\mathcal{C}^d$-CONSISTENCY are $\mathrm{coDP}$-complete for general $\mathcal{C}^d$) hold only when $|\mathcal{C}| = 1$ (on a single SG $\mathcal{G}$). For unbounded $|\mathcal{C}|$, both problems are $\Theta_2^P$-complete; hence neither belongs to $\mathrm{coDP}$ unless $\mathrm{DP} = \mathrm{coDP}$, which collapses the Boolean hierarchy to $\mathrm{DP}$ and the polynomial hierarchy to $\Sigma_3^P$ by Kadin (1988).

---

## 3. Upper Bounds ($\Theta_2^P$ Membership)

**Lemma 1 (Disconnected constraint satisfaction ignores irredundancy).** For any SG $G$ and any disconnected constraint $C = C_{(0)} \sqcup C_{(1)}$,
$$G \text{ satisfies } C \iff (C_{(0)} \not\to G) \lor (C_{(1)} \to G).$$

*Proof.* Since $G$ and $\mathrm{irr}(G)$ are equivalent (Theorem 3, p. 432) and projections compose, $X \to \mathrm{irr}(G) \iff X \to G$ for every SG $X$. Because $C_{(0)}$ and $C_{(1)}$ share no nodes and no edges, a projection $\pi : C_{(0)} \to \mathrm{irr}(G)$ extends to a projection $C \to \mathrm{irr}(G)$ if and only if there exists a projection $\pi_1 : C_{(1)} \to \mathrm{irr}(G)$ (independently of $\pi$). Hence $G$ violates $C$ iff there exists $\pi : C_{(0)} \to \mathrm{irr}(G)$ and no $\pi_1 : C_{(1)} \to \mathrm{irr}(G)$, i.e., iff $(C_{(0)} \to G) \land (C_{(1)} \not\to G)$. (This holds even if $C_{(0)}$ or $C_{(1)}$ is empty, since the empty SG projects into every SG.) Negating gives the claim. $\square$

**Lemma 2 (Reachability under $\mathcal{R}^{rr}$ is in $\mathrm{NP}$).** Under the standing assumption that $k_{\max}$ is bounded by a constant, the decision problem
$$\mathrm{Reach}_{\mathcal{R}^{rr}} = \{(\mathcal{S}, G, \mathcal{R}, X) : \mathcal{R} \text{ is range-restricted and } X \to G^{\mathcal{R}}\}$$
belongs to $\mathrm{NP}$.

*Proof.* Recall from Property 11 (p. 452) and Property 12 (p. 453) that, for constant $k_{\max}$, $G$ has an $\mathcal{R}$-derivation $G = G_0, G_1, \dots, G_L$ of polynomial length $L \le N + M$ such that $\mathrm{irr}(G_L) = G^{\mathcal{R}}$ (with normal form enforced after each rule application by merging nodes sharing an individual marker). Since every rule application adds at most $\max_{R \in \mathcal{R}} |R_{(1)}|$ nodes, $|G_t|$ is bounded by a polynomial in $|(\mathcal{S}, G, \mathcal{R})|$ for all $0 \le t \le L$.

A nondeterministic polynomial-time algorithm guesses $L \in \{0, \dots, N + M\}$, a sequence of rules $R_1, \dots, R_L \in \mathcal{R}$ and projections $\sigma_t : R_{t,(0)} \to G_{t-1}$ (producing $G_t$ in normal form, taking polynomial time per step), and a projection $\pi : X \to G_L$, accepting if every $\sigma_t$ and $\pi$ is a valid projection. (If $\mathcal{R} = \emptyset$, take $L = 0$ and $G_0 = G$.)

- *Soundness:* If the algorithm accepts, $G_L$ is $\mathcal{R}$-derived from $G$. Because $G^{\mathcal{R}}$ is full w.r.t. $\mathcal{R}$, $G_L \to G^{\mathcal{R}}$, so composing with $\pi$ yields $X \to G_L \to G^{\mathcal{R}}$.
- *Completeness:* If $X \to G^{\mathcal{R}}$, take a derivation $G = G_0, \dots, G_L$ of length $L \le N + M$ with $\mathrm{irr}(G_L) = G^{\mathcal{R}}$ (Property 11). Since $G^{\mathcal{R}} \subseteq G_L$, $X \to G^{\mathcal{R}}$ implies $X \to G_L$, so the algorithm accepts on this derivation and projection. $\square$

*Proof of $\Theta_2^P$ membership in Theorem A.* Notice $\mathcal{SGC}^d$ is the special case $\mathcal{R} = \emptyset$ of $\mathcal{SR}^{rr}\mathcal{C}^d$, so it suffices to place $\mathcal{SR}^{rr}\mathcal{C}^d$-CONSISTENCY and $\mathcal{SR}^{rr}\mathcal{C}^d$-DEDUCTION in $\mathrm{P}^{\mathrm{NP}}_{\parallel}$. Let $\mathcal{K} = (\mathcal{G}, \mathcal{R}, \mathcal{C})$ with $\mathcal{C} = \{C_1, \dots, C_m\}$ (and query $Q$ for deduction).

By Property 8 (p. 449) and Lemma 1:
$$\mathcal{K} \text{ is consistent} \iff \bigwedge_{j=1}^m \bigl( (C_{j,(0)} \not\to \mathcal{G}^{\mathcal{R}}) \lor (C_{j,(1)} \to \mathcal{G}^{\mathcal{R}}) \bigr),$$
$$Q \text{ is deduced from } \mathcal{K} \iff (Q \to \mathcal{G}^{\mathcal{R}}) \land \bigwedge_{j=1}^m \bigl( (C_{j,(0)} \not\to \mathcal{G}^{\mathcal{R}}) \lor (C_{j,(1)} \to \mathcal{G}^{\mathcal{R}}) \bigr).$$
(If $\mathcal{G}$ is treated as a finite set $\{G_1, \dots, G_s\}$ of separate SGs rather than their disjoint union, simply conjoin the consistency condition over all $\ell \in [s]$ and replace $Q \to \mathcal{G}^{\mathcal{R}}$ by $\bigvee_{\ell=1}^s (Q \to G_\ell^{\mathcal{R}})$.)

In a single parallel round, ask the $\mathrm{NP}$ oracle $\mathrm{Reach}_{\mathcal{R}^{rr}}$ (Lemma 2) for $a_j = [C_{j,(0)} \to \mathcal{G}^{\mathcal{R}}]$ and $b_j = [C_{j,(1)} \to \mathcal{G}^{\mathcal{R}}]$ for every $j \in \{1, \dots, m\}$, and (for deduction) $q = [Q \to \mathcal{G}^{\mathcal{R}}]$. That is $2m$ (resp. $2m + 1$) parallel $\mathrm{NP}$ queries (or $s(2m + 1)$ for separate graphs $G_1, \dots, G_s$), followed by polynomial-time evaluation of the Boolean formula above. Thus all four problems lie in $\mathrm{P}^{\mathrm{NP}}_{\parallel} = \Theta_2^P$. $\square$

---

## 4. Constant-Support `3-SAT` Gadget and $\Theta_2^P$-Hardness

### 4.1 The Fixed Support $\mathcal{S}_0$ and Indexed Encoding

Define the fixed support $\mathcal{S}_0 = (T_C, T_R, \mathcal{I}, \tau)$ with discrete partial orders (equality only):
- $T_C = \{\top\}$ ($1$ concept type; every concept node is generic, labeled $(\top, *)$);
- $\mathcal{I} = \emptyset$, $\tau = \emptyset$ (no individual markers);
- $T_R = T_R^1 \cup T_R^2 \cup T_R^3$ ($7$ relation types, maximum arity $3$):
  - arity $1$: $\mathsf{root}$, $\mathsf{unsat}$;
  - arity $2$: $\mathsf{bit}_0$, $\mathsf{bit}_1$, $\mathsf{tval}$, $\mathsf{neg}$;
  - arity $3$: $\mathsf{sat}_3$.

Given $N \ge 1$ `3-SAT` instances $\phi_1, \dots, \phi_N$ (where each clause of $\phi_i$ has length at most $3$; if a clause has $1$ or $2$ literals, pad it to $3$ literals by repeating a literal, which is allowed since $U$ is a multiset in Definition 2), let $L \ge 1$ be the smallest integer such that $2^L \ge N$. For each $i \in \{1, \dots, N\}$, let $b^{(i)} = (b^{(i)}_1, \dots, b^{(i)}_L) \in \{0, 1\}^L$ be the $L$-bit binary expansion of $i - 1$ (so $b^{(1)}, \dots, b^{(N)}$ are pairwise distinct).

Define the target SG $G_i$ over $\mathcal{S}_0$:
- $L + 3$ generic concept nodes: $u'_{i,0}, u'_{i,1}, \dots, u'_{i,L}, v_{i,T}, v_{i,F}$.
- Tag path: $\mathsf{root}(u'_{i,0})$, and for each $t = 1, \dots, L$, $\mathsf{bit}_{b^{(i)}_t}(u'_{i,t-1}, u'_{i,t})$.
- Truth-value gadget: $\mathsf{tval}(u'_{i,L}, v_{i,T})$, $\mathsf{tval}(u'_{i,L}, v_{i,F})$, $\mathsf{neg}(v_{i,T}, v_{i,F})$, $\mathsf{neg}(v_{i,F}, v_{i,T})$, and for each triple $(d_1, d_2, d_3) \in \{T, F\}^3 \setminus \{(F, F, F)\}$ ($7$ triples), a relation node $\mathsf{sat}_3(v_{i,d_1}, v_{i,d_2}, v_{i,d_3})$.

Let $G(\phi_1, \dots, \phi_N) = \bigsqcup_{i=1}^N G_i$ be the disjoint union of $G_1, \dots, G_N$ (note $|V_C(G)| = N(L + 3)$ and $|V_R(G)| = N(L + 12)$, independent of the sizes of $\phi_i$).

Define the pattern SG $H_i = H_i(\phi_i)$ over $\mathcal{S}_0$:
- If $\phi_i$ contains an empty clause, let $H_i$ consist of a single generic concept node $u_{i,0}$ with the unary relation $\mathsf{unsat}(u_{i,0})$.
- Otherwise, let $\phi_i$ have variables $x_{i,1}, \dots, x_{i,n_i}$ ($n_i \ge 0$) and padded 3-literal clauses $K_{i,1}, \dots, K_{i,c_i}$ ($c_i \ge 0$). Create:
  - $L + 1$ generic concept nodes $u_{i,0}, \dots, u_{i,L}$ with $\mathsf{root}(u_{i,0})$ and $\mathsf{bit}_{b^{(i)}_t}(u_{i,t-1}, u_{i,t})$ for $t = 1, \dots, L$;
  - for each variable $x_{i,p}$ ($1 \le p \le n_i$), two generic concept nodes $w_{i,p}^+, w_{i,p}^-$ with $\mathsf{tval}(u_{i,L}, w_{i,p}^+)$, $\mathsf{tval}(u_{i,L}, w_{i,p}^-)$, and $\mathsf{neg}(w_{i,p}^+, w_{i,p}^-)$;
  - for each clause $K = (\ell_1 \lor \ell_2 \lor \ell_3)$, a relation node $\mathsf{sat}_3(\nu(\ell_1), \nu(\ell_2), \nu(\ell_3))$, where $\nu(x_{i,p}) = w_{i,p}^+$ and $\nu(\neg x_{i,p}) = w_{i,p}^-$.

Note that $G$ and every $H_i$ are constructible in polynomial time (and even logspace), with $\mathcal{I} = \emptyset$, so every SG is trivially in normal form.

**Lemma 3 (Exactness and component isolation).** For every $i \in \{1, \dots, N\}$,
$$H_i \to G(\phi_1, \dots, \phi_N) \iff \phi_i \in \mathrm{SAT}.$$

*Proof.* If $\phi_i$ contains an empty clause, then $\phi_i \notin \mathrm{SAT}$, and $H_i \not\to G$ because $\mathsf{unsat}$ does not occur in $G$.

Assume now that $\phi_i$ has no empty clause.

- $(\Leftarrow)$ Suppose $\alpha : \{x_{i,1}, \dots, x_{i,n_i}\} \to \{T, F\}$ satisfies $\phi_i$. Define $\pi$ mapping $u_{i,t} \mapsto u'_{i,t}$ ($0 \le t \le L$), $w_{i,p}^+ \mapsto v_{i,\alpha(x_{i,p})}$, and $w_{i,p}^- \mapsto v_{i,\overline{\alpha(x_{i,p})}}$ (where $\overline{T} = F, \overline{F} = T$). Every $\mathsf{root}$, $\mathsf{bit}_{b^{(i)}_t}$, $\mathsf{tval}$, and $\mathsf{neg}$ relation node in $H_i$ maps to the unique matching relation node in $G_i$ (preserving edge numbering). For every clause $K = (\ell_1 \lor \ell_2 \lor \ell_3)$, since $\alpha$ satisfies $K$, the triple of truth values assigned to $(\nu(\ell_1), \nu(\ell_2), \nu(\ell_3))$ lies in $\{T, F\}^3 \setminus \{(F, F, F)\}$, so the corresponding $\mathsf{sat}_3$ relation node exists in $G_i$. Thus $H_i \to G_i \subseteq G$.

- $(\Rightarrow)$ Suppose $\pi : H_i \to G$ is a projection. Since $\mathsf{root}$ occurs in $G$ solely on the nodes $u'_{i',0}$ ($i' \in \{1, \dots, N\}$), there is a unique $i' \in \{1, \dots, N\}$ with $\pi(u_{i,0}) = u'_{i',0}$. By induction on $t = 1, \dots, L$: in $G$, the node $u'_{i',t-1}$ has a unique outgoing binary edge in $\{\mathsf{bit}_0, \mathsf{bit}_1\}$, namely $\mathsf{bit}_{b^{(i')}_t}(u'_{i',t-1}, u'_{i',t})$. Since $\pi$ preserves relation type and argument positions, $\mathsf{bit}_{b^{(i)}_t}(u_{i,t-1}, u_{i,t})$ forces $b^{(i')}_t = b^{(i)}_t$ and $\pi(u_{i,t}) = u'_{i',t}$. As $b^{(1)}, \dots, b^{(N)}$ are pairwise distinct, $i' = i$ and $\pi(u_{i,L}) = u'_{i,L}$.

  Next, in $G$, the only nodes $y$ with $\mathsf{tval}(u'_{i,L}, y)$ are $v_{i,T}$ and $v_{i,F}$. Thus $\pi(w_{i,p}^+), \pi(w_{i,p}^-) \in \{v_{i,T}, v_{i,F}\}$ for every $p \in \{1, \dots, n_i\}$. Since $\mathsf{neg}$ has no self-loops in $G_i$, the relation $\mathsf{neg}(w_{i,p}^+, w_{i,p}^-)$ forces $\pi(w_{i,p}^-) \neq \pi(w_{i,p}^+)$. Define $\alpha(x_{i,p}) = T$ if $\pi(w_{i,p}^+) = v_{i,T}$ and $\alpha(x_{i,p}) = F$ if $\pi(w_{i,p}^+) = v_{i,F}$. Then for every literal $\ell$, $\pi(\nu(\ell)) = v_{i,T}$ iff $\alpha$ satisfies $\ell$. Finally, for each clause $K = (\ell_1 \lor \ell_2 \lor \ell_3)$, $\mathsf{sat}_3(\nu(\ell_1), \nu(\ell_2), \nu(\ell_3))$ must map to a $\mathsf{sat}_3$ triple in $G$ on vertices in $\{v_{i,T}, v_{i,F}\}$; the only such triples are those in $G_i$, none of which is $(v_{i,F}, v_{i,F}, v_{i,F})$. Hence at least one literal of $K$ evaluates to $T$ under $\alpha$. Therefore $\alpha \models \phi_i$, so $\phi_i \in \mathrm{SAT}$. $\square$

### 4.2 Direct $\Theta_2^P$-Hardness Proof

*Proof of $\Theta_2^P$-hardness in Theorem A.* Take any language $L \in \mathrm{P}^{\mathrm{NP}}_{\parallel}$. By definition, there exist a language $A \in \mathrm{NP}$ (with polynomial-time verifier $R$ and witness length bound $r(|y|)$), a polynomial $q(|x|)$, a polynomial-time query generator producing $y_1, \dots, y_q$ from $x$ (with $q = q(|x|) \ge 0$), and a polynomial-time evaluator $F(x, a_1, \dots, a_q) \in \{0, 1\}$ such that
$$x \in L \iff F\bigl(x, \mathbf{1}[y_1 \in A], \dots, \mathbf{1}[y_q \in A]\bigr) = 1.$$
Let $c^*(x) = |\{t \in \{1, \dots, q\} : y_t \in A\}| \in \{0, \dots, q\}$.

Define two uniform languages $U, W \in \mathrm{NP}$ of pairs $(x, s)$ (for $s \in \{0, \dots, q\}$; take $(x, s) \notin U$ whenever $s > q$):
- $U$: pairs $(x, s)$ with $0 \le s \le q$ such that there exists $S \subseteq \{1, \dots, q\}$ with $|S| \ge s$ and $y_t \in A$ for all $t \in S$ (equivalently, $c^*(x) \ge s$);
- $W$: pairs $(x, s)$ with $0 \le s \le q$ such that either $(x, s + 1) \in U$, or there exists $S \subseteq \{1, \dots, q\}$ with $|S| = s$, $y_t \in A$ for all $t \in S$, and $F(x, \mathbf{1}_S) = 1$ (where $\mathbf{1}_S \in \{0, 1\}^q$ is the indicator vector of $S$).

Both $U$ and $W$ are manifestly in $\mathrm{NP}$: a nondeterministic verifier guesses $S \subseteq \{1, \dots, q\}$ and witnesses $w_t \in \{0, 1\}^{r(|y_t|)}$ for each $t \in S$, verifies $R(y_t, w_t) = 1$ for all $t \in S$, and (for the second disjunct of $W$) verifies $|S| = s$ and $F(x, \mathbf{1}_S) = 1$. Notice also that for every $s \in \{0, \dots, q\}$:
- If $s < c^*(x)$: then $c^*(x) \ge s + 1$, so $(x, s + 1) \in U$ and hence $(x, s) \in W$; thus the implication $(x, s) \in U \implies (x, s) \in W$ holds.
- If $s > c^*(x)$: then $c^*(x) < s$, so $(x, s) \notin U$; thus $(x, s) \in U \implies (x, s) \in W$ holds vacuously.
- If $s = c^*(x)$: then $(x, c^*(x)) \in U$ and $(x, c^*(x) + 1) \notin U$. Moreover, any subset $S \subseteq \{t \in [q] : y_t \in A\}$ of cardinality $|S| = c^*(x)$ must equal the exact set $S^* = \{t \in [q] : y_t \in A\}$ of YES-queries. Therefore $(x, c^*(x)) \in W \iff F(x, \mathbf{1}_{S^*}) = 1 \iff x \in L$.

(Check boundary cases: if $c^*(x) = 0$, $S = \emptyset$ witnesses $(x, 0) \in U$ and forces $S = \emptyset = S^*$ in $W$; if $c^*(x) = q$, $(x, q + 1) \notin U$ and $S = [q] = S^*$ in $W$.)

Hence:
$$x \in L \iff \bigwedge_{s=0}^q \bigl( (x, s) \in U \implies (x, s) \in W \bigr).$$

*(Note: this is equivalently a reduction to `EVEN-MAX-SAT`, Wagner 1987/1990, since setting $U_s = \{x : (x, s) \in U\}$ and $W_s = \{x : (x, s) \in W\}$ yields a monotone chain $U_0 \supseteq W_0 \supseteq U_1 \supseteq W_1 \supseteq \dots \supseteq U_q \supseteq W_q$ whose largest satisfied index is $2c^*(x) + 2$ [even] if $x \in L$ and $2c^*(x) + 1$ [odd] if $x \notin L$.)*

Now set $m = q + 1$ and $N = 2m = 2q + 2$. Using the Cook–Levin reduction (with standard padding to clause length $3$) uniformly in polynomial time, map each pair $(x, s)$ ($0 \le s \le q$) to a `3-SAT` formula $\phi_{2s+1}$ for $(x, s) \in U$ and a `3-SAT` formula $\phi_{2s+2}$ for $(x, s) \in W$. Construct over $\mathcal{S}_0$:
- the SG $\mathcal{G} = G(\phi_1, \dots, \phi_{2m})$ (nonempty since $m \ge 1$);
- the rule set $\mathcal{R} = \emptyset$ (vacuously range-restricted);
- the set of $m$ disconnected constraints $\mathcal{C} = \{C_0, \dots, C_{m-1}\}$, where $C_s = (H_{2s+1}, H_{2s+2})$ has trigger $H_{2s+1}$ and obligation $H_{2s+2}$ (disjoint unions with no shared nodes or edges);
- the query $Q = [\top]$ (a single generic concept node with no relations).

Since $\mathcal{G}$ is nonempty, $Q \to \mathcal{G}$ always holds. By Lemma 1 and Lemma 3, all four of the following are equivalent:
1. $(\mathcal{G}, \mathcal{C})$ is consistent in $\mathcal{SGC}^d$;
2. $Q$ is deduced from $(\mathcal{G}, \mathcal{C})$ in $\mathcal{SGC}^d$;
3. $(\mathcal{G}, \emptyset, \mathcal{C})$ is consistent in $\mathcal{SR}^{rr}\mathcal{C}^d$;
4. $Q$ is deduced from $(\mathcal{G}, \emptyset, \mathcal{C})$ in $\mathcal{SR}^{rr}\mathcal{C}^d$;
5. $\bigwedge_{s=0}^q (\phi_{2s+1} \in \mathrm{SAT} \implies \phi_{2s+2} \in \mathrm{SAT})$;
6. $x \in L$.

Because the reduction runs in polynomial time and uses the fixed support $\mathcal{S}_0$, all four problems are $\Theta_2^P$-hard. Combined with Section 3, this proves Theorem A. $\square$

*(Remark on Theorem 15, p. 457: Notice that the proof of Theorem 15 on p. 458 argues that $\mathcal{SGC}^d$-INCONSISTENCY belongs to $\mathrm{DP}$ "since we must prove that for one constraint there is a projection of its trigger and no projection of its obligation." That proves $\mathrm{coDP}$-membership for $|\mathcal{C}| = 1$ (on a single SG $\mathcal{G}$), not for unbounded $|\mathcal{C}| = m$, where inconsistency is an unbounded disjunction $\bigvee_{j=1}^m ((C_{j,(0)} \to \mathcal{G}) \land (C_{j,(1)} \not\to \mathcal{G}))$ of $\mathrm{DP}$ predicates. If $\Theta_2^P \subseteq \mathrm{coDP}$, then since $\mathrm{DP} \subseteq \Theta_2^P$ we would obtain $\mathrm{DP} \subseteq \mathrm{coDP}$, hence $\mathrm{DP} = \mathrm{coDP}$, which collapses the Boolean hierarchy to $\mathrm{DP}$ and the polynomial hierarchy to $\Sigma_3^P$ by Kadin (1988). This proves Corollary C.)*

---

## 5. Exact Fixed-$k$ Classification ($\mathrm{coBH}_{2k}$ and $\mathrm{BH}_{2k+1}$)

Fix an integer $k \ge 1$ and consider instances $x = (\mathcal{G}, \mathcal{R}, \mathcal{C})$ (with query $Q$ for deduction) where $\mathcal{G}$ is a single SG and $\mathcal{C} = \{C_1, \dots, C_m\}$ has cardinality $m = |\mathcal{C}| \le k$.

### 5.1 Membership

For an instance $x$ with $m = |\mathcal{C}| \le k$, define the Boolean vector $v(x) = (a_1, b_1, \dots, a_k, b_k) \in \{0, 1\}^{2k}$ and bit $q(x) \in \{0, 1\}$ directly without modifying $\mathcal{C}$ or the support $\mathcal{S}$:
$$a_j = \begin{cases} \mathbf{1}[C_{j,(0)} \to \mathcal{G}^{\mathcal{R}}] & \text{if } 1 \le j \le m, \\ 0 & \text{if } m < j \le k, \end{cases} \qquad b_j = \begin{cases} \mathbf{1}[C_{j,(1)} \to \mathcal{G}^{\mathcal{R}}] & \text{if } 1 \le j \le m, \\ 0 & \text{if } m < j \le k, \end{cases} \qquad q(x) = \mathbf{1}[Q \to \mathcal{G}^{\mathcal{R}}].$$
Equip $\{0, 1\}^{2k}$ with the componentwise partial order $\le$ (with minimum element $\mathbf{0}$). Define $f : \{0, 1\}^{2k} \to \{0, 1\}$ by
$$f(a_1, b_1, \dots, a_k, b_k) = \bigwedge_{j=1}^k (\neg a_j \lor b_j).$$
Since $\neg 0 \lor 0 = 1$ for every $m < j \le k$, we have $f(v(x)) = \bigwedge_{j=1}^m (\neg a_j \lor b_j)$. Thus by Property 8 and Lemma 1, $x$ is consistent iff $f(v(x)) = 1$, and $Q$ is deduced iff $q(x) \land f(v(x)) = 1$.

For each integer $t \ge 1$, define the language
$$A_t = \Bigl\{ x : \exists \text{ strictly increasing chain } \mathbf{0} < v_1 < v_2 < \dots < v_t \le v(x) \text{ in } \{0, 1\}^{2k} \text{ with } f(v_i) = \begin{cases} 0 & \text{if } i \text{ is odd,} \\ 1 & \text{if } i \text{ is even} \end{cases} \Bigr\}.$$

We verify four properties:
1. **$A_t \in \mathrm{NP}$ for every fixed $t$:** Since $k$ is fixed, there are only finitely many valid alternating chains $(v_1, \dots, v_t)$ in $\{0, 1\}^{2k}$ (at most $(2^{2k})^t = O(1)$). For a fixed vector $v_t \in \{0, 1\}^{2k}$, checking $v_t \le v(x)$ rejects immediately if $v_t$ has a $1$ in any coordinate $> 2m$ (since those coordinates of $v(x)$ are $0$), and otherwise checks a conjunction of at most $2m \le 2k$ conditions of the form $a_j = 1$ or $b_j = 1$ ($1 \le j \le m$), each of which is an instance of $\mathrm{Reach}_{\mathcal{R}^{rr}} \in \mathrm{NP}$ (Lemma 2). Since $\mathrm{NP}$ is closed under finite conjunction and finite disjunction, $A_t \in \mathrm{NP}$.
2. **Nesting:** $A_1 \supseteq A_2 \supseteq \dots$ (truncate any chain $(v_1, \dots, v_t)$ to $(v_1, \dots, v_{t-1})$).
3. **$A_{2k+1} = \emptyset$:** For any $v = (a, b) \in \{0, 1\}^{2k}$, let $B(v) = \{j \in [k] : b_j = 1\}$. Along any chain $v_1 < \dots < v_t$, the set $B(v_i)$ is nondecreasing in $i$, so $|B(v_i)|$ is nondecreasing. Whenever $2s \le t$ ($s \ge 1$), since $f(v_{2s-1}) = 0$, there exists an index $j \in [k]$ with $a_j(v_{2s-1}) = 1$ and $b_j(v_{2s-1}) = 0$ (so $j \notin B(v_{2s-1})$). Because $v_{2s-1} < v_{2s}$, we have $a_j(v_{2s}) = 1$; because $f(v_{2s}) = 1$, we must have $b_j(v_{2s}) = 1$, so $j \in B(v_{2s}) \setminus B(v_{2s-1})$. Thus $|B(v_{2s})| \ge |B(v_{2s-1})| + 1$. By induction, $|B(v_{2s})| \ge s$ for every $s \ge 1$ with $2s \le t$. If $t = 2k + 1$, then $|B(v_{2k})| \ge k$, so $B(v_{2k}) = [k]$; hence $b_j(v_{2k+1}) = 1$ for all $j \in [k]$, forcing $f(v_{2k+1}) = 1$, contradicting the requirement $f(v_{2k+1}) = 0$. Therefore $A_{2k+1} = \emptyset$.
4. **Exact characterization of $f$:** Let $r(x) = \max(\{0\} \cup \{t \in \{1, \dots, 2k\} : x \in A_t\})$. We claim
   $$f(v(x)) = 1 \iff r(x) \text{ is even}.$$
   - If $r(x) = 0$: if $f(v(x)) = 0$, then $v(x) \neq \mathbf{0}$ (since $f(\mathbf{0}) = 1$), so the 1-element chain $\mathbf{0} < v(x) \le v(x)$ witnesses $x \in A_1$, contradicting $r(x) = 0$. Thus $f(v(x)) = 1$.
   - If $r(x) = t \ge 1$: take a chain $\mathbf{0} < v_1 < \dots < v_t \le v(x)$ witnessing $x \in A_t$, so $f(v_t) = 0$ if $t$ is odd and $f(v_t) = 1$ if $t$ is even. If $f(v(x)) \neq f(v_t)$, then necessarily $v_t < v(x)$, so appending $v_{t+1} = v(x)$ produces a valid chain witnessing $x \in A_{t+1}$, contradicting maximality of $r(x) = t$ (and contradicting $A_{2k+1} = \emptyset$ when $t = 2k$). Therefore $f(v(x)) = f(v_t)$, which equals $1$ iff $t$ is even.

This proves consistency lies in $\mathrm{coBH}_{2k}$ (via $A_1 \supseteq \dots \supseteq A_{2k}$).

For **deduction**, define $2k + 1$ languages:
$$A'_1 = \{x : q(x) = 1\}, \qquad A'_{t+1} = \{x : q(x) = 1\} \cap A_t \quad (t = 1, \dots, 2k).$$
Each $A'_i$ lies in $\mathrm{NP}$ (by Lemma 2 and property 1), and $A'_1 \supseteq A'_2 \supseteq \dots \supseteq A'_{2k+1}$ (by property 2). Let $r'(x) = \max(\{0\} \cup \{i \in \{1, \dots, 2k + 1\} : x \in A'_i\})$:
- If $q(x) = 0$, then $x \notin A'_1$, so $r'(x) = 0$ (even), matching $q(x) \land f(v(x)) = 0$.
- If $q(x) = 1$, then $x \in A'_1$ and $r'(x) = 1 + r(x)$, so $r'(x)$ is odd iff $r(x)$ is even iff $f(v(x)) = 1$, matching $q(x) \land f(v(x)) = 1$.

Thus deduction lies in $\mathrm{BH}_{2k+1}$.

### 5.2 Hardness

Over the same fixed support $\mathcal{S}_0$ and with $\mathcal{R} = \emptyset$:

1. **$\mathrm{coBH}_{2k}$-hardness of consistency:** Let $L \in \mathrm{coBH}_{2k}$, witnessed by $\mathrm{NP}$ languages $L_1 \supseteq L_2 \supseteq \dots \supseteq L_{2k}$ such that $x \in L \iff r_0(x) := \max(\{0\} \cup \{i \in [2k] : x \in L_i\})$ is even. For each $j \in \{1, \dots, k\}$, the condition $\neg(x \in L_{2j-1}) \lor (x \in L_{2j})$ fails iff $x \in L_{2j-1} \setminus L_{2j}$, which by nesting occurs iff $r_0(x) = 2j - 1$. Therefore
   $$x \in L \iff r_0(x) \notin \{1, 3, \dots, 2k - 1\} \iff \bigwedge_{j=1}^k \bigl( x \in L_{2j-1} \implies x \in L_{2j} \bigr).$$
   Reduce each $x \in L_i$ via Cook–Levin to a `3-SAT` instance $\phi_i$ ($i = 1, \dots, 2k$), build $\mathcal{G} = G(\phi_1, \dots, \phi_{2k})$, and set $\mathcal{C} = \{C_1, \dots, C_k\}$ with $C_j = (H_{2j-1}, H_{2j})$. By Lemmas 1 and 3, $(\mathcal{G}, \mathcal{C})$ is consistent iff $x \in L$.

2. **$\mathrm{BH}_{2k+1}$-hardness of deduction:** Let $L \in \mathrm{BH}_{2k+1}$, witnessed by $\mathrm{NP}$ languages $L_1 \supseteq L_2 \supseteq \dots \supseteq L_{2k+1}$ such that $x \in L \iff r_1(x) := \max(\{0\} \cup \{i \in [2k + 1] : x \in L_i\})$ is odd. Here $x \in L_1 \iff r_1(x) \ge 1$, and for each $j \in \{1, \dots, k\}$, $\neg(x \in L_{2j}) \lor (x \in L_{2j+1}) \iff r_1(x) \neq 2j$. Therefore
   $$x \in L \iff r_1(x) \in \{1, 3, \dots, 2k + 1\} \iff (x \in L_1) \land \bigwedge_{j=1}^k \bigl( x \in L_{2j} \implies x \in L_{2j+1} \bigr).$$
   Reduce each $x \in L_i$ via Cook–Levin to a `3-SAT` instance $\phi_i$ ($i = 1, \dots, 2k + 1$), build $\mathcal{G} = G(\phi_1, \dots, \phi_{2k+1})$, set $Q = H_1$, and set $\mathcal{C} = \{C_1, \dots, C_k\}$ with $C_j = (H_{2j}, H_{2j+1})$. By Lemmas 1 and 3, $Q$ is deduced from $(\mathcal{G}, \mathcal{C})$ iff $x \in L$.

This completes the proof of Theorem B. $\square$

---

## 6. References

- J.-F. Baget and M.-L. Mugnier, *Extensions of Simple Conceptual Graphs: the Complexity of Rules and Constraints*, *J. Artif. Intell. Res.* **16** (2002), 425–465 (`doi:10.1613/jair.918`).
- J. Cai, T. Gundermann, J. Hartmanis, L. A. Hemachandra, V. Sewelson, K. W. Wagner, and G. Wechsung, *The Boolean Hierarchy I: Structural Properties*, *SIAM J. Comput.* **17**(6) (1988), 1232–1252.
- J. Kadin, *The Polynomial Time Hierarchy Collapses if the Boolean Hierarchy Collapses*, *SIAM J. Comput.* **17**(6) (1988), 1263–1282.
- K. W. Wagner, *Bounded Query Classes*, *SIAM J. Comput.* **19**(5) (1990), 833–846.
- G. Wechsung, *On the Boolean Closure of NP*, *Proc. FCT 1985*, *LNCS* **199**, 485–493.
