# Disproof of the Zigzag Characterization and Non-Characterizability by Test Classes for Bulín–Delič–Jackson–Niven's Digraph Reduction (`arXiv:1406.6413`, `L2032–2034`)

## 1. Primary Source and Exact Open Problem

**Primary Source:** Jakub Bulín, Dejan Delič, Marcel Jackson, and Todd Niven, *"A finer reduction of constraint problems to digraphs"*, *Logical Methods in Computer Science (LMCS)* **11**(4:18), 33 pp. (2015), `doi:10.2168/LMCS-11(4:18)2015`, `arXiv:1406.6413` (`digraph_reduction_final.tex`, Section 7 *"Discussion — Which properties are preserved?"*, `L2032–2034`).

**Verbatim Statement (`digraph_reduction_final.tex`, `L2032–2034`):**
> Theorem~\ref{thm:preserved_conditions} and Corollary~\ref{cor:preserved_conditions} demonstrate that our reduction preserves almost all Maltsev conditions corresponding (or conjectured to be equivalent) to important algorithmic properties of decision CSPs. The linearity assumption in Theorem~\ref{thm:preserved_conditions} is not limiting: Barto, Opršal and Pinsker recently improved on the algebraic approach to the CSP by showing that, if $\mathbb{A}$ is a core, the complexity of $\mathrm{CSP}(\mathbb{A})$ depends only on \emph{linear} idempotent Maltsev conditions satisfied by $\mathbb{A}$~\cite{BOP15}. Still, we were not able to extend our result to include all linear idempotent Maltsev conditions (in particular, nonbalanced identities in more than two variables). \emph{Is it possible to characterize linear idempotent Maltsev conditions preserved by our construction? In particular, does it preserve precisely those which hold in the zigzag?}

### Summary of Main Results

Let $\mathcal{D}(\cdot)$ denote Bulín–Delič–Jackson–Niven's logspace reduction from finite relational structures to balanced digraphs (`L735–775`), let $\mathbb{Z}$ denote the zigzag digraph (`L1116–1119`), and let $\mathcal{P}_{\mathcal{D}}$ denote the class of all linear idempotent strong Maltsev conditions (finite linear idempotent sets of identities) $\Sigma$ preserved by $\mathcal{D}(\cdot)$, meaning
$$\Sigma \in \mathcal{P}_{\mathcal{D}} \iff \forall \text{ finite relational structure } \mathbb{A}:\; \bigl(\mathbb{A} \models \Sigma \iff \mathcal{D}(\mathbb{A}) \models \Sigma\bigr).$$
(By `Lemma lem:forwardreduction` (`L887–904`) and `L1025`, $\mathcal{D}(\mathbb{A}) \models \Sigma \implies \mathbb{A} \models \Sigma$ always holds.)

We completely resolve the open problem at `L2032–2034`:
1. **Refutation of the Zigzag Hypothesis (Theorem 1):** The answer to *"does it preserve precisely those which hold in the zigzag?"* is **NO**. We exhibit an explicit **3-variable, nonbalanced** linear idempotent strong Maltsev condition $\Sigma_{\mathrm{BOOM}}$ (3 identities beyond idempotency, arities 2 and 4) that **holds in $\mathbb{Z}$** and **holds in the 2-element core digraph $\mathbb{E}_1 = (\{0,1\}; \{(0,1)\})$**, yet **fails in $\mathcal{D}(\mathbb{E}_1)$** (13 vertices, 12 edges) and even **fails in $\mathcal{D}(\mathbb{Z})$** (79 vertices, 84 edges). Because `Theorem thm:preserved_conditions` (`L1030–1038`) covers all balanced identities and all $\le 2$-variable identities holding in $\mathbb{Z}$, $\Sigma_{\mathrm{BOOM}}$ is sharp in variable count (3 variables).
2. **Failure of Upward Closure & Impossibility of Any Template-Satisfaction Characterization (Theorem 2 & Corollary 2.1):** Using an explicit **4-variable, nonbalanced** linear idempotent strong Maltsev condition $\Sigma_{\mathrm{SEP}}$, we prove that $\mathrm{WNU}(2) \in \mathcal{P}_{\mathcal{D}}$ syntactically entails $\Sigma_{\mathrm{SEP}}$ (so $\Sigma_{\mathrm{SEP}}$ holds in every algebra/structure with a binary commutative idempotent operation — including the 2-element semilattice, the 2-element distributive lattice, $\mathbb{Z}$, and $\mathcal{D}(\mathbb{E}_1)$), **yet $\Sigma_{\mathrm{SEP}} \notin \mathcal{P}_{\mathcal{D}}$**: it holds in the 2-element directed 2-cycle $\mathbb{C}_2$ and Bulín et al.'s rigid 2-element affine core $\mathbb{Z}_2^{\mathrm{core}}$ (Example `eg:fsp`, `L2002–2014`), yet fails in $\mathcal{D}(\mathbb{C}_2)$ (24 vertices, 24 edges) and $\mathcal{D}(\mathbb{Z}_2^{\mathrm{core}})$ (78 vertices, 80 edges). Consequently, **$\mathcal{P}_{\mathcal{D}}$ is not upward-closed** under syntactic entailment of linear idempotent Maltsev conditions, and **no class $\mathcal{C}$ of algebras, clones, minions, or relational structures (finite or infinite) can characterize $\mathcal{P}_{\mathcal{D}}$ by satisfaction** ($\Sigma \in \mathcal{P}_{\mathcal{D}} \iff \forall \mathbb{B} \in \mathcal{C},\, \mathbb{B} \models \Sigma$).
3. **General Join-Obstruction Theorem (Theorem 3 & Corollary 3.1):** For every single-symbol linear idempotent strong Maltsev condition $\Psi \in \mathcal{P}_{\mathcal{D}}$ (e.g., $\mathrm{WNU}(m)$ or $\mathrm{TSI}(m)$ for any $m \ge 2$) and every consistent finite linear idempotent $\Theta$ failing in $\mathbb{Z}$, we construct a finite linear idempotent join $\Theta^{\Psi}$ satisfying $\Psi \vdash \Theta^{\Psi}$ and $\Theta \vdash \Theta^{\Psi}$ such that $\mathcal{D}(\mathbb{A}) \models \Theta^{\Psi} \iff \mathbb{A} \models \Psi$ for every subdirect finite $\mathbb{A}$. Hence $\Theta^{\Psi} \in \mathcal{P}_{\mathcal{D}} \implies (\Theta \models_{\mathrm{fin}} \Psi)$, proving via the rigid cores $\mathbb{Z}_p^{\mathrm{core}}$ ($p$ prime) that $\mathcal{P}_{\mathcal{D}}$ fails to be upward-closed above every $\mathrm{WNU}(m)$ and every $\mathrm{TSI}(m)$ ($m \ge 2$).

*(Terminology & companion-question scope note: Under `L480`, Bulín et al. define an identity $u \approx v$ to be "balanced" iff $\mathrm{var}(u) = \mathrm{var}(v)$ — i.e., **regular** — so regular $\ge 3$-variable identities such as 4-ary Siggers are already covered by `thm:preserved_conditions`, leaving non-regular identities in $\ge 3$ variables as the exact open frontier. Companion questions in the separate subsection `L2097–2104` on Feder–Vardi's general bipartite construction and Atserias's construction are noted in Section 7; for Feder–Vardi Theorem 13 on digraphs, which equals $\mathcal{D}(\cdot)$ per `L880–882`, exact WNU arity preservation follows immediately from `thm:preserved_conditions` and is witnessed by $\mathbb{Z}_3^{\mathrm{core}}$.)*

---

## 2. Preliminaries and Notation

We follow Bulín–Delič–Jackson–Niven (`L464–510`, `L686–775`, `L1116–1125`) verbatim:

- **Linear idempotent strong Maltsev conditions (`L474–499`):** A *linear* identity $u \approx v$ has at most one occurrence of an operation symbol on each side (all operation symbols have arity $\ge 1$). A set of identities $\Sigma$ is *balanced* (regular) if $\mathrm{var}(u) = \mathrm{var}(v)$ for every $u \approx v$ in $\Sigma$, and *idempotent* if $f(x, \dots, x) \approx x \in \Sigma$ for every operation symbol $f$ appearing in $\Sigma$. A *strong Maltsev condition* is a finite set of identities. A relational structure $\mathbb{A}$ *satisfies* $\Sigma$ ($\mathbb{A} \models \Sigma$) if there exist polymorphisms $f^{\mathbb{A}}_\lambda \in \mathrm{Pol}(\mathbb{A})$ interpreting the symbols of $\Sigma$ so that every identity of $\Sigma$ holds universally on $A$. We write $\mathrm{Pol}_{\mathrm{id}}(\mathbb{A})$ for the set of idempotent polymorphisms of $\mathbb{A}$.
- **Entailment ($\Sigma_1 \vdash \Sigma_2$):** For linear idempotent strong Maltsev conditions $\Sigma_1, \Sigma_2$, we write $\Sigma_1 \vdash \Sigma_2$ (syntactic/interpretability entailment) if every interpretation of $\Sigma_1$ on an arbitrary set (or polymorphism clone) yields an interpretation of $\Sigma_2$ via minors (variable identifications, permutations, and addition of dummy coordinates) of the operations of $\Sigma_1$; in particular, $\Sigma_1 \vdash \Sigma_2$ implies that $\mathbb{B} \models \Sigma_1 \implies \mathbb{B} \models \Sigma_2$ for every relational structure/algebra $\mathbb{B}$. We write $\Theta \models_{\mathrm{fin}} \Psi$ if $\mathbb{A} \models \Theta \implies \mathbb{A} \models \Psi$ for every finite relational structure $\mathbb{A}$.
- **The zigzag $\mathbb{Z}$ (`L1116–1125`):** $\mathbb{Z} = (\{00, 01, 10, 11\}; E_{\mathbb{Z}})$ where
  $$E_{\mathbb{Z}} = \{(00, 01),\; (10, 01),\; (10, 11)\}.$$
  Let $S := \{00, 10\}$ (sources) and $T := \{01, 11\}$ (sinks). Every edge of $\mathbb{Z}$ runs from $S$ to $T$. Both $S = \{x : \exists y,\, x \to y\}$ and $T = \{y : \exists x,\, x \to y\}$ are pp-definable in $\mathbb{Z}$, hence preserved by every polymorphism of $\mathbb{Z}$ (`L1121–1124`). Notice that under the bijections $S \cong \{0,1\}$ ($00 \mapsto 0, 10 \mapsto 1$) and $T \cong \{0,1\}$ ($01 \mapsto 0, 11 \mapsto 1$), an edge $a \to b$ in $E_{\mathbb{Z}}$ holds if and only if $a \ge b$ in $\{0,1\}$.
