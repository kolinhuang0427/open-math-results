# `2EXPTIME`-Completeness of Full $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ Satisfiability

- **Target:** [`TARGET.md`](TARGET.md) — Gaëlle Fontaine, Fabio Mogavero, Aniello Murano, Giuseppe Perelli, and Loredana Sorrentino, *"Cycle Detection in Computation Tree Logic"*, *GandALF 2016*, *EPTCS* **226**, pp. 164–177, 2016, DOI `10.4204/EPTCS.226.12` (`arXiv:1609.04095`; journal version *Information and Computation* **262**, pp. 265–279, 2018, DOI `10.1016/j.ic.2018.09.007`).
- **Verbatim open problem (Section 4, following Theorem 6; also p. 27 of the authors' *Information and Computation* 2018 submission):**
  > "Unfortunately, the same idea cannot be exploited for the verification of the universal looping quantifiers $\mathrm{A}^{\circlearrowleft} \psi$, as we have to check the property $\psi$ on all cycle paths and not only on those that are simple. At the moment, it is left open whether a 2EXPTIME satisfiability procedure for the whole $\mathrm{CTL}^{\star}_{\circlearrowleft}$ logic exists."
- **Answer:** **Yes.** Satisfiability for full $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ ($\mathrm{CTL}^{\star}_{\circlearrowleft}$) is **`2EXPTIME`-complete**, closing the gap between the paper's `2EXPTIME` lower bound and `3EXPTIME` upper bound (Theorem 6). Throughout this proof, $\mathrm{C}_{\mathrm{E}}\psi, \mathrm{C}_{\mathrm{A}}\psi$ denote $\mathrm{E}^{\circlearrowleft}\psi, \mathrm{A}^{\circlearrowleft}\psi$, and $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ denotes $\mathrm{CTL}^{\star}_{\circlearrowleft}$.

---

## 1. Key Idea: Eliminating Universal Projection via a Safety Summary Automaton

In Section 4 (Theorem 6) of Fontaine et al. (2016), universal cycle quantifiers $\mathrm{C}_{\mathrm{A}}\psi \equiv \neg \mathrm{C}_{\mathrm{E}}\neg\psi$ are checked by marking a single node with a fresh proposition $\#$, converting a two-way alternating automaton $\mathcal{A}^{\#}_{\mathrm{C}_{\mathrm{E}}\neg\psi}$ (size $2^{O(|\psi|)}$) to a one-way nondeterministic parity automaton (size $2^{2^{O(|\psi|)}}$), and then applying universal projection $\Pi_{\#}^{\forall}$, which complements a doubly exponential nondeterministic automaton and incurs a third exponential (`3EXPTIME`).

Here we eliminate both the marker $\#$ and universal projection entirely. On any tree with non-crossing back edges $T$, the unique entry/exit property of subtrees (Lemma 1) decomposes every finite track — and hence every cycle through every node $u$ — into four compositional finite-path summary relations $(D_u, K_u, F_u, L_u)$ over the Vardi–Wolper nondeterministic Büchi word automaton $\mathcal{N}_{\neg\psi}$ (of state count $S = 2^{O(|\psi|)}$). Instead of guessing a single cycle from a marked node, a **one-way nondeterministic safety tree automaton** $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ of size $2^{O(S^2 + |\varphi|)} = 2^{2^{O(|\varphi|)}}$ and index $1$ guesses over-approximating summaries at every node, enforces purely local closure rules (1)–(4), and forbids accepting cycle summaries at nodes labeled $\mathrm{C}_{\mathrm{A}}\psi$ (rule (5)).

Because $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ is pure safety (every infinite run obeying its transitions accepts), intersecting its product $\mathcal{P}_2$ (size $2^{2^{O(|\varphi|)}}$, index $1$) with the one-way nondeterminization $\mathcal{P}_1$ of the remaining two-way alternating parity automaton $\mathcal{A}'_{\mathrm{base}}$ (size $2^{O(|\varphi|)}$, fixed index $d = 3$) adds **zero** acceptance-condition blowup. The resulting one-way nondeterministic parity tree automaton $\mathcal{P} = \mathcal{P}_1 \times \mathcal{P}_2$ has $N = 2^{2^{O(|\varphi|)}}$ states and priority index $c = 2^{O(|\varphi|)}$, yielding emptiness time $O(|V_G|^{O(c)}) = 2^{2^{O(|\varphi|)}} \in \mathbf{2EXPTIME}$.

---

## 2. Main Theorem

**Theorem.** *The satisfiability problem for full $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ is **`2EXPTIME`-complete**.*

The `2EXPTIME` lower bound follows immediately from $\mathrm{CTL}^*$ satisfiability (Vardi and Stockmeyer, 1985; Emerson and Jutla, 1988). The remainder of this proof establishes the `2EXPTIME` upper bound.

---

## 3. Preliminaries and Tree Representations

Recall from Sections 2 and 3 of Fontaine et al. (2016) (Definitions 1–3, Definitions 5–6, Proposition 1):
- A Kripke structure is $\mathcal{K} = (\mathrm{AP}, W, R, L, w_0)$ with left-total transition relation $R \subseteq W \times W$. A **path** is an infinite sequence $\pi \in W^\omega$ with $(\pi_i, \pi_{i+1}) \in R$ for all $i \in \mathbb{N}$; a **cycle** starting at $w$ is a path $\pi$ with $\pi_0 = w$ such that for every $i \in \mathbb{N}$ there exists $j > i$ with $\pi_j = w$. Write $\mathrm{Cyc}_{\mathcal{K}}(w)$ for the set of cycles starting at $w$. A **track** is a finite nonempty prefix of a path.
- $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ extends $\mathrm{CTL}^*$ with state formulas $\mathrm{C}_{\mathrm{E}}\psi$ (there exists $\pi \in \mathrm{Cyc}_{\mathcal{K}}(w)$ with $\mathcal{K}, \pi, 0 \models \psi$) and $\mathrm{C}_{\mathrm{A}}\psi$ (for all $\pi \in \mathrm{Cyc}_{\mathcal{K}}(w)$, $\mathcal{K}, \pi, 0 \models \psi$).
- By convention, for an LTL formula $\psi$, let $\mathcal{N}_\psi = (2^{\mathrm{AP}^\star}, Q, \delta, Q_I, F)$ denote the Vardi–Wolper nondeterministic Büchi word automaton for $\psi$ over $\mathrm{AP}^\star$ (Vardi and Wolper, 1986), with $|Q| = 2^{O(|\psi|)}$. An infinite word $\sigma_0 \sigma_1 \cdots$ is accepted iff there exists a run $q_0, q_1, \dots$ with $q_0 \in Q_I$, $q_{i+1} \in \delta(q_i, \sigma_i)$ for all $i \ge 0$, and $q_i \in F$ for infinitely many $i \ge 1$ (equivalently, infinitely many $i \ge 0$).

### 3.1 Double-Negation Normalization and Dual-Closed Subformulas

Let $\varphi$ be an input $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ state formula over finite atomic propositions $\mathrm{AP}$. First normalize $\varphi$ to an equivalent formula $\varphi_0$ by repeatedly replacing every subformula (state or path) of the form $\neg\neg\theta$ with $\theta$ until no $\neg\neg$ subformula remains. Clearly $|\varphi_0| \le |\varphi|$, $\varphi_0$ is equivalent to $\varphi$, and $\varphi_0$ can be computed in linear time.

For any path formula $\theta$ with no leading $\neg\neg$, define $\mathrm{neg}(\neg\gamma) := \gamma$ and $\mathrm{neg}(\gamma) := \neg\gamma$ when $\gamma$ does not start with $\neg$. Then $\mathrm{neg}$ preserves the absence of leading $\neg\neg$, satisfies $\mathrm{neg}(\mathrm{neg}(\theta)) = \theta$, satisfies $|\mathrm{neg}(\theta)| \le |\theta| + 1$, and preserves quantifier nesting depth.

Let $\mathrm{Sub}_Q(\varphi_0)$ be the set of all state subformulas of $\varphi_0$ of the form $\mathrm{E}\psi, \mathrm{A}\psi, \mathrm{C}_{\mathrm{E}}\psi, \mathrm{C}_{\mathrm{A}}\psi$. On any formula $\eta = \mathrm{Q}\psi$ with $\mathrm{Q} \in \{\mathrm{E}, \mathrm{A}, \mathrm{C}_{\mathrm{E}}, \mathrm{C}_{\mathrm{A}}\}$ and $\psi$ having no leading $\neg\neg$, define the quantifier dual
$$\overline{\mathrm{E}\psi} := \mathrm{A}\,\mathrm{neg}(\psi), \qquad \overline{\mathrm{A}\psi} := \mathrm{E}\,\mathrm{neg}(\psi), \qquad \overline{\mathrm{C}_{\mathrm{E}}\psi} := \mathrm{C}_{\mathrm{A}}\,\mathrm{neg}(\psi), \qquad \overline{\mathrm{C}_{\mathrm{A}}\psi} := \mathrm{C}_{\mathrm{E}}\,\mathrm{neg}(\psi).$$
Then $\eta \mapsto \overline{\eta}$ is a strict involution ($\overline{\overline{\eta}} = \eta$), satisfies $\overline{\eta} \equiv \neg\eta$, preserves quantifier nesting depth $\mathrm{qd}(\overline{\eta}) = \mathrm{qd}(\eta)$, and satisfies $|\overline{\eta}| \le |\eta| + 1 \le |\varphi| + 1$. Set
$$\mathrm{Sub}_Q^\neg(\varphi_0) := \mathrm{Sub}_Q(\varphi_0) \cup \{\overline{\eta} : \eta \in \mathrm{Sub}_Q(\varphi_0)\}, \qquad \mathrm{AP}^\star := \mathrm{AP} \cup \mathrm{Sub}_Q^\neg(\varphi_0), \qquad \Sigma^\star := 2^{\mathrm{AP}^\star \cup \{\mathrm{new}, \uparrow\}}.$$
Then $|\mathrm{Sub}_Q^\neg(\varphi_0)| \le 2|\mathrm{Sub}_Q(\varphi_0)| \le 2|\varphi|$, $|\mathrm{AP}^\star| = O(|\varphi|)$ (restricting $\mathrm{AP}$ to propositions occurring in $\varphi_0$), and $|\Sigma^\star| = 2^{O(|\varphi|)}$. For every $\mathrm{Q}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$, every maximal atomic or quantified state subformula of $\psi$ lies in $\mathrm{AP} \cup \mathrm{Sub}_Q(\varphi_0) \subseteq \mathrm{AP}^\star$, so $\psi$ is read as an LTL formula over $\mathrm{AP}^\star$ (keeping Boolean connectives $\neg, \wedge, \vee$ as LTL connectives).

### 3.2 Well-Formed Tree Representations and Unique Entry/Exit

A **well-formed tree representation** $T = (V, E_0, \lambda, \varepsilon)$ over $\Sigma^\star$ is a rooted (at most countably branching, possibly infinite) tree $(V, E_0)$ with root $\varepsilon$ and labeling $\lambda : V \to \Sigma^\star$ satisfying:
- **(T1)** $\mathrm{new} \notin \lambda(\varepsilon)$ and $\uparrow \notin \lambda(\varepsilon)$;
- **(T2)** every child $v$ of $\varepsilon$ satisfies $\mathrm{new} \in \lambda(v)$;
- **(T3)** every node $u \in V$ has at least one child $v$ with $\mathrm{new} \in \lambda(v)$;
- **(T4)** at every node $u \in V$, $\eta \in \lambda(u) \iff \overline{\eta} \notin \lambda(u)$ for every $\eta \in \mathrm{Sub}_Q^\neg(\varphi_0)$, and at the root $\varepsilon$, $\varphi_0$ holds as a Boolean formula over $\mathrm{AP} \cup \mathrm{Sub}_Q(\varphi_0)$.

For every non-root node $u \in V \setminus \{\varepsilon\}$, condition (T2) guarantees a unique nearest ancestor $a_u \in V \setminus \{\varepsilon\}$ with $\mathrm{new} \in \lambda(a_u)$ (possibly $a_u = u$); define $\mathrm{anc}(u)$ to be the parent of $a_u$ in $(V, E_0)$. A child $v$ of $u$ is called a **`new`-child** if $\mathrm{new} \in \lambda(v)$ (so $\mathrm{anc}(v) = u$), and a **`cyc`-child** otherwise (so $u \neq \varepsilon$ by (T2) and $\mathrm{anc}(v) = \mathrm{anc}(u)$).

Associate to $T$ the Kripke structure $\mathcal{K}_T := (\mathrm{AP}, V, R_T, \lambda|_{\mathrm{AP}}, \varepsilon)$, where
$$R_T := E_0 \cup \{(u, \mathrm{anc}(u)) : u \in V \setminus \{\varepsilon\},\ \uparrow \in \lambda(u)\}.$$
By (T3), $R_T$ is left-total; every edge in $E_0$ is a **forward edge**, and every edge $(u, \mathrm{anc}(u))$ with $\uparrow \in \lambda(u)$ is a **back edge**. Moreover, $R_T$ is irreflexive (forward edges go to strict children; back edges go to strict ancestors) and $\mathcal{K}_T$ is a tree with back edges in the sense of Definition 5 of Fontaine et al. (2016). For $v \in V$, let $\mathrm{sub}(v)$ denote the set of all descendants of $v$ in $(V, E_0)$, including $v$ itself.

**Lemma 1 (Unique exit and entry of subtrees).** *For every non-root node $v \in V \setminus \{\varepsilon\}$ with parent $u$:*
1. *Every edge $(x, y) \in R_T$ with $x \in \mathrm{sub}(v)$ and $y \notin \mathrm{sub}(v)$ is a back edge with $y = \mathrm{anc}(v)$.*
2. *Every edge $(x, y) \in R_T$ with $x \notin \mathrm{sub}(v)$ and $y \in \mathrm{sub}(v)$ is the forward edge $(u, v)$.*

*Proof.* (1) Every forward edge from $x \in \mathrm{sub}(v)$ lands in $\mathrm{sub}(v)$, so $(x, y)$ must be a back edge with $\uparrow \in \lambda(x)$ and $y = \mathrm{anc}(x)$. If $x$ had an ancestor $w \in \mathrm{sub}(v) \setminus \{v\}$ with $\mathrm{new} \in \lambda(w)$, then $\mathrm{anc}(x)$ would be the parent of the nearest such $w$, which lies in $\mathrm{sub}(v)$, contradicting $y \notin \mathrm{sub}(v)$. Hence $a_x = a_v$, so $y = \mathrm{anc}(x) = \mathrm{anc}(v)$.
(2) Back edges only lead to strict ancestors, so no back edge can enter $\mathrm{sub}(v)$ from outside $\mathrm{sub}(v)$. The only forward edge entering $\mathrm{sub}(v)$ from outside is $(u, v)$. $\square$

### 3.3 Tree-Like Unwinding and the $k \ge 1$ Convention

In Definition 6 of Fontaine et al. (2016), the text defines a state $v^\bullet (v_1, \mathrm{new})(v_2, \mathrm{cyc}) \cdots (v_k, \mathrm{cyc})$ to admit $v^\bullet$ as its initial cycle state with $k \ge 2$, which omits single-step back edges $(w, \mathrm{new}) \to \varepsilon$ that are explicitly drawn in Figure 2 of the same paper (and under literal $k \ge 2$, on the $1$-state self-loop model $\mathcal{K} = (\{w\}, \{(w, w)\}, L, w)$ the root $\varepsilon$ receives zero incoming back edges anywhere in $\mathcal{U}_{\mathcal{K}}$, contradicting $\mathcal{K}, w \models \mathrm{C}_{\mathrm{E}}\top$ and Proposition 1). Using the intended $k \ge 1$, every Kripke model $\mathcal{K} = (\mathrm{AP}, W, R, L, w_0)$ has a tree-like unwinding $\mathcal{U}_{\mathcal{K}}$ whose associated tree $T_{\mathcal{K}}$ — enriched at every node $u$ with the full dual-closed truth labeling
$$\lambda(u) \cap \mathrm{Sub}_Q^\neg(\varphi_0) := \{\eta \in \mathrm{Sub}_Q^\neg(\varphi_0) : \mathcal{U}_{\mathcal{K}}, u \models \eta\}$$
— is a well-formed tree representation satisfying $\mathcal{K}_{T_{\mathcal{K}}} = \mathcal{U}_{\mathcal{K}}$ (conditions (T1)–(T3) hold by left-totality of $R$ and the definition of $\mathcal{U}_{\mathcal{K}}$; condition (T4) holds because $\overline{\eta} \equiv \neg\eta$ and $\mathcal{K} \models \varphi_0 \iff \mathcal{U}_{\mathcal{K}} \models \varphi_0$ by Proposition 1 of Fontaine et al., 2016).

Furthermore, $\mathcal{U}_{\mathcal{K}}$ satisfies a direct excursion decomposition (without invoking Proposition 2 of Fontaine et al., 2016): for any node $w^\bullet$ of $\mathcal{U}_{\mathcal{K}}$ with projection $\mathrm{pr}(w^\bullet) = w$ and any cycle $\pi \in \mathrm{Cyc}_{\mathcal{K}}(w)$, decompose $\pi$ into maximal consecutive runs of $w$ separated by maximal nonempty excursions in $(W \setminus \{w\})^+$ (plus a possible trailing $w^\omega$). For each finite block $w^m \cdot u_1 \cdots u_r \cdot w$ ($m \ge 1$, $r \ge 1$, $u_1, \dots, u_r \in W \setminus \{w\}$), write $m = 2q + s$ with $q := \lfloor (m - 1)/2 \rfloor \ge 0$ and $s \in \{1, 2\}$, and lift the prefix $w^m \cdot u_1 \cdots u_r$ (returning to $w^\bullet$ at total length $m + r$) as follows:
- first take $q$ copies of the length-$2$ loop $w^\bullet \to w^\bullet (w, \mathrm{new}) \to w^\bullet$ (if $q \ge 1$, then $m \ge 3$ so $(w, w) \in R$; the return is a back edge valid under $k \ge 1$ since $\mathrm{pr}(w^\bullet) = w$; total length $2q$, projecting to $w^{2q}$ before returning to $w^\bullet$);
- if $s = 1$, follow with $w^\bullet \to w^\bullet (u_1, \mathrm{new}) \to w^\bullet (u_1, \mathrm{new})(u_2, \mathrm{cyc}) \cdots (u_r, \mathrm{cyc}) \to w^\bullet$ (length $r + 1$, projecting to $w \cdot u_1 \cdots u_r$ before returning to $w^\bullet$; when $r = 1$ this is $w^\bullet \to w^\bullet (u_1, \mathrm{new}) \to w^\bullet$ under $k \ge 1$, and when $r \ge 2$ each intermediate step is a forward `cyc`-edge because $u_j \neq w = \mathrm{pr}(w^\bullet)$, while the final step is a back edge because $(u_r, w) \in R$ and $\mathrm{pr}(w^\bullet) = w$);
- if $s = 2$ (so $m \ge 2$ and $(w, w) \in R$), follow with $w^\bullet \to w^\bullet (w, \mathrm{new}) \to w^\bullet (w, \mathrm{new})(u_1, \mathrm{cyc}) \cdots (u_r, \mathrm{cyc}) \to w^\bullet$ (length $r + 2$, projecting to $w \cdot w \cdot u_1 \cdots u_r$ before returning to $w^\bullet$; valid under $k \ge 1$ because $w^\bullet(w, \mathrm{new})$ has initial cycle state $w^\bullet$ with $\mathrm{pr}(w^\bullet) = w \neq u_j$ for all $1 \le j \le r$, so each $u_j$ yields a forward `cyc`-edge and $(u_r, w) \in R$ yields the closing back edge).

If $\pi$ ends in a trailing $w^\omega$ (so $(w, w) \in R$), append infinitely many copies of $w^\bullet \to w^\bullet (w, \mathrm{new}) \to w^\bullet$ (projecting to $w^\omega$ and returning to $w^\bullet$ at every even step). Concatenating these lifted blocks yields a cycle $\pi^\bullet \in \mathrm{Cyc}_{\mathcal{U}_{\mathcal{K}}}(w^\bullet)$ satisfying $\mathrm{pr}(\pi^\bullet)_i = \pi_i$ for every $i \in \mathbb{N}$ (hence the exact same $\mathrm{AP}$- and $\mathrm{AP}^\star$-labeling as $\pi$, by Proposition 1 of Fontaine et al., 2016) that leaves $w^\bullet$ on every excursion via a `new`-child and remains strictly in `cyc`-descendants until returning to $w^\bullet$ via a back edge.

---

## 4. Index-1 Safety Summary Automaton $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$

Fix any formula $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$, and let $\mathcal{N}_{\neg\psi} = (2^{\mathrm{AP}^\star}, Q, \delta, Q_I, F)$ be the Vardi–Wolper nondeterministic Büchi word automaton for $\neg\psi$ over $\mathrm{AP}^\star$, with $S := |Q| = 2^{O(|\psi|)} = 2^{O(|\varphi|)}$.

Define the summary semiring $\mathcal{M} := 2^{Q \times Q \times \{0, 1\}}$ with:
- identity $I := \{(q, q, 0) : q \in Q\}$;
- composition $A \circ B := \{(q_1, q_3, b_1 \vee b_2) : (q_1, q_2, b_1) \in A,\ (q_2, q_3, b_2) \in B\}$ (note $\circ$ is associative with identity $I$ and distributes over $\cup$);
- node step relation $\mathrm{step}(u) := \{(q, q', \mathbf{1}[q' \in F]) : q' \in \delta(q, \lambda(u) \cap \mathrm{AP}^\star)\}$.

By induction on $m \ge 1$, for any finite track $x_0 x_1 \cdots x_m$ in $\mathcal{K}_T$, the product $\mathrm{step}(x_0) \circ \cdots \circ \mathrm{step}(x_{m-1})$ contains $(q_0, q_m, b)$ iff there exists a run segment $q_0, q_1, \dots, q_m$ of $\mathcal{N}_{\neg\psi}$ along $(\lambda(x_0) \cap \mathrm{AP}^\star) \cdots (\lambda(x_{m-1}) \cap \mathrm{AP}^\star)$ such that $b = 1 \iff \exists i \in \{1, \dots, m\}.\ q_i \in F$.

For every node $u \in V$ of a well-formed tree $T$, define the four true summary sets in $\mathcal{M}$:
- $D^*_u$: triples realized by finite tracks $u = x_0 \to \cdots \to x_m = \mathrm{anc}(u)$ ($m \ge 1$) with $x_0, \dots, x_{m-1} \in \mathrm{sub}(u)$ (set $D^*_\varepsilon := \emptyset$);
- $K^*_u$: triples realized by finite tracks $u = x_0 \to \cdots \to x_m = u$ ($m \ge 1$, hence $m \ge 2$ by irreflexivity of $R_T$) with $x_0, \dots, x_m \in \mathrm{sub}(u)$;
- $F^*_u$: triples realized by arbitrary finite tracks $\mathrm{anc}(u) = x_0 \to \cdots \to x_m = u$ ($m \ge 1$) in $\mathcal{K}_T$ (set $F^*_\varepsilon := \emptyset$);
- $L^*_u$: triples realized by arbitrary finite tracks $u = x_0 \to \cdots \to x_m = u$ ($m \ge 1$, hence $m \ge 2$ by irreflexivity of $R_T$) in $\mathcal{K}_T$.

**Lemma 2 (Exact cycle characterization, valid on infinite trees).** *For every node $w \in V$, $\mathcal{K}_T, w \models \mathrm{C}_{\mathrm{E}}\neg\psi$ if and only if there exist $q_0 \in Q_I$ and $q \in Q$ such that $(q_0, q, b) \in I \cup L^*_w$ for some $b \in \{0, 1\}$ and $(q, q, 1) \in L^*_w$.*

*Proof.* ($\Rightarrow$) Let $\pi \in \mathrm{Cyc}_{\mathcal{K}_T}(w)$ admit an accepting run $q_0, q_1, \dots$ of $\mathcal{N}_{\neg\psi}$ with $q_0 \in Q_I$. Let $0 = i_0 < i_1 < i_2 < \cdots$ be the indices with $\pi_{i_k} = w$. Since $Q$ is finite, some $q \in Q$ satisfies $q_{i_k} = q$ for infinitely many $k$. Pick $k_1$ with $q_{i_{k_1}} = q$: if $k_1 = 0$ then $(q_0, q, 0) \in I$, and if $k_1 \ge 1$ then $\pi_0 \cdots \pi_{i_{k_1}}$ witnesses $(q_0, q, b) \in L^*_w$ for some $b \in \{0, 1\}$. Next pick $j > i_{k_1}$ with $q_j \in F$, and pick $k_2 > k_1$ with $i_{k_2} \ge j$ and $q_{i_{k_2}} = q$. Then the track $\pi_{i_{k_1}} \cdots \pi_{i_{k_2}}$ (length $i_{k_2} - i_{k_1} \ge 1$, with $i_{k_1} < j \le i_{k_2}$ and $q_j \in F$) witnesses $(q, q, 1) \in L^*_w$.

($\Leftarrow$) Take either the empty prefix (if $(q_0, q, 0) \in I$) or a finite track $\alpha : w \to^+ w$ witnessing $(q_0, q, b) \in L^*_w$, together with a finite track $\beta : w \to^+ w$ witnessing $(q, q, 1) \in L^*_w$. The infinite path $\alpha \cdot \beta^\omega$ belongs to $\mathrm{Cyc}_{\mathcal{K}_T}(w)$ and admits an accepting run of $\mathcal{N}_{\neg\psi}$ starting at $q_0 \in Q_I$ and visiting $F$ at least once inside every copy of $\beta$. $\square$

Consider the **local summary rules** on an assignment $u \mapsto (D_u, K_u, F_u, L_u) \in \mathcal{M}^4$ satisfying $D_\varepsilon = F_\varepsilon = \emptyset$:
1. **(Back-edge base)** For every $u \in V \setminus \{\varepsilon\}$, if $\uparrow \in \lambda(u)$ then $\mathrm{step}(u) \subseteq D_u$.
2. **(`new`-child rule)** For every $u \in V$ and every `new`-child $v$ of $u$:
   $$\mathrm{step}(u) \circ D_v \subseteq K_u \qquad \text{and} \qquad (I \cup L_u) \circ \mathrm{step}(u) \circ (I \cup K_v) \subseteq F_v.$$
3. **(`cyc`-child rule)** For every $u \in V \setminus \{\varepsilon\}$ and every `cyc`-child $v$ of $u$:
   $$\mathrm{step}(u) \circ D_v \subseteq D_u \qquad \text{and} \qquad F_u \circ \mathrm{step}(u) \circ (I \cup K_v) \subseteq F_v.$$
4. **(Local closure)** For every $u \in V$:
   $$K_u \circ K_u \subseteq K_u,\qquad K_u \circ D_u \subseteq D_u,\qquad K_u \subseteq L_u,\qquad D_u \circ F_u \subseteq L_u,\qquad L_u \circ L_u \subseteq L_u.$$
5. **(Acceptance check)** For every $u \in V$, if $\mathrm{C}_{\mathrm{A}}\psi \in \lambda(u)$, then there do **not** exist $q_0 \in Q_I$, $q \in Q$, and $b \in \{0, 1\}$ with $(q_0, q, b) \in I \cup L_u$ and $(q, q, 1) \in L_u$.

**Lemma 3 (Soundness and completeness of rules (1)–(5)).** *For every well-formed tree $T$ and every $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$,*
$$\bigl(\forall u \in V.\ \mathrm{C}_{\mathrm{A}}\psi \in \lambda(u) \implies \mathcal{K}_T, u \models \mathrm{C}_{\mathrm{A}}\psi\bigr)$$
*holds **if and only if** there exists an assignment $u \mapsto (D_u, K_u, F_u, L_u) \in \mathcal{M}^4$ with $D_\varepsilon = F_\varepsilon = \emptyset$ satisfying rules (1)–(5).*

*Proof.* ($\Rightarrow$) Take $(D^*_u, K^*_u, F^*_u, L^*_u)$. Rules (1)–(4) follow immediately by concatenating witnessing finite tracks (recalling $\mathrm{anc}(v) = u$ for a `new`-child $v$ of $u$, $\mathrm{anc}(v) = \mathrm{anc}(u)$ for a `cyc`-child $v$ of $u$, and $D^*_\varepsilon = F^*_\varepsilon = \emptyset$, which makes $K^*_\varepsilon \circ D^*_\varepsilon \subseteq D^*_\varepsilon$ and $D^*_\varepsilon \circ F^*_\varepsilon \subseteq L^*_\varepsilon$ vacuous). Rule (5) follows from Lemma 2 because $\mathcal{K}_T, u \models \mathrm{C}_{\mathrm{A}}\psi \iff \mathcal{K}_T, u \not\models \mathrm{C}_{\mathrm{E}}\neg\psi$.

($\Leftarrow$) Let $(D, K, F, L)$ satisfy (1)–(5). We prove that $D^*_u \subseteq D_u$, $K^*_u \subseteq K_u$, $F^*_u \subseteq F_u$, and $L^*_u \subseteq L_u$ for every $u \in V$ by **strong induction lexicographically on $(m, \mathrm{rank})$**, where $m \ge 1$ is the length of the witnessing finite track, and we assign $\mathrm{rank} = 0$ to $D^*, K^*, F^*$ and $\mathrm{rank} = 1$ to $L^*$ (this requires no finiteness assumption on $T$, since every track is finite):

- **$D^*_u$ ($\mathrm{rank} = 0$; $u = x_0 \to \cdots \to x_m = \mathrm{anc}(u)$, $u \neq \varepsilon$, $x_0, \dots, x_{m-1} \in \mathrm{sub}(u)$):**
  If $m = 1$, then $(u, \mathrm{anc}(u))$ is a back edge, so $\uparrow \in \lambda(u)$ and rule (1) yields $\mathrm{step}(u) \subseteq D_u$.
  If $m \ge 2$, then $x_1 \neq \mathrm{anc}(u)$ (as $\mathrm{anc}(u) \notin \mathrm{sub}(u)$), so $x_1 = v$ is a child of $u$. Let $j \in \{2, \dots, m\}$ be the first index after $1$ with $x_j \notin \mathrm{sub}(v)$. By Lemma 1(1), $x_j = \mathrm{anc}(v)$.
  - If $v$ is a `new`-child of $u$, then $x_j = u \neq \mathrm{anc}(u)$, so $j < m$. The track $x_1 \cdots x_j$ has length $j - 1 < m$ and defines a triple in $D^*_v \subseteq D_v$ by IH, so $x_0 \cdots x_j$ lands in $\mathrm{step}(u) \circ D_v \subseteq K_u$ by (2). The suffix $x_j \cdots x_m$ has length $m - j < m$ and lands in $D^*_u \subseteq D_u$ by IH. Rule (4) ($K_u \circ D_u \subseteq D_u$) yields the claim.
  - If $v$ is a `cyc`-child of $u$, then $x_j = \mathrm{anc}(u) \notin \mathrm{sub}(u)$, forcing $j = m$. The track $x_1 \cdots x_m$ has length $m - 1 < m$ and lands in $D^*_v \subseteq D_v$ by IH, so $x_0 \cdots x_m$ lands in $\mathrm{step}(u) \circ D_v \subseteq D_u$ by (3).

- **$K^*_u$ ($\mathrm{rank} = 0$; $u = x_0 \to \cdots \to x_m = u$, $m \ge 2$, $x_0, \dots, x_m \in \mathrm{sub}(u)$):**
  Since $R_T$ is irreflexive and back edges from $u$ leave $\mathrm{sub}(u)$, $x_1 = v$ is a child of $u$. Let $j \in \{2, \dots, m\}$ be the first index after $1$ with $x_j \notin \mathrm{sub}(v)$; by Lemma 1(1), $x_j = \mathrm{anc}(v)$. Since $x_j \in \mathrm{sub}(u)$, $v$ cannot be a `cyc`-child (whose $\mathrm{anc}(v) = \mathrm{anc}(u) \notin \mathrm{sub}(u)$), so $v$ is a `new`-child and $x_j = u$. By IH, $x_1 \cdots x_j$ (length $j - 1 < m$) lands in $D^*_v \subseteq D_v$, so $x_0 \cdots x_j$ lands in $\mathrm{step}(u) \circ D_v \subseteq K_u$ by (2). If $j = m$ we are done; if $j < m$, $x_j \cdots x_m$ (length $m - j < m$) lands in $K^*_u \subseteq K_u$ by IH, and rule (4) ($K_u \circ K_u \subseteq K_u$) yields the claim.

- **$F^*_v$ ($\mathrm{rank} = 0$; $\mathrm{anc}(v) = x_0 \to \cdots \to x_m = v$, $v \neq \varepsilon$ with parent $u$):**
  Since $x_0 = \mathrm{anc}(v) \notin \mathrm{sub}(v)$ and $x_m = v \in \mathrm{sub}(v)$, let $j \in \{0, \dots, m - 1\}$ be the **last** index with $x_j \notin \mathrm{sub}(v)$. By Lemma 1(2), $x_j = u$ and $x_{j+1} = v$. The suffix $x_{j+1} \cdots x_m$ stays in $\mathrm{sub}(v)$ and has length $m - j - 1 < m$, so it contributes $I$ (if $j + 1 = m$) or lies in $K^*_v \subseteq K_v$ by IH (if $j + 1 < m$).
  - If $v$ is a `new`-child of $u$, then $\mathrm{anc}(v) = u$, so the prefix $x_0 \cdots x_j$ (length $j < m$) contributes $I$ (if $j = 0$) or lies in $L^*_u \subseteq L_u$ by IH (if $j \ge 1$). Rule (2) yields $(I \cup L_u) \circ \mathrm{step}(u) \circ (I \cup K_v) \subseteq F_v$.
  - If $v$ is a `cyc`-child of $u$, then $\mathrm{anc}(v) = \mathrm{anc}(u) \neq u = x_j$, so $j \ge 1$ and the prefix $x_0 \cdots x_j$ (length $j < m$) lies in $F^*_u \subseteq F_u$ by IH. Rule (3) yields $F_u \circ \mathrm{step}(u) \circ (I \cup K_v) \subseteq F_v$.

- **$L^*_u$ ($\mathrm{rank} = 1$; $u = x_0 \to \cdots \to x_m = u$, $m \ge 2$):**
  If $x_0, \dots, x_m \in \mathrm{sub}(u)$, the track witnesses a triple in $K^*_u$; since $(m, 0) < (m, 1)$, IH gives $K^*_u \subseteq K_u$, and rule (4) gives $K_u \subseteq L_u$.
  Otherwise, some node of the track lies outside $\mathrm{sub}(u)$ (forcing $u \neq \varepsilon$). Let $j \in \{1, \dots, m - 1\}$ be the first index with $x_j \notin \mathrm{sub}(u)$; by Lemma 1(1), $x_j = \mathrm{anc}(u)$. Let $r \in \{j + 1, \dots, m\}$ be the first index after $j$ with $x_r = u$. The prefix $x_0 \cdots x_j$ (length $j < m$) lands in $D^*_u \subseteq D_u$ by IH, and the segment $x_j \cdots x_r$ (length $r - j < m$) lands in $F^*_u \subseteq F_u$ by IH, so $x_0 \cdots x_r$ lands in $D_u \circ F_u \subseteq L_u$ by (4). If $r = m$ we are done; if $r < m$, the suffix $x_r \cdots x_m$ (length $m - r < m$) lands in $L^*_u \subseteq L_u$ by IH, and rule (4) ($L_u \circ L_u \subseteq L_u$) yields the claim.

In particular, $L^*_u \subseteq L_u$ for every $u \in V$. By rule (5) and Lemma 2, every node $u \in V$ with $\mathrm{C}_{\mathrm{A}}\psi \in \lambda(u)$ satisfies $\mathcal{K}_T, u \models \mathrm{C}_{\mathrm{A}}\psi$. $\square$

---

## 5. Base Two-Way Automaton, Degree Bound, and LCRS Encoding

### 5.1 Symmetric Two-Way Alternating Parity Automaton $\mathcal{A}_{\mathrm{base}}$

Build a symmetric two-way alternating max-parity tree automaton $\mathcal{A}_{\mathrm{base}}$ over $\Sigma^\star$ with priorities in $\{0, 1, 2\}$ (index $d = 3$) as the conjunction of one component automaton $\mathcal{A}_\eta$ for **every** formula $\eta \in \mathrm{Sub}_Q^\neg(\varphi_0)$ of the form $\mathrm{E}\psi$, $\mathrm{A}\psi$, or $\mathrm{C}_{\mathrm{E}}\psi$ (launched simultaneously from a single root state $q_{\mathrm{root}}$ of priority $0$ via $\delta_{\mathrm{base}}(q_{\mathrm{root}}, \sigma) := \bigwedge_\eta (\varepsilon, q_{I,\eta}^\star)$, where $q_{I,\eta}^\star$ is the initial state of $\mathcal{A}_\eta$; note that every $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$ is handled separately by $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ in Section 5.3):

1. **$\mathcal{A}_{\mathrm{E}\psi}$ for each $\mathrm{E}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$:** Let $\mathcal{N}_\psi = (2^{\mathrm{AP}^\star}, Q, \delta, Q_I, F)$ be the Vardi–Wolper Büchi automaton for $\psi$. States: $\{q_I^\star\} \cup (Q \times \{\downarrow, \uparrow\})$. Max-parity priorities: $2$ on $\{q_I^\star\} \cup (F \times \{\downarrow\})$, and $1$ on $((Q \setminus F) \times \{\downarrow\}) \cup (Q \times \{\uparrow\})$. Transitions:
   - $\delta^\star(q_I^\star, \sigma) := (\Box, q_I^\star) \wedge \bigvee_{q \in Q_I} (\varepsilon, (q, \downarrow))$ if $\mathrm{E}\psi \in \sigma$, else $(\Box, q_I^\star)$;
   - $\delta^\star((q, \downarrow), \sigma) := \bigvee_{p \in \delta(q, \sigma \cap \mathrm{AP}^\star)} \bigl((\Diamond, (p, \downarrow)) \vee \uparrow_{\mathrm{E}}(p)\bigr)$, where $\uparrow_{\mathrm{E}}(p) := (\varepsilon, (p, \uparrow))$ if $\uparrow \in \sigma$, else $\mathsf{false}$;
   - $\delta^\star((q, \uparrow), \sigma) := (\uparrow, (q, \downarrow))$ if $\mathrm{new} \in \sigma$, else $(\uparrow, (q, \uparrow))$.

   *Correctness:* A branch starting in $(q, \downarrow)$ simulates a path of $\mathcal{K}_T$ (each upward segment in $Q \times \{\uparrow\}$ terminates at the nearest `new`-ancestor, which always exists by (T2), stepping up to $\mathrm{anc}(u)$ and resuming in $(p, \downarrow)$). It accepts iff $F \times \{\downarrow\}$ is visited infinitely often.

2. **$\mathcal{A}_{\mathrm{A}\psi}$ for each $\mathrm{A}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$:** Let $\mathcal{N}_{\neg\psi} = (2^{\mathrm{AP}^\star}, Q, \delta, Q_I, F)$ be the Vardi–Wolper Büchi automaton for $\neg\psi$. States: $\{q_I^\star\} \cup (Q \times \{\downarrow, \uparrow\})$. Max-parity priorities: $1$ on $F \times \{\downarrow\}$, and $0$ on $\{q_I^\star\} \cup ((Q \setminus F) \times \{\downarrow\}) \cup (Q \times \{\uparrow\})$. Transitions:
   - $\delta^\star(q_I^\star, \sigma) := (\Box, q_I^\star) \wedge \bigwedge_{q \in Q_I} (\varepsilon, (q, \downarrow))$ if $\mathrm{A}\psi \in \sigma$, else $(\Box, q_I^\star)$;
   - $\delta^\star((q, \downarrow), \sigma) := \bigwedge_{p \in \delta(q, \sigma \cap \mathrm{AP}^\star)} \bigl((\Box, (p, \downarrow)) \wedge \uparrow_{\mathrm{A}}(p)\bigr)$, where $\uparrow_{\mathrm{A}}(p) := (\varepsilon, (p, \uparrow))$ if $\uparrow \in \sigma$, else $\mathsf{true}$;
   - $\delta^\star((q, \uparrow), \sigma) := (\uparrow, (q, \downarrow))$ if $\mathrm{new} \in \sigma$, else $(\uparrow, (q, \uparrow))$.

   *Correctness:* A branch remaining in $q_I^\star$ has max priority $0$ (accepting). A branch entering $(q_0, \downarrow)$ explores a path of $\mathcal{K}_T$ and a run of $\mathcal{N}_{\neg\psi}$ on it (with empty conjunctions evaluating to $\mathsf{true}$); since every upward segment terminates at $\mathrm{anc}(u)$, the branch rejects (max priority $1$ infinitely often) iff the run visits $F$ infinitely often, i.e., iff $\mathcal{K}_T$ admits a path violating $\psi$.

3. **$\mathcal{A}_{\mathrm{C}_{\mathrm{E}}\psi}$ for each $\mathrm{C}_{\mathrm{E}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$:** Let $\mathcal{N}_\psi = (2^{\mathrm{AP}^\star}, Q, \delta, Q_I, F)$ be the Vardi–Wolper Büchi automaton for $\psi$. States: $\{q_I^\star\} \cup (Q \times \{\mathsf{F}, \mathsf{T}\} \times \{\#, \flat, \downarrow, \uparrow\})$. Max-parity priorities: $2$ on $\{q_I^\star\} \cup (Q \times \{\mathsf{T}\} \times \{\#\})$, and $1$ on all other states. Write $\alpha(p, \beta) := \mathsf{T}$ if $p \in F$ and $\beta$ otherwise. Transitions (correcting the minor $\flat \to \downarrow$ typo in the commented-out existential-cycle automaton proof of the GandALF 2016 eprint source, also appearing on p. 28 of the authors' *Information and Computation* 2018 submission PDF):
   - $\delta^\star(q_I^\star, \sigma) := (\Box, q_I^\star) \wedge \bigvee_{q \in Q_I} (\varepsilon, (q, \mathsf{F}, \#))$ if $\mathrm{C}_{\mathrm{E}}\psi \in \sigma$, else $(\Box, q_I^\star)$;
   - $\delta^\star((q, \alpha, \#), \sigma) := \bigvee_{p \in \delta(q, \sigma \cap \mathrm{AP}^\star)} (\Diamond, (p, \alpha(p, \mathsf{F}), \flat))$;
   - $\delta^\star((q, \alpha, \flat), \sigma) := \bigvee_{p \in \delta(q, \sigma \cap \mathrm{AP}^\star)} \bigl((\Diamond, (p, \alpha(p, \alpha), \downarrow)) \vee \uparrow(p)\bigr)$ if $\mathrm{new} \in \sigma$, else $\mathsf{false}$;
   - $\delta^\star((q, \alpha, \downarrow), \sigma) := \bigvee_{p \in \delta(q, \sigma \cap \mathrm{AP}^\star)} \bigl((\Diamond, (p, \alpha(p, \alpha), \downarrow)) \vee \uparrow(p)\bigr)$ if $\mathrm{new} \notin \sigma$, else $\mathsf{false}$;
   - $\delta^\star((q, \alpha, \uparrow), \sigma) := (\uparrow, (q, \alpha, \#))$ if $\mathrm{new} \in \sigma$, else $(\uparrow, (q, \alpha, \uparrow))$;

   where in both the $\flat$ and $\downarrow$ clauses we define explicitly
   $$\uparrow(p) := \begin{cases} (\varepsilon, (p, \alpha(p, \alpha), \uparrow)) & \text{if } \uparrow \in \sigma, \\ \mathsf{false} & \text{otherwise.} \end{cases}$$

   *Soundness:* Suppose a branch enters $(q_0, \mathsf{F}, \#)$ at a node $w \in V$ and accepts. Every visit to flag $\#$ at $w$ forces a move to a `new`-child $v$ of $w$ (flag $\flat$, so $\mathrm{anc}(v) = w$), followed by forward moves strictly within `cyc`-descendants of $v$ (flag $\downarrow$, never entering another `new`-labeled node). The flag can return to $\#$ only via a back edge from some $x \in \mathrm{sub}(v)$ with $\uparrow \in \lambda(x)$; by Lemma 1(1), that back edge lands at $\mathrm{anc}(x) = \mathrm{anc}(v) = w$. Along each excursion from $w$ back to $w$, the memory flag starts reset at $\mathsf{F}$ and records $\mathsf{T}$ iff at least one step lands in $F$ strictly after leaving $w$ (up to and including the return step at $w$). Thus visiting $Q \times \{\mathsf{T}\} \times \{\#\}$ infinitely often guarantees both returning to $w$ infinitely often and visiting $F$ infinitely often, yielding a cycle $\pi \in \mathrm{Cyc}_{\mathcal{K}_T}(w)$ satisfying $\psi$.

   *Completeness (on $\mathcal{U}_{\mathcal{K}}$):* Suppose $\mathcal{U}_{\mathcal{K}}, w^\bullet \models \mathrm{C}_{\mathrm{E}}\psi$, witnessed by a cycle $\pi \in \mathrm{Cyc}_{\mathcal{U}_{\mathcal{K}}}(w^\bullet)$ and an accepting run of $\mathcal{N}_\psi$. By the `new`-then-`cyc` excursion decomposition of Section 3.3 applied to the projected cycle $\mathrm{pr}(\pi) \in \mathrm{Cyc}_{\mathcal{K}}(\mathrm{pr}(w^\bullet))$, there is a cycle $\pi^\bullet \in \mathrm{Cyc}_{\mathcal{U}_{\mathcal{K}}}(w^\bullet)$ with the exact same projection (and hence, by Proposition 1 of Fontaine et al., 2016, the exact same $\mathrm{AP}^\star$-labeling as $\pi$) that leaves $w^\bullet$ on every excursion via a `new`-child and remains strictly in `cyc`-descendants until returning to $w^\bullet$ via a back edge. Following $\pi^\bullet$ and the same accepting run of $\mathcal{N}_\psi$ produces an accepting branch of $\mathcal{A}_{\mathrm{C}_{\mathrm{E}}\psi}$ from $(q_0, \mathsf{F}, \#)$ at $w^\bullet$, because $F$ is visited infinitely often and hence in infinitely many excursions.

Each component has at most $8 \cdot 2^{O(|\psi|)} + 1 = 2^{O(|\varphi|)}$ states, and there are at most $2|\varphi|$ formulas in $\mathrm{Sub}_Q^\neg(\varphi_0)$, so the total state count of $\mathcal{A}_{\mathrm{base}}$ satisfies $S_{\mathrm{base}} = 2^{O(|\varphi|)}$. Note also that the transition graph of $\mathcal{A}_{\mathrm{base}}$ has no $\varepsilon$-cycles: $q_{\mathrm{root}}$ enters a component's $q_I^\star$, which enters $(q, \downarrow)$ or $(q, \mathsf{F}, \#)$ once; $(q, \downarrow)$ enters $(p, \uparrow)$ at most once, which immediately takes an $\uparrow$-move.

### 5.2 Bounded-Degree Model Property

Set the branching-degree bound
$$\Delta := S_{\mathrm{base}} + 1 = 2^{O(|\varphi|)}.$$

**Proposition (Bounded-degree equivalence).** *A formula $\varphi$ is satisfiable if and only if there exists a well-formed tree representation $T'$ over $\Sigma^\star$ of branching degree at most $\Delta$ such that $T'$ is accepted by $\mathcal{A}_{\mathrm{base}}$ and, for every $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$, $T'$ admits an assignment satisfying rules (1)–(5) of Section 4.*

*Proof.* ($\Rightarrow$) Let $\mathcal{K}$ be a model of $\varphi$ (hence of $\varphi_0$), and let $T_{\mathcal{K}}$ be the dual-closed tree representation of $\mathcal{U}_{\mathcal{K}}$ from Section 3.3. By completeness of $\mathcal{A}_{\mathrm{E}\psi}, \mathcal{A}_{\mathrm{A}\psi}, \mathcal{A}_{\mathrm{C}_{\mathrm{E}}\psi}$, $\mathcal{A}_{\mathrm{base}}$ accepts $T_{\mathcal{K}}$. By positional (memoryless) determinacy of parity games on arbitrary (including countably-branching infinite) arenas (Emerson and Jutla, 1991; Zielonka, 1998), Eve has a positional winning strategy $\tau$ in the acceptance game of $\mathcal{A}_{\mathrm{base}}$ on $T_{\mathcal{K}}$.

Construct an ancestor-closed subtree $T'$ of $T_{\mathcal{K}}$ (keeping $\varepsilon$ and preserving all labels on surviving nodes) top-down: at each retained node $u$ and each state $q \in Q_{\mathrm{base}}$ reachable at $u$ under $\tau$, note by inspecting $\mathcal{A}_{\mathrm{E}\psi}, \mathcal{A}_{\mathrm{A}\psi}, \mathcal{A}_{\mathrm{C}_{\mathrm{E}}\psi}$ that $\tau$ triggers at most one $\Diamond$-move from $(u, q)$; retain the single child chosen by that $\Diamond$-move (if any). If none of the retained children of $u$ has $\mathrm{new} \in \lambda(v)$, retain one arbitrary `new`-child of $u$ (exists by (T3) in $T_{\mathcal{K}}$). Then every node of $T'$ has at most $S_{\mathrm{base}} + 1 = \Delta$ children, and $T'$ is well-formed (satisfying (T1)–(T4)). Because $T'$ is ancestor-closed with unchanged `new` and $\uparrow$ labels, every surviving node retains its exact nearest `new`-ancestor and $\mathrm{anc}(u)$, so every finite track in $\mathcal{K}_{T'}$ is also a finite track in $\mathcal{U}_{\mathcal{K}}$. Consequently:
- restricting $\tau$ to $T'$ yields a winning strategy for $\mathcal{A}_{\mathrm{base}}$ on $T'$ (universal $\Box$-moves only drop branches, while every chosen $\Diamond$-move child and every $\uparrow$-ancestor is preserved);
- for every $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$, restricting the true summary assignment $(D^*, K^*, F^*, L^*)$ of $\mathcal{U}_{\mathcal{K}}$ to the vertices of $T'$ yields an assignment satisfying rules (1)–(5) on $T'$ (rules (1)–(4) are purely local over surviving parent–child pairs, and rule (5) holds because $\mathcal{U}_{\mathcal{K}}, u \models \mathrm{C}_{\mathrm{A}}\psi$ for every $u$ with $\mathrm{C}_{\mathrm{A}}\psi \in \lambda(u)$).

($\Leftarrow$) Let $T'$ be a well-formed tree of degree $\le \Delta$ accepted by $\mathcal{A}_{\mathrm{base}}$ and admitting assignments satisfying (1)–(5) for every $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$. We prove by **induction on the quantifier nesting depth $\mathrm{qd}(\eta)$** that for every $\eta \in \mathrm{Sub}_Q^\neg(\varphi_0)$ and every node $u \in V_{T'}$,
$$\eta \in \lambda(u) \iff \mathcal{K}_{T'}, u \models \eta.$$
Consider all $\eta \in \mathrm{Sub}_Q^\neg(\varphi_0)$ of a fixed quantifier nesting depth $d \ge 1$ (assuming the claim for all depths $< d$). For any $\eta = \mathrm{Q}\psi$ of depth $d$, every maximal state subformula $\zeta$ of $\psi$ belongs to $\mathrm{AP} \cup \mathrm{Sub}_Q(\varphi_0)$ and, if $\zeta \in \mathrm{Sub}_Q(\varphi_0)$, has $\mathrm{qd}(\zeta) < d$; hence by the induction hypothesis, $\zeta \in \lambda(v) \iff \mathcal{K}_{T'}, v \models \zeta$ at every node $v \in V_{T'}$. Therefore the $\mathrm{AP}^\star$-labeling of $\mathcal{K}_{T'}$ agrees identically with the true truth values of all maximal state subformulas of $\psi$. Applying soundness of $\mathcal{A}_{\mathrm{E}\psi}, \mathcal{A}_{\mathrm{A}\psi}, \mathcal{A}_{\mathrm{C}_{\mathrm{E}}\psi}$ (Section 5.1) and Lemma 3 (for $\mathrm{C}_{\mathrm{A}}\psi$) gives the forward implication:
$$\forall \eta \in \mathrm{Sub}_Q^\neg(\varphi_0) \text{ with } \mathrm{qd}(\eta) = d,\ \forall u \in V_{T'}.\quad \eta \in \lambda(u) \implies \mathcal{K}_{T'}, u \models \eta.$$
For the reverse implication, take any $\eta$ of depth $d$ and $u \in V_{T'}$ with $\eta \notin \lambda(u)$. By (T4), $\overline{\eta} \in \lambda(u)$. Since $\mathrm{qd}(\overline{\eta}) = \mathrm{qd}(\eta) = d$, the forward implication gives $\mathcal{K}_{T'}, u \models \overline{\eta}$, i.e., $\mathcal{K}_{T'}, u \not\models \eta$. This completes the induction.

Finally, by (T4) at the root $\varepsilon$, $\varphi_0$ holds as a Boolean formula over $\mathrm{AP} \cup \mathrm{Sub}_Q(\varphi_0)$ in $\lambda(\varepsilon)$, so $\mathcal{K}_{T'}, \varepsilon \models \varphi_0$ and hence $\mathcal{K}_{T'}, \varepsilon \models \varphi$. $\square$

### 5.3 LCRS Complete Binary Tree Encoding and One-Way Safety Product $\mathcal{P}_2$

Encode any rooted tree $T'$ of branching degree at most $\Delta$ as a complete binary tree $T_{\mathrm{bin}} : \{0, 1\}^* \to \Sigma_{\mathrm{bin}}$ over the alphabet
$$\Sigma_{\mathrm{bin}} := \bigl(\Sigma^\star \times \{\mathrm{root}, 1, 0\}\bigr) \cup \{\bot\}, \qquad |\Sigma_{\mathrm{bin}}| = 2^{O(|\varphi|)},$$
using the left-child/right-sibling (LCRS) representation: the binary root $\varepsilon$ holds $(\lambda(\varepsilon), \mathrm{root})$; if a binary node encodes $u \in V_{T'}$, its left child (`0`) encodes the first child of $u$ in $T'$ (flagged `1`), its right child (`1`) encodes the next sibling of $u$ in $T'$ (flagged `0`, absent at the binary root), and every absent slot (and both children of any $\bot$-node) is labeled $\bot$.

1. **Binary two-way alternating parity automaton $\mathcal{A}'_{\mathrm{base}}$ on $\{0, 1\}^*$:**
   Form $\mathcal{A}'_{\mathrm{base}}$ from $\mathcal{A}_{\mathrm{base}}$ by adding auxiliary priority-$0$ states $\{(q, \mathrm{up}), (q, \mathrm{all}), (q, \mathrm{some}) : q \in Q_{\mathrm{base}}\}$, keeping the initial state $q_{\mathrm{root}}$ and leaving priorities of all states in $Q_{\mathrm{base}}$ unchanged (so index $d = 3$ and total states $S'_{\mathrm{base}} \le 4 S_{\mathrm{base}} = 2^{O(|\varphi|)}$). On symbol $\bot$, every state transitions to $\mathsf{false}$ except $(q, \mathrm{all})$ (which transitions to $\mathsf{true}$). On a non-$\bot$ symbol $(\sigma, f)$:
   - for $q \in Q_{\mathrm{base}}$, apply $\delta_{\mathrm{base}}(q, \sigma)$ while rewriting each atomic move as: $(\varepsilon, q') \mapsto (\varepsilon, q')$; $(\uparrow, q') \mapsto (\varepsilon, (q', \mathrm{up}))$; $(\Box, q') \mapsto (0, (q', \mathrm{all}))$; $(\Diamond, q') \mapsto (0, (q', \mathrm{some}))$;
   - for $(q, \mathrm{up})$: return $(\uparrow, q)$ if $f = 1$, $(\uparrow, (q, \mathrm{up}))$ if $f = 0$, and $\mathsf{false}$ if $f = \mathrm{root}$;
   - for $(q, \mathrm{all})$: return $(\varepsilon, q) \wedge (1, (q, \mathrm{all}))$;
   - for $(q, \mathrm{some})$: return $(\varepsilon, q) \vee (1, (q, \mathrm{some}))$.

   The transition function is total. On any valid LCRS encoding of a tree of degree $\le \Delta$, $(q, \mathrm{up})$ ascends across older siblings to the $T'$-parent in at most $\Delta$ steps, and $(q, \mathrm{all}) / (q, \mathrm{some})$ scan all children in at most $\Delta$ steps. Moreover, all $\varepsilon$-chains have length at most $4$ (the longest possible is $q_{\mathrm{root}} \to q_{I,\eta}^\star \to (q, \downarrow) \to (p, \uparrow) \to ((p, \downarrow/\uparrow), \mathrm{up})$ or $(q_{I,\eta}^\star, \mathrm{all}) \to q_{I,\eta}^\star \to (q, \downarrow) \to (p, \uparrow) \to ((p, \downarrow/\uparrow), \mathrm{up})$, which immediately executes an $\uparrow$-move), so there are zero $\varepsilon$-cycles. Hence $\mathcal{A}'_{\mathrm{base}}$ accepts $T_{\mathrm{bin}}$ iff $\mathcal{A}_{\mathrm{base}}$ accepts $T'$.

2. **Deterministic safety structure checker $\mathcal{D}_\varphi$ on $\{0, 1\}^*$:**
   States: $\bigl(\{\mathrm{root}, 1, 0\} \times \{0, 1\} \times \{1, \dots, \Delta + 1\} \times \{0, 1\}\bigr) \cup \{q_\bot^{\mathcal{D}}\}$ (recording `(is_first, parent_is_root, deg, seen_new)`), with initial state $(\mathrm{root}, 0, 1, 0)$ and trivial safety acceptance (all infinite runs obeying transitions accept).
   - On $q_\bot^{\mathcal{D}}$: $\delta_{\mathcal{D}}(q_\bot^{\mathcal{D}}, \bot) := \{(q_\bot^{\mathcal{D}}, q_\bot^{\mathcal{D}})\}$, and $\emptyset$ on all non-$\bot$ symbols.
   - On $(f, \mathrm{pir}, \mathrm{deg}, \mathrm{sn})$ reading $\bot$: accept iff $f \neq \mathrm{root}$ and $\mathrm{sn} = 1$ (enforcing (T3) even for childless nodes, since a childless node sends $(1, \mathrm{pir}', 1, 0)$ to its $\bot$ left child, which rejects; meanwhile child $\Delta$ sends $(0, \mathrm{pir}', \Delta + 1, \mathrm{sn}')$ to its $\bot$ right sibling, which accepts iff $\mathrm{sn}' = 1$), sending $(q_\bot^{\mathcal{D}}, q_\bot^{\mathcal{D}})$ to its children; otherwise $\emptyset$.
   - On $(f, \mathrm{pir}, \mathrm{deg}, \mathrm{sn})$ reading $(\sigma, f')$: accept iff (a) $f' = f$; (b) $\mathrm{deg} \le \Delta$ (rejecting $\mathrm{deg} > \Delta$ only at non-$\bot$ nodes); (c) if $f = \mathrm{root}$, then $\mathrm{new} \notin \sigma$, $\uparrow \notin \sigma$, and $\varphi_0$ holds as a Boolean formula over $\mathrm{AP} \cup \mathrm{Sub}_Q(\varphi_0)$ ((T1) and the root clause of (T4)); (d) if $\mathrm{pir} = 1$, then $\mathrm{new} \in \sigma$ ((T2)); and (e) for all $\eta \in \mathrm{Sub}_Q^\neg(\varphi_0)$, $\eta \in \sigma \iff \overline{\eta} \notin \sigma$ ((T4)). When accepted, send child `0` to $(1, \mathbf{1}[f = \mathrm{root}], 1, 0)$, and send child `1` to $q_\bot^{\mathcal{D}}$ if $f = \mathrm{root}$ (forcing the binary root to have no sibling) or to $(0, \mathrm{pir}, \min(\mathrm{deg} + 1, \Delta + 1), \mathbf{1}[\mathrm{sn} = 1 \text{ or } \mathrm{new} \in \sigma])$ if $f \neq \mathrm{root}$.

   Clearly $\mathcal{D}_\varphi$ has $O(\Delta) = 2^{O(|\varphi|)}$ states and accepts $T_{\mathrm{bin}}$ iff $T_{\mathrm{bin}}$ is the valid LCRS encoding of a well-formed tree $T'$ of degree at most $\Delta$.

3. **One-way nondeterministic safety summary automaton $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ on $\{0, 1\}^*$:**
   For each $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$ (with $\mathcal{N}_{\neg\psi}$ having $S_j = 2^{O(|\psi|)}$ states and $\mathcal{M}_j := 2^{Q_j \times Q_j \times \{0, 1\}}$), define the one-way nondeterministic safety automaton $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ with states
   $$\bigl(\mathcal{M}_j^4 \times \bigl((\Sigma^\star \times \mathcal{M}_j^4) \cup \{\mathrm{none}\}\bigr)\bigr) \cup \{q_\bot\},$$
   where a state $(s_x, p_x)$ at a non-$\bot$ node encoding $x \in V_{T'}$ carries the guessed summary $s_x = (D_x, K_x, F_x, L_x) \in \mathcal{M}_j^4$ together with a copy $p_x = (\sigma_p, s_p)$ of the $T'$-parent's label and summary (or $\mathrm{none}$ at the root). Initial states: $\{((\emptyset, K, \emptyset, L), \mathrm{none}) : K, L \in \mathcal{M}_j\}$. Transitions (strictly one-way, without inspecting child labels):
   - $\delta(q_\bot, \bot) := \{(q_\bot, q_\bot)\}$ and $\delta(q_\bot, a) := \emptyset$ for all $a \neq \bot$;
   - $\delta((s_x, p_x), \bot) := \emptyset$;
   - on $(\sigma_x, f)$, if rules (1), (4), (5) hold on $(\sigma_x, s_x)$, and whenever $p_x = (\sigma_p, s_p) \neq \mathrm{none}$ rule (2) holds (if $\mathrm{new} \in \sigma_x$) or rule (3) holds (if $\mathrm{new} \notin \sigma_x$) on $(\sigma_p, s_p, s_x)$, then
     $$\delta\bigl((s_x, p_x), (\sigma_x, f)\bigr) := \Bigl(\bigl(\mathcal{M}_j^4 \times \{(\sigma_x, s_x)\}\bigr) \cup \{q_\bot\}\Bigr) \times \Bigl(\bigl(\mathcal{M}_j^4 \times \{p_x\}\bigr) \cup \{q_\bot\}\Bigr),$$
     and otherwise $\emptyset$.

   Each $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ has $O(|\Sigma^\star| \cdot |\mathcal{M}_j|^8) = O(2^{O(|\varphi|)} \cdot 2^{16 S_j^2}) = 2^{O(S_j^2 + |\varphi|)}$ states (since $|\mathcal{M}_j| = 2^{2 S_j^2}$).

Let $\mathcal{P}_2$ be the standard synchronous product of $\mathcal{D}_\varphi$ and $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ over all $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$ (at most $2|\varphi|$ components). Since every factor is pure safety, $\mathcal{P}_2$ is a one-way nondeterministic safety tree automaton over $\Sigma_{\mathrm{bin}}$ accepting $T_{\mathrm{bin}}$ iff $T_{\mathrm{bin}}$ encodes a well-formed tree $T'$ of degree $\le \Delta$ admitting valid assignments satisfying (1)–(5) for every $\mathrm{C}_{\mathrm{A}}\psi \in \mathrm{Sub}_Q^\neg(\varphi_0)$ (as each $\mathcal{B}_{\mathrm{C}_{\mathrm{A}}\psi}$ enforces that $q_\bot$ matches precisely the $\bot$-labeled nodes). Its state count is
$$N_2 = O(\Delta) \cdot \prod_j 2^{O(S_j^2 + |\varphi|)} = 2^{O(\sum_j S_j^2 + |\varphi|^2)} = 2^{2^{O(|\varphi|)}}.$$

---

## 6. Product Construction and Exact Complexity Analysis

Translate the two-way alternating parity binary tree automaton $\mathcal{A}'_{\mathrm{base}}$ (with $S'_{\mathrm{base}} = 2^{O(|\varphi|)}$ states and fixed index $d = 3$) into an equivalent one-way nondeterministic parity tree automaton $\mathcal{P}_1$ over $\Sigma_{\mathrm{bin}}$ using Vardi (1998, Theorem 7), obtaining:
- state count $N_1 = 2^{\mathrm{poly}(S'_{\mathrm{base}}, d)} = 2^{2^{O(|\varphi|)}}$, and
- priority index $c = O(S'_{\mathrm{base}} \cdot d) = 2^{O(|\varphi|)}$.

*(Independently, Theorem 6.7 of Bonatti, Lutz, Murano, and Vardi (2008) yields $2^{O(d \cdot (S'_{\mathrm{base}})^2 \log d)} = 2^{2^{O(|\varphi|)}}$ states and priority index $S'_{\mathrm{base}} \cdot d = 2^{O(|\varphi|)}$, matching the same asymptotic bounds.)*

Form the synchronous product $\mathcal{P} := \mathcal{P}_1 \times \mathcal{P}_2$ over $\Sigma_{\mathrm{bin}}$, retaining **only** the parity condition of $\mathcal{P}_1$ (since $\mathcal{P}_2$ accepts every infinite run that obeys its transitions):
- states: $N = N_1 \cdot N_2 = 2^{2^{O(|\varphi|)}}$;
- transitions: $|\delta_{\mathcal{P}}| \le |\Sigma_{\mathrm{bin}}| \cdot N^3 = 2^{O(|\varphi|)} \cdot 2^{2^{O(|\varphi|)}} = 2^{2^{O(|\varphi|)}}$ (constructed in time $2^{2^{O(|\varphi|)}}$);
- priority index: $c = 2^{O(|\varphi|)}$.

By the Proposition of Section 5.2 and the constructions of Section 5.3, $\mathcal{L}(\mathcal{P}) \neq \emptyset$ iff $\varphi$ is satisfiable. Emptiness of $\mathcal{P}$ reduces to solving a finite parity game with $|V_G| \le N + |\delta_{\mathcal{P}}| + 1 = 2^{2^{O(|\varphi|)}}$ vertices (state vertices, transition vertices, and one initial Eve vertex to accommodate multiple initial states of $\mathcal{P}$), $|E_G| \le 3|\delta_{\mathcal{P}}| = 2^{2^{O(|\varphi|)}}$ edges (Eve selects a transition from a state vertex; Adam selects child `0` or `1` from a transition vertex), and $c = 2^{O(|\varphi|)}$ priorities. Using Zielonka (1998) or Jurdziński (2000), this game is solved in time
$$O\bigl(|E_G| \cdot |V_G|^{O(c)}\bigr) = 2^{2^{O(|\varphi|)}} \cdot \Bigl(2^{2^{O(|\varphi|)}}\Bigr)^{O(2^{O(|\varphi|)})} = 2^{2^{O(|\varphi|)} \cdot 2^{O(|\varphi|)}} = 2^{2^{O(|\varphi|)}} \in \mathbf{2EXPTIME}.$$
Together with the $\mathbf{2EXPTIME}$ lower bound from $\mathrm{CTL}^*$, satisfiability of full $\mathrm{Cycle}\text{-}\mathrm{CTL}^*$ is **`2EXPTIME`-complete**. $\square$

---

## 7. What Is Not Established

- **Published *Information and Computation* 2018 version of record:** The paywalled journal VoR PDF (*Information and Computation* **262**, pp. 265–279, 2018, DOI `10.1016/j.ic.2018.09.007`) was not directly inspected; the authors' 32-page submission PDF explicitly leaves the `2EXPTIME` question open (p. 27) and states a `3EXPTIME` upper bound (Theorem 8 and Table 1, p. 28). A minor remaining chance exists of post-submission referee edits before journal publication.
- **Formalization and external review:** This proof has not been formalized in a proof assistant (such as Lean 4) and has not undergone external peer review.
- **Companion executable verification:** A companion pure-integer script [verify.py](verify.py) (SHA-256 prefix `4936c52e`, `8579` AST nodes) performs finite-instance exact checks only; these checks do not constitute a proof-assistant formalization and do not replace the general proof above.

---

## References

- P. A. Bonatti, C. Lutz, A. Murano, and M. Y. Vardi, *The Complexity of Enriched $\mu$-Calculi*, *Logical Methods in Computer Science* **4**(3:11), pp. 1–27, 2008, DOI `10.2168/LMCS-4(3:11)2008`.
- E. A. Emerson and C. S. Jutla, *The Complexity of Tree Automata and Logics of Programs*, *FOCS 1988*, pp. 328–337, DOI `10.1109/SFCS.1988.21949`.
- E. A. Emerson and C. S. Jutla, *Tree Automata, $\mu$-Calculus and Determinacy*, *FOCS 1991*, pp. 368–377, DOI `10.1109/sfcs.1991.185392`.
- G. Fontaine, F. Mogavero, A. Murano, G. Perelli, and L. Sorrentino, *Cycle Detection in Computation Tree Logic*, *GandALF 2016*, *EPTCS* **226**, pp. 164–177, 2016, DOI `10.4204/EPTCS.226.12` (`arXiv:1609.04095`).
- G. Fontaine, F. Mogavero, A. Murano, G. Perelli, and L. Sorrentino, *Cycle Detection in Computation Tree Logic*, *Information and Computation* **262**, pp. 265–279, 2018, DOI `10.1016/j.ic.2018.09.007`.
- M. Jurdziński, *Small Progress Measures for Solving Parity Games*, *STACS 2000*, LNCS **1770**, pp. 290–301, 2000, DOI `10.1007/3-540-46541-3_24`.
- M. Y. Vardi, *Reasoning about the Past with Two-Way Automata*, *ICALP 1998*, LNCS **1443**, pp. 628–641, 1998, DOI `10.1007/BFb0055090`.
- M. Y. Vardi and L. J. Stockmeyer, *Improved Upper and Lower Bounds for Modal Logics of Programs*, *STOC 1985*, pp. 240–251, 1985, DOI `10.1145/22145.22173`.
- M. Y. Vardi and P. Wolper, *An Automata-Theoretic Approach to Automatic Program Verification*, *LICS 1986*, pp. 332–344, 1986.
- W. Zielonka, *Infinite Games on Finitely Coloured Graphs with Applications to Automata on Infinite Trees*, *Theoretical Computer Science* **200**(1–2), pp. 135–183, 1998, DOI `10.1016/S0304-3975(98)00009-7`.