- **The digraph construction $\mathcal{D}(\mathbb{A})$ (`L735–775`):** Given a finite relational structure $\mathbb{A} = (A; R_1, \dots, R_n)$ (reduced via `Example example:1`, `L601–620`, to a single nonempty $k$-ary relation $R = R_1 \times \dots \times R_n \subseteq A^k$), for $\mathcal{I} \subseteq [k]$ define $\mathbb{Q}_{\mathcal{I}, l}$ to be a single edge $\bullet \to \bullet$ if $l \in \mathcal{I}$ and a zigzag $\mathbb{Z}$ if $l \in [k] \setminus \mathcal{I}$, and define the height-$(k+2)$ oriented path
  $$\mathbb{Q}_{\mathcal{I}} := \mbox{$\bullet \to \bullet$} \dotplus \mathbb{Q}_{\mathcal{I}, 1} \dotplus \mathbb{Q}_{\mathcal{I}, 2} \dotplus \dots \dotplus \mathbb{Q}_{\mathcal{I}, k} \dotplus \mbox{$\bullet \to \bullet$}, \qquad \mathbb{Q} := \mathbb{Q}_{\emptyset}.$$
  For each $e = (a, \mathbf{r}) \in A \times R$, let $\mathbb{P}_e := \mathbb{Q}_{\{l \in [k] \mid a = r_l\}}$ and write $\mathbb{P}_{e, l}$ for its $l$-th segment. The balanced digraph $\mathcal{D}(\mathbb{A})$ is obtained from $(A \cup R;\, A \times R)$ by replacing every pair $e = (a, \mathbf{r}) \in A \times R$ by an internally vertex-disjoint copy of $\mathbb{P}_e$ identifying $\iota\mathbb{P}_e$ with $a$ (level $0$) and $\tau\mathbb{P}_e$ with $\mathbf{r}$ (level $k+2$). By `Proposition rem:number` (`L861–867`), $|V(\mathcal{D}(\mathbb{A}))| = (3k+1)|R||A| + (1-2k)|R| + |A|$ and $|E(\mathcal{D}(\mathbb{A}))| = (3k+2)|R||A| - 2k|R|$.

---

## 3. Two Core Structural Lemmas

### Lemma 1 (Single-Edge / Zigzag Pinning Lemma for $\mathcal{D}(\mathbb{A})$)

Let $\mathbb{A} = (A; R)$ be a finite relational structure with nonempty $k$-ary relation $R \subseteq A^k$, let $g \in \mathrm{Pol}(\mathcal{D}(\mathbb{A}))$ have arity $r + 1$ ($r \ge 1$), and fix a coordinate $l \in [k]$. Suppose $e_1, \dots, e_r, e_{r+1} \in A \times R$, where $e_i = (a_i, \mathbf{r}^i)$, satisfy:
1. For each $i \in [r]$, $a_i = (r^i)_l$, so $\mathbb{P}_{e_i, l}$ is a single edge $u_i \to v_i$;
2. $a_{r+1} \neq (r^{r+1})_l$, so $\mathbb{P}_{e_{r+1}, l}$ is a zigzag;
3. Setting $a_{\mathrm{out}} := g|_A(a_1, \dots, a_{r+1})$ and $\mathbf{r}^{\mathrm{out}} := (g|_A)^{(k)}(\mathbf{r}^1, \dots, \mathbf{r}^{r+1}) \in R$, we have $a_{\mathrm{out}} \neq (r^{\mathrm{out}})_l$, so for $e_{\mathrm{out}} := (a_{\mathrm{out}}, \mathbf{r}^{\mathrm{out}})$ the segment $\mathbb{P}_{e_{\mathrm{out}}, l}$ is also a zigzag.

Identify $\mathbb{P}_{e_{r+1}, l}$ and $\mathbb{P}_{e_{\mathrm{out}}, l}$ with $\mathbb{Z} = (00 \to 01 \leftarrow 10 \to 11)$ via their unique isomorphisms $\Phi_{e_{r+1}} : \mathbb{P}_{e_{r+1}, l} \xrightarrow{\sim} \mathbb{Z}$ and $\Phi_{e_{\mathrm{out}}} : \mathbb{P}_{e_{\mathrm{out}}, l} \xrightarrow{\sim} \mathbb{Z}$, writing $z_{e} := \Phi_e^{-1}(z)$ for $z \in \{00, 01, 10, 11\}$. Then:
$$g(u_1, \dots, u_r, 00_{e_{r+1}}) = 00_{e_{\mathrm{out}}}, \qquad g(v_1, \dots, v_r, 01_{e_{r+1}}) = 01_{e_{\mathrm{out}}},$$
$$g(u_1, \dots, u_r, 10_{e_{r+1}}) = 10_{e_{\mathrm{out}}}, \qquad g(v_1, \dots, v_r, 11_{e_{r+1}}) = 11_{e_{\mathrm{out}}}.$$

**Proof.**
*Step 1 (Action of $g$ on $A$ and $R$).* Because $\mathcal{D}(\mathbb{A})$ is a balanced digraph of height $k+2$ (`L768–773`) whose level-$0$ vertices are $A$ and whose level-$(k+2)$ vertices are $R$, and $\mathbb{Q}$ is an oriented path of height $k+2$, every homomorphism $\mathbb{Q} \to \mathcal{D}(\mathbb{A})$ maps $\iota\mathbb{Q}$ into $A$ and $\tau\mathbb{Q}$ into $R$. As in `Lemma lem:forwardreduction` (`L896–904`), $A = \{x : \exists y,\, x \stackrel{\mathbb{Q}}{\longrightarrow} y\}$ and $R = \{y : \exists x,\, x \stackrel{\mathbb{Q}}{\longrightarrow} y\}$ are pp-definable in $\mathcal{D}(\mathbb{A})$, so $g(A^{r+1}) \subseteq A$ and $g(R^{r+1}) \subseteq R$, and $g|_A \in \mathrm{Pol}(\mathbb{A})$. Moreover, for every $j \in [k]$, $a \in A$, and $\mathbf{r} \in R$, we have $a \stackrel{\mathbb{Q}_{\{j\}}}{\longrightarrow} \mathbf{r}$ in $\mathcal{D}(\mathbb{A})$ if and only if $a = r_j$ (`L897`). Applying $g$ coordinatewise to the homomorphisms witnessing $(r^i)_j \stackrel{\mathbb{Q}_{\{j\}}}{\longrightarrow} \mathbf{r}^i$ ($i \in [r+1]$) yields
$$g|_A\bigl((r^1)_j, \dots, (r^{r+1})_j\bigr) \stackrel{\mathbb{Q}_{\{j\}}}{\longrightarrow} g(\mathbf{r}^1, \dots, \mathbf{r}^{r+1}) \in R.$$
Hence the $j$-th coordinate of $g(\mathbf{r}^1, \dots, \mathbf{r}^{r+1})$ equals $g|_A((r^1)_j, \dots, (r^{r+1})_j)$ for all $j \in [k]$, so
$$g(\mathbf{r}^1, \dots, \mathbf{r}^{r+1}) = (g|_A)^{(k)}(\mathbf{r}^1, \dots, \mathbf{r}^{r+1}) = \mathbf{r}^{\mathrm{out}}.$$

*Step 2 (Unique homomorphism $\mathbb{Q} \to \mathcal{D}(\mathbb{A})$ from $a_{\mathrm{out}}$ to $\mathbf{r}^{\mathrm{out}}$).* For each $e \in A \times R$, by `Observation` (`L756–763`), there is a unique homomorphism $\varphi_e : \mathbb{Q} \to \mathbb{P}_e$, and it satisfies $\varphi_e(\iota\mathbb{Q}) = a$ and $\varphi_e(\tau\mathbb{Q}) = \mathbf{r}$; specifically, on the $l$-th zigzag $\mathbb{Q}_l = (q_{00} \to q_{01} \leftarrow q_{10} \to q_{11}) \subseteq \mathbb{Q}$:
- if $\mathbb{P}_{e, l}$ is a single edge $u \to v$, then $\varphi_e(q_{00}) = \varphi_e(q_{10}) = u$ and $\varphi_e(q_{01}) = \varphi_e(q_{11}) = v$;
- if $\mathbb{P}_{e, l}$ is a zigzag, then $\varphi_e(q_z) = z_e$ for every $z \in \{00, 01, 10, 11\}$.

Define $\Phi : \mathbb{Q} \to \mathcal{D}(\mathbb{A})^{r+1}$ by $\Phi(w) := (\varphi_{e_1}(w), \dots, \varphi_{e_{r+1}}(w))$, and set $\psi := g \circ \Phi : \mathbb{Q} \to \mathcal{D}(\mathbb{A})$. Since $g$ is a polymorphism, $\psi$ is a digraph homomorphism with $\psi(\iota\mathbb{Q}) = g(a_1, \dots, a_{r+1}) = a_{\mathrm{out}}$ and $\psi(\tau\mathbb{Q}) = g(\mathbf{r}^1, \dots, \mathbf{r}^{r+1}) = \mathbf{r}^{\mathrm{out}}$. Because $\psi$ preserves levels ($\mathrm{lvl}(\psi(w)) = \mathrm{lvl}(w)$) and every internal vertex $w \in \mathbb{Q} \setminus \{\iota\mathbb{Q}, \tau\mathbb{Q}\}$ satisfies $1 \le \mathrm{lvl}(w) \le k+1$, $\psi$ maps the connected subgraph $\mathbb{Q} \setminus \{\iota\mathbb{Q}, \tau\mathbb{Q}\}$ into a single connected component of $\mathcal{D}(\mathbb{A}) \setminus (A \cup R)$. The connected components of $\mathcal{D}(\mathbb{A}) \setminus (A \cup R)$ are precisely the internal vertex sets of the paths $\mathbb{P}_e$ ($e \in A \times R$), and the unique path adjacent to both $a_{\mathrm{out}}$ and $\mathbf{r}^{\mathrm{out}}$ is $\mathbb{P}_{e_{\mathrm{out}}}$. Thus $\psi(\mathbb{Q}) \subseteq \mathbb{P}_{e_{\mathrm{out}}}$.

By `Observation` (`L756–763`), $\varphi_{e_{\mathrm{out}}}$ is the unique homomorphism from $\mathbb{Q}$ to $\mathbb{P}_{e_{\mathrm{out}}}$ (explicitly, at each zigzag segment $\mathbb{P}_{e_{\mathrm{out}}, j}$: $\psi(\iota\mathbb{Q}_j) = 00$ forces $\psi(q_{01}) = 01$; if $\psi(\tau\mathbb{Q}_j) = 01$, then $\psi$ could not continue along the outgoing edge from $\tau\mathbb{Q}_j$ since $01$ has out-degree $0$ in $\mathbb{P}_{e_{\mathrm{out}}}$, so $\psi(\tau\mathbb{Q}_j) = 11$, which forces $\psi(q_{10}) = 10$ as $10$ is the unique in-neighbor of $11$). Therefore $\psi = \varphi_{e_{\mathrm{out}}}$.

*Step 3 (Evaluation at $\mathbb{Q}_l$).* Evaluating $g(\Phi(w)) = \psi(w) = \varphi_{e_{\mathrm{out}}}(w)$ at $w = q_{00}, q_{01}, q_{10}, q_{11} \in \mathbb{Q}_l$ immediately yields all four claimed equalities. $\square$

---

### Lemma 2 (Bipartite Equivalence for $\mathbb{Z}$)

Let $\Theta$ be a linear idempotent set of identities (with every operation symbol of arity $\ge 1$). Then $\mathbb{Z} \models \Theta$ if and only if there exist interpretations $\{q_S\}$ on $S = \{00, 10\}$ and $\{q_T\}$ on $T = \{01, 11\}$ such that:
1. $(S; \{q_S\}) \models \Theta$ and $(T; \{q_T\}) \models \Theta$;
2. For every $m$-ary symbol $q$ of $\Theta$ and all $\mathbf{a} \in S^m, \mathbf{b} \in T^m$ with $a_i \to b_i$ in $\mathbb{Z}$ for all $i \in [m]$, we have $q_S(\mathbf{a}) \to q_T(\mathbf{b})$ in $\mathbb{Z}$.

**Proof.**
($\Longrightarrow$): Since $S$ and $T$ are pp-definable in $\mathbb{Z}$, restricting any witnessing polymorphisms $\{q^{\mathbb{Z}}\} \subseteq \mathrm{Pol}_{\mathrm{id}}(\mathbb{Z})$ to $S$ and $T$ gives $(q_S, q_T)$ satisfying (1) and (2).

($\Longleftarrow$): Assume $(q_S, q_T)$ satisfy (1) and (2). Let $\mathcal{T}_{\mathrm{ground}}$ be the set of all height-$\le 1$ ground expressions over $Z = S \cup T = \{00, 01, 10, 11\}$, namely the four constants $z \in Z$ together with all formal expressions $q(\mathbf{z})$ where $q$ is an $m$-ary symbol of $\Theta$ and $\mathbf{z} \in Z^m$. Let $\sim$ be the equivalence relation on $\mathcal{T}_{\mathrm{ground}}$ generated by:
- (G1) $q(\mathbf{a}) \sim q_S(\mathbf{a}) \in S$ for every symbol $q$ (arity $m$) and $\mathbf{a} \in S^m$;
- (G2) $q(\mathbf{b}) \sim q_T(\mathbf{b}) \in T$ for every symbol $q$ (arity $m$) and $\mathbf{b} \in T^m$;
- (G3) $u^{\mathcal{E}} \sim v^{\mathcal{E}}$ for every identity $u \approx v$ in $\Theta$ and every substitution $\mathcal{E} : \mathrm{var}(u, v) \to Z$.

We claim that no two distinct elements $z_1, z_2 \in Z$ satisfy $z_1 \sim z_2$. We prove this via three maps on $\mathcal{T}_{\mathrm{ground}}$ that are invariant under (G1)–(G3):
- *Separating $S$ from $T$:* Define $\pi_{ST} : Z \to S$ by $\pi_{ST}(s) := 00$ for $s \in S$ and $\pi_{ST}(t) := 10$ for $t \in T$. Define $v_{ST} : \mathcal{T}_{\mathrm{ground}} \to S$ by $v_{ST}(z) := \pi_{ST}(z)$ for $z \in Z$ and $v_{ST}(q(\mathbf{z})) := q_S(\pi_{ST}(z_1), \dots, \pi_{ST}(z_m))$.
  - Under (G1) ($\mathbf{a} \in S^m$): $v_{ST}(q(\mathbf{a})) = q_S(00, \dots, 00) = 00 = \pi_{ST}(q_S(\mathbf{a})) = v_{ST}(q_S(\mathbf{a}))$ by idempotency of $q_S$ and $q_S(\mathbf{a}) \in S$.
  - Under (G2) ($\mathbf{b} \in T^m$): $v_{ST}(q(\mathbf{b})) = q_S(10, \dots, 10) = 10 = \pi_{ST}(q_T(\mathbf{b})) = v_{ST}(q_T(\mathbf{b}))$ by idempotency of $q_S$ and $q_T(\mathbf{b}) \in T$.
  - Under (G3) ($u \approx v \in \Theta$): since $\Theta$ is linear, $v_{ST}(u^{\mathcal{E}})$ and $v_{ST}(v^{\mathcal{E}})$ are the evaluations of $u$ and $v$ in $(S; \{q_S\})$ at $\pi_{ST} \circ \mathcal{E}$, which are equal by (1).
  Thus $z_1 \sim z_2 \implies \pi_{ST}(z_1) = \pi_{ST}(z_2)$, so $z_1$ and $z_2$ cannot lie in opposite sets $S$ and $T$.
- *Separating $00$ from $10$ in $S$:* Define $\pi_S : Z \to S$ by $\pi_S(s) := s$ for $s \in S$ and $\pi_S(t) := 00$ for $t \in T$, and $v_S : \mathcal{T}_{\mathrm{ground}} \to S$ by $v_S(z) := \pi_S(z)$ and $v_S(q(\mathbf{z})) := q_S(\pi_S(\mathbf{z}))$.
  - Under (G1): $v_S(q(\mathbf{a})) = q_S(\mathbf{a}) = \pi_S(q_S(\mathbf{a})) = v_S(q_S(\mathbf{a}))$.
  - Under (G2): $v_S(q(\mathbf{b})) = q_S(00, \dots, 00) = 00 = \pi_S(q_T(\mathbf{b})) = v_S(q_T(\mathbf{b}))$.
  - Under (G3): $v_S(u^{\mathcal{E}}) = v_S(v^{\mathcal{E}})$ since $(S; \{q_S\}) \models \Theta$ evaluated at $\pi_S \circ \mathcal{E}$.
  Thus $00 \not\sim 10$.
- *Separating $01$ from $11$ in $T$:* Symmetrically, define $\pi_T : Z \to T$ by $\pi_T(t) := t$ for $t \in T$ and $\pi_T(s) := 01$ for $s \in S$, and $v_T : \mathcal{T}_{\mathrm{ground}} \to T$ by $v_T(z) := \pi_T(z)$ and $v_T(q(\mathbf{z})) := q_T(\pi_T(\mathbf{z}))$. By identical checks (using idempotency of $q_T$ and $(T; \{q_T\}) \models \Theta$), $v_T$ is invariant under (G1)–(G3), so $01 \not\sim 11$.

Hence every $\sim$-equivalence class contains at most one element of $Z$. Pick a selector $\rho : \mathcal{T}_{\mathrm{ground}}/{\sim} \to Z$ such that $\rho([z]_\sim) = z$ for all $z \in Z$, and define $q^{\mathbb{Z}}(\mathbf{z}) := \rho([q(\mathbf{z})]_\sim)$ for each symbol $q$ and $\mathbf{z} \in Z^m$. By (G1) and (G2), $q^{\mathbb{Z}}|_{S^m} = q_S$ and $q^{\mathbb{Z}}|_{T^m} = q_T$. Since $E_{\mathbb{Z}} \subseteq S \times T$, condition (2) ensures that every $q^{\mathbb{Z}}$ preserves $E_{\mathbb{Z}}$, so $q^{\mathbb{Z}} \in \mathrm{Pol}(\mathbb{Z})$. By (G3), every identity of $\Theta$ holds universally on $Z$. Thus $\mathbb{Z} \models \Theta$. $\square$

---

## 4. Theorem 1: Refutation of the Zigzag Characterization (`L2033`)

Consider the finite linear idempotent strong Maltsev condition $\Sigma_{\mathrm{BOOM}}$ in signature $\{g/2,\, f/4\}$ and **3 variables** $\{x, y, z\}$:
$$\Sigma_{\mathrm{BOOM}} := \Bigl\{\, g(x, y) \approx g(y, x),\quad f(x, y, z, z) \approx g(x, y),\quad f(x, y, y, z) \approx g(x, z),\quad g(x, x) \approx x,\quad f(x, x, x, x) \approx x \,\Bigr\}.$$
Notice that the second and third identities are **nonbalanced** (variable sets $\{x,y,z\}$ vs. $\{x,y\}$ and $\{x,z\}$) in **3 variables**, placing $\Sigma_{\mathrm{BOOM}}$ squarely at the minimal frontier outside `Theorem thm:preserved_conditions` (`L1030–1038`).

### Theorem 1
1. $\mathbb{Z} \models \Sigma_{\mathrm{BOOM}}$.
2. Let $\mathbb{E}_1 := (\{0, 1\}; \{(0, 1)\})$ be the 2-element single-edge digraph (a core). Then $\mathbb{E}_1 \models \Sigma_{\mathrm{BOOM}}$, yet $\mathcal{D}(\mathbb{E}_1) \not\models \Sigma_{\mathrm{BOOM}}$.
3. Moreover, $\mathcal{D}(\mathbb{Z}) \not\models \Sigma_{\mathrm{BOOM}}$ (so $\mathcal{D}$ fails to preserve $\Sigma_{\mathrm{BOOM}}$ even on the zigzag $\mathbb{Z}$ itself).

In particular, $\mathcal{D}(\cdot)$ does **not** preserve all linear idempotent Maltsev conditions holding in the zigzag $\mathbb{Z}$.

**Proof.**

*Part 1 ($\mathbb{Z} \models \Sigma_{\mathrm{BOOM}}$).*
Define $g^{\mathbb{Z}} : Z^2 \to Z$ and $f^{\mathbb{Z}} : Z^4 \to Z$ explicitly using the linear order $00 <_{\mathbb{Z}} 01 <_{\mathbb{Z}} 10 <_{\mathbb{Z}} 11$:
$$g^{\mathbb{Z}}(x, y) := \begin{cases} \max_{\le_{\mathbb{Z}}}(x, y) & \text{if } x, y \in S = \{00, 10\}, \\ \min_{\le_{\mathbb{Z}}}(x, y) & \text{otherwise}, \end{cases}$$
$$f^{\mathbb{Z}}(x, y, z, w) := \begin{cases} g^{\mathbb{Z}}(x, y) & \text{if } z = w, \\ g^{\mathbb{Z}}(x, w) & \text{if } y = z, \\ 10 & \text{if } z \neq w,\; y \neq z,\text{ and } x, y, z, w \in S, \\ 01 & \text{if } z \neq w,\; y \neq z,\text{ and } x, y, z, w \in T, \\ x & \text{otherwise}. \end{cases}$$
- *Well-definedness and identities:* If both $z = w$ and $y = z$, then $y = w$, so $g^{\mathbb{Z}}(x, y) = g^{\mathbb{Z}}(x, w)$. Clearly $g^{\mathbb{Z}}$ is commutative and idempotent, $f^{\mathbb{Z}}(x, x, x, x) = g^{\mathbb{Z}}(x, x) = x$, $f^{\mathbb{Z}}(x, y, z, z) = g^{\mathbb{Z}}(x, y)$, and $f^{\mathbb{Z}}(x, y, y, z) = g^{\mathbb{Z}}(x, z)$ for all $x, y, z \in Z$.
- *Polymorphism check for $g^{\mathbb{Z}}$:* Let $(a_1, b_1), (a_2, b_2) \in E_{\mathbb{Z}}$ (so $a_i \in S, b_i \in T$). If $g^{\mathbb{Z}}(a_1, a_2) = 10$, then $(10, b) \in E_{\mathbb{Z}}$ for every $b \in T$. If $g^{\mathbb{Z}}(a_1, a_2) = 00$, then $a_1 = a_2 = 00$, which forces $b_1 = b_2 = 01$ (the unique out-neighbor of $00$), so $g^{\mathbb{Z}}(b_1, b_2) = 01$ and $(00, 01) \in E_{\mathbb{Z}}$.
- *Polymorphism check for $f^{\mathbb{Z}}$:* Let $(a_i, b_i) \in E_{\mathbb{Z}}$ for $i \in \{1, 2, 3, 4\}$ (so $\mathbf{a} \in S^4, \mathbf{b} \in T^4$). We only need to rule out $f^{\mathbb{Z}}(\mathbf{a}) = 00$ together with $f^{\mathbb{Z}}(\mathbf{b}) = 11$ (as all other pairs in $S \times T$ are edges in $E_{\mathbb{Z}}$):
  - If $f^{\mathbb{Z}}(\mathbf{a}) = 00$: the third branch gives $10 \neq 00$, so either ($a_3 = a_4$ and $\max(a_1, a_2) = 00$) or ($a_2 = a_3$ and $\max(a_1, a_4) = 00$). In **both** cases, **$a_1 = 00$**.
  - If $f^{\mathbb{Z}}(\mathbf{b}) = 11$: the fourth branch gives $01 \neq 11$, so either ($b_3 = b_4$ and $\min(b_1, b_2) = 11$) or ($b_2 = b_3$ and $\min(b_1, b_4) = 11$). In **both** cases, **$b_1 = 11$**.
  - This contradicts $(a_1, b_1) \in E_{\mathbb{Z}}$, since $(00, 11) \notin E_{\mathbb{Z}}$.

Thus $g^{\mathbb{Z}}, f^{\mathbb{Z}} \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{Z})$ witness $\mathbb{Z} \models \Sigma_{\mathrm{BOOM}}$.

*Part 2 ($\mathbb{E}_1 \models \Sigma_{\mathrm{BOOM}}$ and $\mathcal{D}(\mathbb{E}_1) \not\models \Sigma_{\mathrm{BOOM}}$).*
First, $\mathbb{E}_1 = (\{0, 1\}; \{(0, 1)\})$ is a core (no constant map preserves $(0, 1)$). Identifying $\{0, 1\}$ with $S = \{00, 10\}$ ($0 \leftrightarrow 00, 1 \leftrightarrow 10$), the restrictions $g^{\mathbb{E}_1} := g^{\mathbb{Z}}|_S$ and $f^{\mathbb{E}_1} := f^{\mathbb{Z}}|_S$ satisfy $\Sigma_{\mathrm{BOOM}}$ and trivially preserve the singleton relation $\{(0, 1)\}$ by idempotency. Thus $\mathbb{E}_1 \models \Sigma_{\mathrm{BOOM}}$.

Now suppose for contradiction that $g, f \in \mathrm{Pol}_{\mathrm{id}}(\mathcal{D}(\mathbb{E}_1))$ witness $\mathcal{D}(\mathbb{E}_1) \models \Sigma_{\mathrm{BOOM}}$. In $\mathcal{D}(\mathbb{E}_1)$ ($A = \{0, 1\}$, $R = \{r = (0, 1)\}$, $k = 2$), there are two paths in $A \times R$:
- $e_0 = (0, (0, 1))$: slot $l = 1$ is a single edge ($0 = r_1$), slot $l = 2$ is a zigzag ($0 \neq r_2$);
- $e_1 = (1, (0, 1))$: slot $l = 1$ is a zigzag ($1 \neq r_1$), slot $l = 2$ is a single edge ($1 = r_2$).

By Step 1 of Lemma 1, $g|_A : \{0, 1\}^2 \to \{0, 1\}$ is idempotent and commutative, so either $g|_A(0, 1) = 1$ or $g|_A(0, 1) = 0$:
- *Case 2a ($g|_A(0, 1) = 1$):* Work at slot $l = 1$, where $\mathbb{P}_{e_0, 1} = (u \to v)$ is a single edge and $\mathbb{P}_{e_1, 1} = (00 \to 01 \leftarrow 10 \to 11)$ is a zigzag. Since $(g|_A)^{(3)}(e_0, e_1) = (g|_A(0, 1), (0, 1)) = e_1$, **Lemma 1** ($r = 1$) gives:
  $$g(u, 00_{e_1}) = 00_{e_1} \qquad\text{and}\qquad g(v, 11_{e_1}) = 11_{e_1}.$$
  Consider the two 4-tuples in $\mathcal{D}(\mathbb{E}_1)^4$:
  $$\mathbf{c} := (u,\; 00_{e_1},\; 10_{e_1},\; 10_{e_1}), \qquad \mathbf{d} := (v,\; 01_{e_1},\; 01_{e_1},\; 11_{e_1}).$$
  Every coordinate is an edge of $\mathcal{D}(\mathbb{E}_1)$: $u \to v$, $00_{e_1} \to 01_{e_1}$, $10_{e_1} \to 01_{e_1}$, and $10_{e_1} \to 11_{e_1}$. Hence $\mathbf{c} \to \mathbf{d}$ in $\mathcal{D}(\mathbb{E}_1)^4$. Applying $\Sigma_{\mathrm{BOOM}}$ and Lemma 1:
  $$f(\mathbf{c}) = f(u, 00_{e_1}, 10_{e_1}, 10_{e_1}) = g(u, 00_{e_1}) = 00_{e_1},$$
  $$f(\mathbf{d}) = f(v, 01_{e_1}, 01_{e_1}, 11_{e_1}) = g(v, 11_{e_1}) = 11_{e_1}.$$
  Since $f \in \mathrm{Pol}(\mathcal{D}(\mathbb{E}_1))$, we must have $00_{e_1} = f(\mathbf{c}) \to f(\mathbf{d}) = 11_{e_1}$ in $\mathcal{D}(\mathbb{E}_1)$, contradicting $(00_{e_1}, 11_{e_1}) \notin E(\mathcal{D}(\mathbb{E}_1))$.
- *Case 2b ($g|_A(0, 1) = 0$):* Symmetrically, work at slot $l = 2$, where $\mathbb{P}_{e_1, 2} = (u' \to v')$ is a single edge and $\mathbb{P}_{e_0, 2}$ is a zigzag, and $(g|_A)^{(3)}(e_1, e_0) = (g|_A(1, 0), (0, 1)) = e_0$. By Lemma 1, $g(u', 00_{e_0}) = 00_{e_0}$ and $g(v', 11_{e_0}) = 11_{e_0}$. The edge $(u', 00_{e_0}, 10_{e_0}, 10_{e_0}) \to (v', 01_{e_0}, 01_{e_0}, 11_{e_0})$ in $\mathcal{D}(\mathbb{E}_1)^4$ then forces $00_{e_0} \to 11_{e_0}$ in $\mathcal{D}(\mathbb{E}_1)$, contradiction.

Therefore $\mathcal{D}(\mathbb{E}_1) \not\models \Sigma_{\mathrm{BOOM}}$.

*Part 3 ($\mathcal{D}(\mathbb{Z}) \not\models \Sigma_{\mathrm{BOOM}}$).*
Suppose $g, f \in \mathrm{Pol}_{\mathrm{id}}(\mathcal{D}(\mathbb{Z}))$ witness $\mathcal{D}(\mathbb{Z}) \models \Sigma_{\mathrm{BOOM}}$. By Step 1 of Lemma 1, $g|_Z \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{Z})$ is commutative and preserves the pp-definable subset $S = \{00, 10\}$, so $g|_Z(00, 10) \in \{00, 10\}$:
- If $g|_Z(00, 10) = 10$: let $e_1 = (00, (00, 01))$ (single edge $u \to v$ at slot $l = 1$) and $e_2 = (10, (00, 01))$ (zigzag at slot $l = 1$). Since $g|_Z$ is idempotent on $(00, 01) \in E_{\mathbb{Z}}$, $(g|_Z)^{(3)}(e_1, e_2) = (10, (00, 01)) = e_2$ (zigzag at slot $l = 1$). Lemma 1 and the edge $(u, 00_{e_2}, 10_{e_2}, 10_{e_2}) \to (v, 01_{e_2}, 01_{e_2}, 11_{e_2})$ force $00_{e_2} \to 11_{e_2}$ in $\mathcal{D}(\mathbb{Z})$, contradiction.
- If $g|_Z(00, 10) = 00$: let $e_1 = (10, (10, 11))$ (single edge $u' \to v'$ at slot $l = 1$) and $e_2 = (00, (10, 11))$ (zigzag at slot $l = 1$). Then $(g|_Z)^{(3)}(e_1, e_2) = (00, (10, 11)) = e_2$ (zigzag at slot $l = 1$). Lemma 1 and the edge $(u', 00_{e_2}, 10_{e_2}, 10_{e_2}) \to (v', 01_{e_2}, 01_{e_2}, 11_{e_2})$ force $00_{e_2} \to 11_{e_2}$ in $\mathcal{D}(\mathbb{Z})$, contradiction. $\square$

---

## 5. Theorem 2: Failure of Upward Closure and Impossibility of Any Template-Satisfaction Characterization

Consider the finite linear idempotent strong Maltsev condition $\Sigma_{\mathrm{SEP}}$ in signature $\{g/3,\, f/5\}$ and **4 variables** $\{x_1, x_2, y, z\}$:
$$\Sigma_{\mathrm{SEP}} := \Bigl\{\, g(x, y, z) \approx g(y, x, z),\quad f(x_1, x_2, y, z, z) \approx g(x_1, x_2, y),\quad f(x_1, x_2, y, y, z) \approx g(x_1, x_2, z),\quad g(x, x, x) \approx x,\quad f(x, x, x, x, x) \approx x \,\Bigr\}.$$
Recall $\mathrm{WNU}(2) = \{h(x, y) \approx h(y, x),\, h(x, x) \approx x\}$ and $\mathrm{Maltsev} = \{p(x, y, y) \approx x,\, p(x, x, y) \approx y,\, p(x, x, x) \approx x\}$.

### Theorem 2
1. **Syntactic entailments:** Both $\mathrm{WNU}(2) \vdash \Sigma_{\mathrm{SEP}}$ and $\mathrm{Maltsev} \vdash \Sigma_{\mathrm{SEP}}$. In particular, $\Sigma_{\mathrm{SEP}}$ holds in the 2-element semilattice $(\{0,1\}; \wedge)$, the 2-element distributive lattice $(\{0,1\}; \wedge, \vee)$, $\mathbb{Z}$, and $\mathcal{D}(\mathbb{E}_1)$, as well as in the 2-element directed 2-cycle $\mathbb{C}_2 = (\{0, 1\}; \{(0, 1), (1, 0)\})$ and Bulín et al.'s rigid core $\mathbb{Z}_2^{\mathrm{core}} = (\{0, 1\}; \{(0,0,0,1), (0,1,1,1), (1,0,1,1), (1,1,0,1)\})$ (Example `eg:fsp`, `L2002–2014`).
2. **Collapse on subdirect structures:** Let $\mathbb{A} = (A; R)$ be any finite relational structure with $k$-ary relation $R \subseteq A^k$ having at least one surjective coordinate projection ($\pi_l(R) = A$ for some $l \in [k]$). Then:
   $$\mathcal{D}(\mathbb{A}) \models \Sigma_{\mathrm{SEP}} \iff \mathbb{A} \models \mathrm{WNU}(2).$$
3. **Concrete core separations:** Both $\mathbb{C}_2 \models \Sigma_{\mathrm{SEP}}$ and $\mathbb{Z}_2^{\mathrm{core}} \models \Sigma_{\mathrm{SEP}}$, yet $\mathcal{D}(\mathbb{C}_2) \not\models \Sigma_{\mathrm{SEP}}$ and $\mathcal{D}(\mathbb{Z}_2^{\mathrm{core}}) \not\models \Sigma_{\mathrm{SEP}}$. Hence $\Sigma_{\mathrm{SEP}} \notin \mathcal{P}_{\mathcal{D}}$.

**Proof.**

*Part 1.* If $h \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{B})$ witnesses $\mathbb{B} \models \mathrm{WNU}(2)$, define $g(x_1, x_2, y) := h(x_1, x_2)$ and $f(x_1, x_2, y, z, w) := h(x_1, x_2)$ (adding dummy coordinates preserves polymorphisms); all identities of $\Sigma_{\mathrm{SEP}}$ hold trivially. If $p \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{B})$ witnesses $\mathbb{B} \models \mathrm{Maltsev}$, define $g(x_1, x_2, y) := y$ (3rd projection) and $f(x_1, x_2, y, z, w) := p(y, z, w)$; then $g(x, y, z) = z = g(y, x, z)$, $f(x_1, x_2, y, z, z) = p(y, z, z) = y = g(x_1, x_2, y)$, and $f(x_1, x_2, y, y, z) = p(y, y, z) = z = g(x_1, x_2, z)$. Since $\mathbb{Z}$ has $\mathrm{WNU}(2)$ ($x \wedge y$) and $\mathbb{E}_1$ has $\mathrm{WNU}(2)$, `thm:preserved_conditions` gives $\mathcal{D}(\mathbb{E}_1) \models \mathrm{WNU}(2)$, hence $\mathcal{D}(\mathbb{E}_1) \models \Sigma_{\mathrm{SEP}}$. Both $\mathbb{C}_2$ and $\mathbb{Z}_2^{\mathrm{core}}$ admit the Maltsev polymorphism $p(x, y, z) = x \oplus y \oplus z \pmod 2$, so both satisfy $\Sigma_{\mathrm{SEP}}$.

*Part 2.*
- ($\Longleftarrow$): If $\mathbb{A} \models \mathrm{WNU}(2)$, then since $\mathrm{WNU}(2)$ is linear, idempotent, balanced, and satisfied by $\mathbb{Z}$, `Theorem thm:preserved_conditions` (`L1030–1038`) gives $\mathcal{D}(\mathbb{A}) \models \mathrm{WNU}(2)$. By Part 1, $\mathcal{D}(\mathbb{A}) \models \Sigma_{\mathrm{SEP}}$.
- ($\Longrightarrow$): Suppose $g, f \in \mathrm{Pol}_{\mathrm{id}}(\mathcal{D}(\mathbb{A}))$ witness $\mathcal{D}(\mathbb{A}) \models \Sigma_{\mathrm{SEP}}$, and let $l \in [k]$ satisfy $\pi_l(R) = A$. Consider $g|_A \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{A})$.
  - *Case A:* The 3rd argument of $g|_A(x_1, x_2, y)$ is inessential (i.e., $g|_A(a_1, a_2, b) = g|_A(a_1, a_2, b')$ for all $a_1, a_2, b, b' \in A$). Define $h(x_1, x_2) := g|_A(x_1, x_2, x_1) \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{A})$. Then $h(x, x) = x$ and $h(x_1, x_2) = g|_A(x_1, x_2, x_1) = g|_A(x_1, x_2, x_2) = g|_A(x_2, x_1, x_2) = h(x_2, x_1)$, so $\mathbb{A} \models \mathrm{WNU}(2)$.
  - *Case B:* The 3rd argument of $g|_A$ is essential: there exist $c_1, c_2, a_0, b_0 \in A$ such that $g|_A(c_1, c_2, a_0) \neq g|_A(c_1, c_2, b_0)$ (in particular, $a_0 \neq b_0$). Since $\pi_l(R) = A$, there exist tuples $\mathbf{r}^1, \mathbf{r}^2, \mathbf{r}^3 \in R$ with $(r^1)_l = c_1$, $(r^2)_l = c_2$, and $(r^3)_l = b_0$. Set
    $$e_1 := (c_1, \mathbf{r}^1), \qquad e_2 := (c_2, \mathbf{r}^2), \qquad e_3 := (a_0, \mathbf{r}^3) \in A \times R.$$
    At slot $l$, $\mathbb{P}_{e_1, l} = (u_1 \to v_1)$ and $\mathbb{P}_{e_2, l} = (u_2 \to v_2)$ are single edges, while $\mathbb{P}_{e_3, l}$ is a zigzag ($a_0 \neq b_0$). For $e_{\mathrm{out}} := (g|_A)^{(k+1)}(e_1, e_2, e_3) = (a_{\mathrm{out}}, \mathbf{r}^{\mathrm{out}})$, we have $a_{\mathrm{out}} = g|_A(c_1, c_2, a_0) \neq g|_A(c_1, c_2, b_0) = (r^{\mathrm{out}})_l$, so $\mathbb{P}_{e_{\mathrm{out}}, l}$ is also a zigzag. By **Lemma 1** ($r = 2$),
    $$g(u_1, u_2, 00_{e_3}) = 00_{e_{\mathrm{out}}} \qquad\text{and}\qquad g(v_1, v_2, 11_{e_3}) = 11_{e_{\mathrm{out}}}.$$
    Consider the edge $\mathbf{c} \to \mathbf{d}$ in $\mathcal{D}(\mathbb{A})^5$ given by
    $$\mathbf{c} := (u_1, u_2, 00_{e_3}, 10_{e_3}, 10_{e_3}) \longrightarrow \mathbf{d} := (v_1, v_2, 01_{e_3}, 01_{e_3}, 11_{e_3}).$$
    By $\Sigma_{\mathrm{SEP}}$ and Lemma 1, $f(\mathbf{c}) = g(u_1, u_2, 00_{e_3}) = 00_{e_{\mathrm{out}}}$ and $f(\mathbf{d}) = g(v_1, v_2, 11_{e_3}) = 11_{e_{\mathrm{out}}}$, contradicting $(00_{e_{\mathrm{out}}}, 11_{e_{\mathrm{out}}}) \notin E(\mathcal{D}(\mathbb{A}))$. Hence Case B is impossible.

*Part 3.* Both $\mathbb{C}_2$ and $\mathbb{Z}_2^{\mathrm{core}}$ satisfy $\pi_1(R) = \{0, 1\} = A$. Neither satisfies $\mathrm{WNU}(2)$: for $\mathbb{C}_2$, a commutative binary polymorphism $h$ must satisfy $h(0, 1) = h(1, 0)$ while preserving $\neq$ forces $h(0, 1) \neq h(1, 0)$; for $\mathbb{Z}_2^{\mathrm{core}}$, every polymorphism preserves $x \oplus y = z$ and $w = 1$, hence is an odd-size XOR, whereas no binary odd-size XOR is commutative ($x$ and $y$ are the only two). By Parts 1 and 2, $\mathcal{D}(\mathbb{C}_2) \not\models \Sigma_{\mathrm{SEP}}$ and $\mathcal{D}(\mathbb{Z}_2^{\mathrm{core}}) \not\models \Sigma_{\mathrm{SEP}}$. $\square$

### Corollary 2.1 (Failure of Upward Closure & Impossibility of Any Test-Class Characterization)
1. The class $\mathcal{P}_{\mathcal{D}}$ is **not upward-closed** under syntactic entailment of linear idempotent strong Maltsev conditions: $\mathrm{WNU}(2) \in \mathcal{P}_{\mathcal{D}}$ and $\mathrm{WNU}(2) \vdash \Sigma_{\mathrm{SEP}}$, yet $\Sigma_{\mathrm{SEP}} \notin \mathcal{P}_{\mathcal{D}}$.
2. There exists **no** class $\mathcal{C}$ of algebras, clones, minions, or relational structures (finite or infinite) such that for every linear idempotent strong Maltsev condition $\Sigma$,
   $$\Sigma \in \mathcal{P}_{\mathcal{D}} \iff (\forall \mathbb{B} \in \mathcal{C},\; \mathbb{B} \models \Sigma).$$

**Proof.**
For any class $\mathcal{C}$, the set $\{\Sigma : \forall \mathbb{B} \in \mathcal{C},\; \mathbb{B} \models \Sigma\}$ is upward-closed under $\vdash$: if $\mathcal{C} \models \Sigma_1$ and $\Sigma_1 \vdash \Sigma_2$, then $\mathcal{C} \models \Sigma_2$. Since $\mathrm{WNU}(2) \in \mathcal{P}_{\mathcal{D}}$ and $\mathrm{WNU}(2) \vdash \Sigma_{\mathrm{SEP}}$, any such class $\mathcal{C}$ would satisfy $\mathcal{C} \models \Sigma_{\mathrm{SEP}}$, contradicting $\Sigma_{\mathrm{SEP}} \notin \mathcal{P}_{\mathcal{D}}$. $\square$

---

## 6. Theorem 3: General Join-Obstruction Theorem

Theorem 2 is a single instance of a general obstruction that applies to **every** single-symbol linear idempotent strong Maltsev condition $\Psi \in \mathcal{P}_{\mathcal{D}}$ and **every** $\mathbb{Z}$-unsatisfiable condition $\Theta$.

Let $\Psi$ be a finite linear idempotent strong Maltsev condition in a single $r$-ary operation symbol $h$ ($r \ge 1$) such that $\Psi \in \mathcal{P}_{\mathcal{D}}$ (for example, any balanced single-symbol condition such as $\mathrm{WNU}(m)$, $\mathrm{TSI}(m)$, $\mathrm{Cyclic}(m)$, or 4-ary Siggers, or any 2-variable $\mathbb{Z}$-valid single-symbol condition such as $\mathrm{NU}(m)$). Let $\Theta$ be any consistent finite linear idempotent strong Maltsev condition in operation symbols $\mathcal{Q}$ (disjoint from $\{g\}$, all arities $\ge 1$, with every identity involving at least one operation symbol) such that $\mathbb{Z} \not\models \Theta$.

Define the **$\Psi$-join** $\Theta^{\Psi}$ in signature $\{g/(r+1)\} \cup \{\tilde{q}/(r + \mathrm{ar}(q)) : q \in \mathcal{Q}\}$ to consist of:
1. **Idempotency:** $g(x, \dots, x) \approx x$, and $\tilde{q}(x, \dots, x) \approx x$ for every $q \in \mathcal{Q}$.
2. **Padded $\Psi$-identities on $g$:** Fixing a fresh variable $v$ not occurring in $\Psi$:
   - for each identity $h(\mathbf{u}) \approx h(\mathbf{w})$ in $\Psi$, include $g(\mathbf{u}, v) \approx g(\mathbf{w}, v)$;
   - for each identity $h(\mathbf{u}) \approx x$ in $\Psi$, include $g(\mathbf{u}, v) \approx g(x, \dots, x, v)$.
3. **Padded $\Theta$-identities on $\{\tilde{q}\}$:** Fixing $r$ distinct fresh variables $x_1, \dots, x_r$ not occurring in $\Theta$:
   - for each identity $q(\mathbf{u}) \approx q'(\mathbf{w})$ in $\Theta$, include $\tilde{q}(x_1, \dots, x_r, \mathbf{u}) \approx \tilde{q}'(x_1, \dots, x_r, \mathbf{w})$;
   - for each identity $q(\mathbf{u}) \approx y$ in $\Theta$ (including $q(y, \dots, y) \approx y$), include $\tilde{q}(x_1, \dots, x_r, \mathbf{u}) \approx g(x_1, \dots, x_r, y)$.

Clearly $\Theta^{\Psi}$ is a finite linear idempotent strong Maltsev condition. (For $\Psi = \mathrm{WNU}(2)$ and $\Theta = \mathrm{Maltsev}$, omitting the redundant padded idempotency $\tilde{p}(x_1, x_2, y, y, y) \approx g(x_1, x_2, y)$ which already follows from $\tilde{p}(x_1, x_2, y, z, z) \approx g(x_1, x_2, y)$ at $z = y$, $\Theta^{\Psi}$ is precisely $\Sigma_{\mathrm{SEP}}$.)

### Theorem 3
Under the hypotheses above ($\Psi \in \mathcal{P}_{\mathcal{D}}$ single-symbol of arity $r \ge 1$, and $\Theta$ finite linear idempotent with $\mathbb{Z} \not\models \Theta$):
1. $\Psi \vdash \Theta^{\Psi}$ and $\Theta \vdash \Theta^{\Psi}$.
2. For every finite relational structure $\mathbb{A} = (A; R)$ ($R \subseteq A^k$) with $\pi_l(R) = A$ for some $l \in [k]$:
   $$\mathcal{D}(\mathbb{A}) \models \Theta^{\Psi} \iff \mathbb{A} \models \Psi.$$
3. Consequently, $\Theta^{\Psi} \in \mathcal{P}_{\mathcal{D}} \implies (\Theta \models_{\mathrm{fin}} \Psi)$.

**Proof.**

*Part 1.* Given $h^{\mathbb{B}} \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{B})$ witnessing $\mathbb{B} \models \Psi$, setting $g(x_1, \dots, x_r, v) := h^{\mathbb{B}}(x_1, \dots, x_r)$ and $\tilde{q}(x_1, \dots, x_r, \mathbf{y}) := h^{\mathbb{B}}(x_1, \dots, x_r)$ witnesses $\mathbb{B} \models \Theta^{\Psi}$. Given $\{q^{\mathbb{B}}\} \subseteq \mathrm{Pol}_{\mathrm{id}}(\mathbb{B})$ witnessing $\mathbb{B} \models \Theta$, setting $g(x_1, \dots, x_r, v) := v$ and $\tilde{q}(x_1, \dots, x_r, \mathbf{y}) := q^{\mathbb{B}}(\mathbf{y})$ witnesses $\mathbb{B} \models \Theta^{\Psi}$.

*Part 2.*
- ($\Longleftarrow$): If $\mathbb{A} \models \Psi$, then $\mathcal{D}(\mathbb{A}) \models \Psi$ (since $\Psi \in \mathcal{P}_{\mathcal{D}}$), hence $\mathcal{D}(\mathbb{A}) \models \Theta^{\Psi}$ by Part 1.
- ($\Longrightarrow$): Suppose $g, \{\tilde{q}\} \subseteq \mathrm{Pol}_{\mathrm{id}}(\mathcal{D}(\mathbb{A}))$ witness $\mathcal{D}(\mathbb{A}) \models \Theta^{\Psi}$. Consider $g|_A \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{A})$.
  - *Case A:* The $(r+1)$-st coordinate $v$ is inessential in $g|_A(x_1, \dots, x_r, v)$. Define $h^{\mathbb{A}}(x_1, \dots, x_r) := g|_A(x_1, \dots, x_r, x_1) \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{A})$. By Group (2) of $\Theta^{\Psi}$ and inessentiality of $v$, $h^{\mathbb{A}}$ satisfies every identity $h(\mathbf{u}) \approx h(\mathbf{w})$ (via $g|_A(\mathbf{u}, u_1) = g|_A(\mathbf{u}, v) = g|_A(\mathbf{w}, v) = g|_A(\mathbf{w}, w_1)$) and every identity $h(\mathbf{u}) \approx x$ (via $g|_A(\mathbf{u}, u_1) = g|_A(\mathbf{u}, x) = g|_A(x, \dots, x, x) = x$), plus idempotency. Thus $\mathbb{A} \models \Psi$.
  - *Case B:* The $(r+1)$-st coordinate $v$ is essential in $g|_A$: there exist $c_1, \dots, c_r, a_0, b_0 \in A$ with $g|_A(c_1, \dots, c_r, a_0) \neq g|_A(c_1, \dots, c_r, b_0)$ (hence $a_0 \neq b_0$). Since $\pi_l(R) = A$, pick $\mathbf{r}^1, \dots, \mathbf{r}^{r+1} \in R$ with $(r^i)_l = c_i$ ($i \in [r]$) and $(r^{r+1})_l = b_0$, and set $e_i := (c_i, \mathbf{r}^i)$ ($i \in [r]$) and $e_{r+1} := (a_0, \mathbf{r}^{r+1})$. At slot $l$, each $\mathbb{P}_{e_i, l} = (u_i \to v_i)$ ($i \in [r]$) is a single edge, while $\mathbb{P}_{e_{r+1}, l}$ and $\mathbb{P}_{e_{\mathrm{out}}, l}$ (where $e_{\mathrm{out}} := (g|_A)^{(k+1)}(e_1, \dots, e_{r+1})$) are zigzags. By **Lemma 1**,
    $$g(\mathbf{u}, 00_{e_{r+1}}) = 00_{e_{\mathrm{out}}},\;\; g(\mathbf{v}, 01_{e_{r+1}}) = 01_{e_{\mathrm{out}}},\;\; g(\mathbf{u}, 10_{e_{r+1}}) = 10_{e_{\mathrm{out}}},\;\; g(\mathbf{v}, 11_{e_{r+1}}) = 11_{e_{\mathrm{out}}},$$
    writing $\mathbf{u} := (u_1, \dots, u_r)$ and $\mathbf{v} := (v_1, \dots, v_r)$.

    Now fix any $m$-ary symbol $q \in \mathcal{Q}$. Write $S_{e} := \{00_e, 10_e\}$ and $T_{e} := \{01_e, 11_e\}$ for any zigzag $\mathbb{P}_{e, l}$.
    - For **every** $\mathbf{y} = (y_1, \dots, y_m) \in S_{e_{r+1}}^m$, because both $00_{e_{r+1}} \to 01_{e_{r+1}}$ and $10_{e_{r+1}} \to 01_{e_{r+1}}$ are edges of $\mathcal{D}(\mathbb{A})$, we have the edge
      $$(\mathbf{u},\, y_1, \dots, y_m) \longrightarrow (\mathbf{v},\, 01_{e_{r+1}}, \dots, 01_{e_{r+1}}) \quad \text{in } \mathcal{D}(\mathbb{A})^{r+m}.$$
      By Group (3) (padded idempotency of $q$) and Lemma 1, $\tilde{q}(\mathbf{v}, 01_{e_{r+1}}, \dots, 01_{e_{r+1}}) = g(\mathbf{v}, 01_{e_{r+1}}) = 01_{e_{\mathrm{out}}}$. Since $\tilde{q} \in \mathrm{Pol}(\mathcal{D}(\mathbb{A}))$, it follows that $\tilde{q}(\mathbf{u}, \mathbf{y}) \to 01_{e_{\mathrm{out}}}$ in $\mathcal{D}(\mathbb{A})$. Because $01_{e_{\mathrm{out}}}$ is a strictly interior vertex of the zigzag $\mathbb{P}_{e_{\mathrm{out}}, l}$ (not identified with adjacent segments or with $A \cup R$), its **only** in-neighbors in all of $\mathcal{D}(\mathbb{A})$ are $00_{e_{\mathrm{out}}}$ and $10_{e_{\mathrm{out}}}$. Therefore $\tilde{q}(\mathbf{u}, \mathbf{y}) \in S_{e_{\mathrm{out}}}$ for all $\mathbf{y} \in S_{e_{r+1}}^m$.
    - Symmetrically, for **every** $\mathbf{y}' = (y'_1, \dots, y'_m) \in T_{e_{r+1}}^m$, because both $10_{e_{r+1}} \to 01_{e_{r+1}}$ and $10_{e_{r+1}} \to 11_{e_{r+1}}$ are edges, we have $(\mathbf{u}, 10_{e_{r+1}}, \dots, 10_{e_{r+1}}) \to (\mathbf{v}, \mathbf{y}')$, whence $10_{e_{\mathrm{out}}} = g(\mathbf{u}, 10_{e_{r+1}}) = \tilde{q}(\mathbf{u}, 10_{e_{r+1}}, \dots, 10_{e_{r+1}}) \to \tilde{q}(\mathbf{v}, \mathbf{y}')$. Because $10_{e_{\mathrm{out}}}$ is a strictly interior vertex of $\mathbb{P}_{e_{\mathrm{out}}, l}$, its **only** out-neighbors in all of $\mathcal{D}(\mathbb{A})$ are $01_{e_{\mathrm{out}}}$ and $11_{e_{\mathrm{out}}}$, so $\tilde{q}(\mathbf{v}, \mathbf{y}') \in T_{e_{\mathrm{out}}}$ for all $\mathbf{y}' \in T_{e_{r+1}}^m$.

    Pulling back via $\Phi_{e_{r+1}}$ and $\Phi_{e_{\mathrm{out}}}$, define $q_S : S^m \to S$ and $q_T : T^m \to T$ by
    $$q_S(a_1, \dots, a_m) := \Phi_{e_{\mathrm{out}}}\bigl(\tilde{q}(\mathbf{u},\, \Phi_{e_{r+1}}^{-1}(a_1), \dots, \Phi_{e_{r+1}}^{-1}(a_m))\bigr),$$
    $$q_T(b_1, \dots, b_m) := \Phi_{e_{\mathrm{out}}}\bigl(\tilde{q}(\mathbf{v},\, \Phi_{e_{r+1}}^{-1}(b_1), \dots, \Phi_{e_{r+1}}^{-1}(b_m))\bigr).$$
    By Group (3) and Lemma 1 ($\Phi_{e_{\mathrm{out}}}(g(\mathbf{u}, \Phi_{e_{r+1}}^{-1}(a))) = a$ for $a \in S$ and $\Phi_{e_{\mathrm{out}}}(g(\mathbf{v}, \Phi_{e_{r+1}}^{-1}(b))) = b$ for $b \in T$), we have $(S; \{q_S\}) \models \Theta$ and $(T; \{q_T\}) \models \Theta$. Moreover, whenever $a_j \to b_j$ in $\mathbb{Z}$ for all $j \in [m]$, since $u_i \to v_i$ for all $i \in [r]$ and $\tilde{q} \in \mathrm{Pol}(\mathcal{D}(\mathbb{A}))$, we have $q_S(\mathbf{a}) \to q_T(\mathbf{b})$ in $\mathbb{Z}$. By **Lemma 2**, this implies $\mathbb{Z} \models \Theta$, contradicting $\mathbb{Z} \not\models \Theta$. Hence Case B is impossible.

*Part 3.* Assume $\Theta^{\Psi} \in \mathcal{P}_{\mathcal{D}}$, and let $\mathbb{A} = (A; R_1, \dots, R_n)$ be any finite relational structure with $\mathbb{A} \models \Theta$ ($A \neq \emptyset$). Dropping any empty relations $R_i = \emptyset$ does not change $\mathrm{Pol}(\mathbb{A})$ (every operation preserves $\emptyset$). Let $\mathbb{A}' := (A; R')$, where $R'$ is the Cartesian product of all nonempty relations of $\mathbb{A}$ together with the unary full relation $A$ (so $R' = A$ if $\mathbb{A}$ has no nonempty relations). By `Example example:1` (`L601–620`), $\mathrm{Pol}(\mathbb{A}') = \mathrm{Pol}(\mathbb{A})$, and $R'$ is nonempty with surjective last coordinate projection $\pi_{k'}(R') = A$. Then $\mathbb{A} \models \Theta \implies \mathbb{A}' \models \Theta \implies \mathbb{A}' \models \Theta^{\Psi}$ (Part 1) $\implies \mathcal{D}(\mathbb{A}') \models \Theta^{\Psi}$ (since $\Theta^{\Psi} \in \mathcal{P}_{\mathcal{D}}$) $\implies \mathbb{A}' \models \Psi$ (Part 2) $\implies \mathbb{A} \models \Psi$. Thus $\Theta \models_{\mathrm{fin}} \Psi$. $\square$

### Corollary 3.1 (Infinite Non-Upward-Closed Family Above Every $\mathrm{WNU}(m)$ and $\mathrm{TSI}(m)$)
For every integer $m \ge 2$, let $\Psi \in \{\mathrm{WNU}(m),\, \mathrm{TSI}(m)\}$. Then $\Psi \in \mathcal{P}_{\mathcal{D}}$ and $\Psi \vdash \mathrm{Maltsev}^{\Psi}$, yet $\mathrm{Maltsev}^{\Psi} \notin \mathcal{P}_{\mathcal{D}}$.

**Proof.**
Both $\mathrm{WNU}(m)$ and $\mathrm{TSI}(m)$ are balanced, single-symbol, and satisfied by $\mathbb{Z}$ (`Lemma lemma:zigzag (ii)`), so $\Psi \in \mathcal{P}_{\mathcal{D}}$ by `Theorem thm:preserved_conditions`, while $\mathbb{Z} \not\models \mathrm{Maltsev}$ (`L1128`). Pick any prime $p \mid m$, and consider the finite relational structure
$$\mathbb{Z}_p^{\mathrm{core}} := \bigl(\mathbb{Z}_p;\; R_p^{\mathrm{core}}\bigr), \qquad R_p^{\mathrm{core}} := \bigl\{(x, y, (x + y) \bmod p,\; 1) : x, y \in \mathbb{Z}_p\bigr\} \subseteq \mathbb{Z}_p^4.$$
- *Coreness (rigidity):* Any endomorphism $h$ of $\mathbb{Z}_p^{\mathrm{core}}$ satisfies $h(1) = 1$ (from coordinate 4), $h(0) + h(0) \equiv h(0) \pmod p \implies h(0) = 0$, and $h(x + y) \equiv h(x) + h(y) \pmod p$, hence $h = \mathrm{id}_{\mathbb{Z}_p}$.
- *Polymorphisms:* Every $n$-ary idempotent polymorphism $f \in \mathrm{Pol}_{\mathrm{id}}(\mathbb{Z}_p^{\mathrm{core}})$ satisfies $f(\mathbf{0}) = 0$ and $f(\mathbf{x} + \mathbf{y}) \equiv f(\mathbf{x}) + f(\mathbf{y}) \pmod p$ (preserving coordinates 1–3), so $f(x_1, \dots, x_n) \equiv \sum_{i=1}^n c_i x_i \pmod p$ with $c_i := f(\mathbf{e}_i)$, and $f(\mathbf{1}) = 1$ forces $\sum_{i=1}^n c_i \equiv 1 \pmod p$.
- *Maltsev holds, $\mathrm{WNU}(m)$ fails:* The operation $x - y + z \pmod p$ witnesses $\mathbb{Z}_p^{\mathrm{core}} \models \mathrm{Maltsev}$. On the other hand, if $h(x_1, \dots, x_m) \equiv \sum_{i=1}^m c_i x_i \pmod p$ satisfied $\mathrm{WNU}(m)$, then $h(y, x, \dots, x) = h(x, y, x, \dots, x) = \dots = h(x, \dots, x, y)$ at $(x, y) = (0, 1)$ forces $c_1 \equiv c_2 \equiv \dots \equiv c_m \equiv c \pmod p$, yielding $1 \equiv \sum_{i=1}^m c_i \equiv m c \equiv 0 \pmod p$ (since $p \mid m$), contradiction. Since $\mathrm{TSI}(m) \vdash \mathrm{WNU}(m)$, $\mathbb{Z}_p^{\mathrm{core}} \not\models \Psi$.

Since $\pi_1(R_p^{\mathrm{core}}) = \mathbb{Z}_p$, Theorem 3 gives $\mathrm{Maltsev}^{\Psi} \notin \mathcal{P}_{\mathcal{D}}$ (explicitly witnessed by $\mathbb{Z}_p^{\mathrm{core}} \models \mathrm{Maltsev}^{\Psi}$ and $\mathcal{D}(\mathbb{Z}_p^{\mathrm{core}}) \not\models \mathrm{Maltsev}^{\Psi}$). $\square$

---

## 7. Remarks on `L480` Terminology and Companion Question `L2097–2104`

1. **Exact scope of `thm:preserved_conditions` (`L480`):** Bulín et al. define an identity $u \approx v$ to be *balanced* iff $\mathrm{var}(u) = \mathrm{var}(v)$ (standardly called *regular*, not equal variable multiplicities). Thus every regular $\ge 3$-variable linear idempotent condition holding in $\mathbb{Z}$ — including 4-ary Siggers $s(a, r, e, a) \approx s(r, a, r, e)$ — is already preserved by `thm:preserved_conditions` (`Claim 2`, `L1483–1524`). Our $\Sigma_{\mathrm{BOOM}}$ in Theorem 1 (3 variables, non-regular) is therefore minimal outside `thm:preserved_conditions`.
2. **Feder–Vardi Theorem 13 on digraphs (`L880–882`, `L2097–2104`):** As Bulín et al. remark at `L880–882`, when applied to digraphs, $\mathcal{D}(\cdot)$ is identical to Feder and Vardi's Theorem 13 digraph construction. Because $\mathrm{WNU}(k)$ is linear, idempotent, balanced, and satisfied by $\mathbb{Z}$ for every $k \ge 2$, `thm:preserved_conditions` directly implies that $\mathcal{D}(\cdot)$ (and hence Feder–Vardi Theorem 13 on digraphs) preserves the **exact set of WNU arities** $\{k \ge 2 : \mathbb{A} \models \mathrm{WNU}(k)\}$ (e.g., $\mathbb{Z}_3^{\mathrm{core}}$ satisfies $\mathrm{WNU}(4)$ via $x_1+x_2+x_3+x_4 \pmod 3$ and fails $\mathrm{WNU}(3)$, so $\mathcal{D}(\mathbb{Z}_3^{\mathrm{core}})$ has a 4-ary WNU and no 3-ary WNU). The separate companion questions at `L2097–2104` concerning Feder–Vardi's general bipartite-graph reduction and Atserias's digraph reduction are distinct from `L2032–2034` and are not claimed here.

---

## 8. Computational Verification (`verify.py`)

The accompanying pure-Python, zero-float, zero-truediv script [`verify.py`](file:///Users/kolinhuang/Documents/open-math/targets/bulin-1406.6413-zigzag-maltsev-preservation/verify.py) independently verifies all constructions and claims across four suites:
- **Suite 1 (Theorem 1):** Exhaustively checks $\mathbb{Z} \models \Sigma_{\mathrm{BOOM}}$ (all $4^4$ tuples, $3^4$ edge 4-tuples, $4^3$ identity triples) and $\mathbb{E}_1 \models \Sigma_{\mathrm{BOOM}}$ (coreness + polymorphisms); builds $\mathcal{D}(\mathbb{E}_1)$ (`13` vertices, `12` edges) and refutes $\mathcal{D}(\mathbb{E}_1) \models \Sigma_{\mathrm{BOOM}}$ via raw pure-Python AC-3 + DFS over all vertex pairs (without assuming Lemma 1); builds $\mathcal{D}(\mathbb{Z})$ (`79` vertices, `84` edges) and verifies the unique $\mathbb{Q}$-homomorphism pinning and edge contradiction in both cases of $g|_Z(00, 10) \in \{00, 10\}$.
- **Suite 2 (Theorem 2):** Verifies $\mathcal{D}(\mathbb{E}_1) \models \mathrm{WNU}(2)$ (via $\min_\sqsubseteq$, hence $\models \Sigma_{\mathrm{SEP}}$), verifies coreness and Maltsev witnesses for $\mathbb{C}_2$ and $\mathbb{Z}_2^{\mathrm{core}}$, builds $\mathcal{D}(\mathbb{C}_2)$ (`24` vertices, `24` edges) and $\mathcal{D}(\mathbb{Z}_2^{\mathrm{core}})$ (`78` vertices, `80` edges, matching `L2021`), verifies the `L896–904` pp-definitions of $A$ and $R$, and exhaustively refutes $\Sigma_{\mathrm{SEP}}$ across all valid ternary polymorphisms $g|_A$ (`4` on $\mathbb{C}_2$, `2` on $\mathbb{Z}_2^{\mathrm{core}}$) via direct unique $\mathbb{Q}$-homomorphism pinning on the raw digraphs.
- **Suite 3 (Theorem 3, Lemma 2, & Remark):** Verifies rigidity, Maltsev satisfaction, $\mathrm{WNU}(p)$ failure, and exact pinned contradictions on $\mathcal{D}(\mathbb{Z}_p^{\mathrm{core}})$ for $p \in \{2, 3, 5\}$ (`78v/80e` at $p=2$, `291v/306e` at $p=3$), verifies $\mathbb{Z}_3^{\mathrm{core}} \models \mathrm{WNU}(4)$ and $\not\models \mathrm{WNU}(3)$, and explicitly checks that the Lemma 2 ground-term quotient for $\Sigma_{\mathrm{BOOM}}$ keeps all four elements of $\mathbb{Z}$ distinct.
- **Suite 4 (AST Audit):** Confirms `0` float constants, `0` `Div` (`/`) operators, and `0` `float()` calls in `verify.py`.
