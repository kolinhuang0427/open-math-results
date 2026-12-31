# Pro Deep-Solve: Single-Exponential Lower Bound for First-Order Explicit Definitions (`ten-cate-jair4057-fo-explicit-lb`)

- **Date:** 2026-12-30
- **Verdict:** **SOLVED** (Unconditional single-exponential $2^{\Omega(n)}$ lower bound on FO quantifier rank, FO DAG-size, and FO formula size for $\mathcal{ALC}$ — hence simultaneously for every $\mathcal{ALC}\mathcal{X}$ with $\mathcal{X} \subseteq \{\mathcal{S}, \mathcal{I}, \mathcal{F}\}$ covered by Theorem 3.36, over all models as well as over finite models only.)
- **Source:** Balder ten Cate, Enrico Franconi & İnanç Seylan, *"Beth Definability in Expressive Description Logics"*, *Journal of Artificial Intelligence Research* (JAIR) **48**:347–414 (2013), `doi:10.1613/jair.4057`, §5, p. 394 (PDF p. 48).
- **Verbatim Open Problem:**
  > "By Theorem 3.36, we know how to compute first-order explicit definitions of single exponential size, given that a concept is implicitly defined under a TBox. We leave as another open problem the existence of a matching lower bound, i.e., is there a family of TBoxes implicitly defining a concept such that smallest explicit definitions in first-order logic are single exponentially big?"
- **Independent Verification Script:** [`verify.py`](verify.py)

---

## 1. Prior-Art Verification Receipt

Before developing the proof, we checked whether this open problem had been settled in the post-2013 literature (through Dec 2026):

1. **Local corpora:** `targets/` contains only `ten-cate-jair4057-alch-conj-bp` (which explicitly states it does not touch the FO explicit-definition size lower bound); `tools/novelty_grep.py jair.4057` returned no matching resolution (only a citation-state snapshot entry); `tools/isitsolved_watch.py query jair.4057` returned `{}`. Read-only `gh api` scans of `lefttosolve2/open-math-agents` and `suii00/2026-zushi-math-workshop-public` returned 0 matching targets.
2. **2026 reference volume *Theory and Applications of Craig Interpolation* (`doi:10.5334/bdg`, Ubiquity Press, edited by ten Cate, Jung, Koopmann, Wernhard & Wolter):**
   - **KR chapter** (`arXiv:2512.08833`, Jung, Koopmann & Knorr, Dec 2025, `concept-level.tex` §§ `sec:beth-definability`, `sec:interpolant-computation`): cites ten Cate–Franconi–Seylan (2013) for double-exponential $\mathcal{ALC}$ and single-exponential succinct-$\mathcal{ALC}$ bounds; reports no lower bound for FO explicit definitions.
   - **FO chapter** (`arXiv:2510.03822`, ten Cate & Comer, 2026, `s6-algorithm.tex`): discusses non-recursive bounds for full FO (Friedman 1976) and tight GNFO bounds (Benedikt–ten Cate–Vanden Boom 2015); reports no FO explicit-definition lower bound for $\mathcal{ALC}$ TBoxes.
3. **Recent modal/DL interpolant size & query-rewriting literature:**
   - **ten Cate, Kuijer & Wolter** (`arXiv:2511.04577v2`, *"The Size of Interpolants in Modal Logics"*, May 2026): establishes unconditional exponential lower bounds on *modal* Craig interpolants / strongest implicates for non-tabular modal logics via $I_n = \bigvee_{t \in T_n} (r \land t \land \Diamond(\neg r \land t))$; in FO, $I_n(x)$ translates to $r(x) \land \exists y\,(R(x,y) \land \neg r(y) \land \bigwedge_{i<n}(p_i(x) \leftrightarrow p_i(y)))$ of linear size $O(n)$, so this does not resolve the FO lower bound.
   - **Gottlob, Kikot, Kontchakov, Podolskii, Schwentick & Zakharyaschev** (*AIJ* 2014; `arXiv:1202.4193`, `1401.4420`): studies conjunctive query rewriting over OWL 2 QL ontologies, obtaining *conditional* superpolynomial lower bounds for FO rewritings assuming $\mathrm{NP} \not\subseteq \mathrm{P}/\mathrm{poly}$ (neither unconditional nor $\mathcal{ALC}$ Beth definability).
   - **Benedikt, ten Cate & Vanden Boom** (*"Effective Interpolation and Preservation in Guarded Logics"*, CSL-LICS 2014 / *ACM TOCL* **17**(2):8, 2015/2016, `doi:10.1145/2814570`, §6 / Appendix E.6): closely related work constructing indexed AND/OR trees and using GN-bisimulation games to prove interpolant/explicit-definition lower bounds for the **guarded negation fragment (GNF)**; those binary-branching trees and GN-bisimulation bounds do not yield lower bounds for full FO with equality (which requires multiplicity $M \ge k$ in EF games) or for $\mathcal{ALC}$ TBoxes.
   - **Citation-graph spot-check:** OpenAlex work `W195752099` (`cited_by_count = 68`) and OCv2 (`23` citers of `10.1613/jair.4057`), including recent 2024–2026 citers (Kloibhofer–Venema `2505.12899`, Kloibhofer–Trucco Dalmas–Venema `2508.21485`, Greati et al. 2025, Franconi ER 2025, Baader–De Bortoli 2024, Benedikt–Pradic–Wernhard PODS 2023), contain no resolution of the FO explicit-definition lower bound.
   - **Residuals:** Semantic Scholar returned `404` on `DOI:10.1613/jair.4057` and `429` on title search; OpenAlex `filter=cites:` was skipped per `429` quota guidance.

Conclusion: the open problem is genuinely open.

---

## 2. Preliminaries and Main Result

We follow the exact definitions and notation of ten Cate, Franconi, and Seylan (*JAIR* **48**, 2013, §§2.1, 2.3, 3.3, 4):

- **$\mathcal{ALC}$ syntax and size:** Over disjoint countably infinite sets $N_C$ of concept names and $N_R$ of role names (with $N_R \setminus N_{R^+}$ the non-transitive role names), primitive $\mathcal{ALC}$-concepts are generated by
  $$C, D ::= \top \mid A \mid \neg C \mid C \sqcap D \mid \exists R.C \qquad (A \in N_C,\; R \in N_R \setminus N_{R^+}).$$
  An $\mathcal{ALC}$-TBox $T$ is a finite set of concept inclusion axioms (CIAs) $C \sqsubseteq D$. The size $|C|$ is the number of occurrences of symbols in $C$ (with $|\top| = |A| = 1$, $|\neg C| = |C| + 1$, $|C \sqcap D| = |C| + |D| + 1$, $|\exists R.C| = |C| + 2$, matching Lemma 4.10 of the paper), and $|T| = \sum_{(C \sqsubseteq D) \in T} (|C| + |D| + 1)$.
- **Semantics & standard FO translation:** An interpretation $\mathcal{I} = \langle \Delta^{\mathcal{I}}, \cdot^{\mathcal{I}} \rangle$ ($\Delta^{\mathcal{I}} \neq \emptyset$) is equivalently a first-order structure over unary predicates $A \in N_C$ and binary predicates $R \in N_R$. The translation $\pi_x(C)$ and $\pi(T)$ is given by Definition 2.2 of the paper.
- **Implicit definability (Definition 4.1):** A concept $C$ is *implicitly definable* from a signature $\Sigma \subseteq \mathrm{sig}(C, T)$ under a TBox $T$ if for every two models $\mathcal{I}, \mathcal{J} \models T$ with $\Delta^{\mathcal{I}} = \Delta^{\mathcal{J}}$ and $X^{\mathcal{I}} = X^{\mathcal{J}}$ for all $X \in \Sigma$, we have $C^{\mathcal{I}} = C^{\mathcal{J}}$.
- **First-order explicit definition:** A first-order formula $\phi(x)$ (with equality `=`, arbitrary Boolean connectives, quantifiers $\exists, \forall$, and one free variable $x$) over relational signature $\Sigma$ is an *FO explicit definition* of $C$ from $\Sigma$ under $T$ if
  $$\pi(T) \models \forall x\,\big(\pi_x(C) \leftrightarrow \phi(x)\big).$$
  Over finite models only ($\models_f$), $\phi(x)$ is an *FO $f$-explicit definition* if $\pi(T) \models_f \forall x\,(\pi_x(C) \leftrightarrow \phi(x))$.
- **Quantifier rank, DAG-size, and formula size:** For any FO formula $\phi$, let $\mathrm{qr}(\phi)$ denote its quantifier rank (maximum nesting depth of quantifiers $\exists, \forall$), $\mathrm{dag}(\phi)$ the number of distinct subformulas of $\phi$ (DAG-size), and $|\phi|$ its standard formula length (tree-size, counting occurrences of symbols).

**Proposition 0 (Size vs. Quantifier Rank).** *For every FO formula $\phi$, $|\phi| \ge \mathrm{dag}(\phi) \ge \mathrm{qr}(\phi) + 1$.*

*Proof.* By structural induction on $\phi$, every formula $\phi$ of quantifier rank $q = \mathrm{qr}(\phi)$ contains a subformula $\phi_j$ with $\mathrm{qr}(\phi_j) = j$ for each $j \in \{0, 1, \dots, q\}$ (atomic: $q = 0$ and $\phi_0 = \phi$; Boolean combination: some proper subformula has quantifier rank $q$ and supplies $\phi_0, \dots, \phi_q$ by the induction hypothesis; quantifier $\phi = Q y\,\psi$: $\mathrm{qr}(\psi) = q - 1$, yielding $\phi_q = \phi$ and $\phi_{q-1}, \dots, \phi_0$ inside $\psi$ by the induction hypothesis). Because their quantifier ranks are strictly decreasing, $\phi_0, \dots, \phi_q$ are $q + 1$ pairwise distinct subformulas of $\phi$, so $\mathrm{dag}(\phi) \ge q + 1$; moreover, $|\phi| \ge \mathrm{dag}(\phi)$ since each distinct subformula roots a distinct node of the syntax tree of $\phi$. $\square$

### Why Theorem 4.11's Construction Does Not Give an FO Lower Bound

In Theorem 4.11 of ten Cate et al. (2013), an $O(\mathrm{poly}(n))$-size $\mathcal{ALC}$-TBox uses an $n$-bit binary countdown counter along $\Sigma = \{R, S\}$ to implicitly define the concept "there exists an $(R \cup S)$-path of length $2^n - 1$ to a sink." While every $\mathcal{ALC}$ explicit definition requires double-exponential size $\ge 2^{2^n - 1}$, first-order logic expresses distance $2^n - 1$ in **linear size $O(n)$** via the classic Savitch/Fischer–Rabin path-halving formula
$$\mathrm{dist}_{2^{k+1}}(x, y) \;\equiv\; \exists z\,\forall u\,\forall v\,\Big(\big((u = x \land v = z) \lor (u = z \land v = y)\big) \to \mathrm{dist}_{2^k}(u, v)\Big).$$
To defeat path-halving and every other FO compression mechanism (including equality, variable reuse, and DAG sharing), we replace monotone reachability by **alternating impartial game evaluation** ($W \equiv \exists E.\neg W$) along a counter of height $2^n - 1$.

### Main Theorem

**Theorem 1 (Tight Single-Exponential Lower Bound for FO Explicit Definitions).**
*Let $\Sigma = \{E, P\}$ with $E \in N_R \setminus N_{R^+}$ and $P \in N_C$, and let $W \in N_C \setminus \Sigma$. For every integer $n \ge 1$, there exists an $\mathcal{ALC}$-TBox $T_n$ of size $|T_n| = 62n + 47$ (consisting of $6n + 7$ CIAs using only the role name $E$ and $2n + 3$ concept names) such that:*
1. *$W$ is implicitly definable from $\Sigma$ under $T_n$ (over all interpretations, and hence also over finite interpretations).*
2. *Every first-order explicit definition $\phi(x)$ of $W$ from $\Sigma$ under $T_n$ — even if $\phi(x)$ is only required to define $W$ over finite models of $T_n$ — satisfies*
   $$\mathrm{qr}(\phi) \ge 2^n - 1 \qquad \text{and} \qquad |\phi| \ge \mathrm{dag}(\phi) \ge 2^n = 2^{(|T_n| - 47)/62}.$$
3. *Moreover, this bound is exact: there exists an $\mathcal{ALC}(\Sigma)$-concept $C_{2^n - 1}$ of modal depth $2^n - 1$ and size $O(2^n)$ (hence an FO explicit definition $\pi_x(C_{2^n - 1})$ of quantifier rank $2^n - 1$ and size $O(2^n)$) such that $T_n \models W \equiv C_{2^n - 1}$.*

---

## 3. Construction of the $\mathcal{ALC}$-TBox $T_n$ and Implicit Definability

Fix $n \ge 1$. Let $\Sigma = \{E, P\}$ where $E \in N_R \setminus N_{R^+}$ and $P \in N_C$. Introduce $2n + 2$ pairwise distinct fresh concept names not in $\Sigma$:
- binary counter bits $B_0, B_1, \dots, B_{n-1}$ (with $B_0$ least significant),
- borrow bits $D_0, D_1, \dots, D_{n-1}$ (for subtracting $1$),
- zero indicator $Z$, and
- target concept name $W$.

Define the primitive $\mathcal{ALC}$-TBox $T_n$ to consist of the following $6n + 7$ CIAs:

**(A1) Borrow chain** ($2n - 1$ CIAs):
$$\top \sqsubseteq D_0, \qquad D_{i+1} \sqsubseteq D_i \sqcap \neg B_i, \qquad D_i \sqcap \neg B_i \sqsubseteq D_{i+1} \qquad (0 \le i \le n - 2).$$

**(A2) Zero characterization** ($4$ CIAs):
$$Z \sqsubseteq D_{n-1} \sqcap \neg B_{n-1}, \qquad D_{n-1} \sqcap \neg B_{n-1} \sqsubseteq Z, \qquad Z \sqsubseteq \neg \exists E.\top, \qquad \neg \exists E.\top \sqsubseteq Z.$$

**(A3) Counter decrement along every $E$-edge** ($4n$ CIAs, for each $0 \le i \le n - 1$):
$$\begin{aligned}
(\neg Z \sqcap B_i) \sqcap D_i &\sqsubseteq \neg \exists E.B_i, &
(\neg Z \sqcap \neg B_i) \sqcap \neg D_i &\sqsubseteq \neg \exists E.B_i, \\
(\neg Z \sqcap B_i) \sqcap \neg D_i &\sqsubseteq \neg \exists E.\neg B_i, &
(\neg Z \sqcap \neg B_i) \sqcap D_i &\sqsubseteq \neg \exists E.\neg B_i.
\end{aligned}$$

**(A4) Alternating game-value definition of $W$** ($4$ CIAs):
$$Z \sqcap P \sqsubseteq W, \qquad Z \sqcap \neg P \sqsubseteq \neg W, \qquad \neg Z \sqcap \exists E.\neg W \sqsubseteq W, \qquad \neg Z \sqcap \neg \exists E.\neg W \sqsubseteq \neg W.$$

**Exact Size Count:**
- (A1): $3 + (n - 1)(6 + 6) = 12n - 9$ symbols.
- (A2): $6 + 6 + 6 + 6 = 24$ symbols.
- (A3): $n \cdot (11 + 13 + 13 + 13) = 50n$ symbols.
- (A4): $5 + 7 + 9 + 11 = 32$ symbols.
- Total: $|T_n| = 62n + 47$, $|W| = 1$, and $\Sigma = \{E, P\} \subseteq \mathrm{sig}(W, T_n)$ with $E$ the unique role name in $T_n$.

**Lemma 1 (Implicit Definability of $W$).** *For every $n \ge 1$, the concept name $W$ is implicitly definable from $\Sigma = \{E, P\}$ under $T_n$.*

*Proof.* Let $\mathcal{I}$ be any model of $T_n$. For each $s \in \Delta^{\mathcal{I}}$, define its counter value
$$\mathrm{val}_{\mathcal{I}}(s) := \sum_{i=0}^{n-1} 2^i \cdot \mathbf{1}_{s \in B_i^{\mathcal{I}}} \in \{0, 1, \dots, 2^n - 1\}.$$

*Claim 1a (Borrow bits).* For every $s \in \Delta^{\mathcal{I}}$ and $0 \le i \le n - 1$, $s \in D_i^{\mathcal{I}}$ iff $s \notin B_j^{\mathcal{I}}$ for all $0 \le j < i$.
*Proof of Claim 1a.* By induction on $i$. For $i = 0$, the condition is vacuously true and $\top \sqsubseteq D_0 \in T_n$ gives $s \in D_0^{\mathcal{I}}$. For $0 \le i \le n - 2$, (A1) yields $s \in D_{i+1}^{\mathcal{I}} \iff (s \in D_i^{\mathcal{I}} \land s \notin B_i^{\mathcal{I}})$, which by the induction hypothesis is equivalent to $\forall j \in \{0, \dots, i\},\; s \notin B_j^{\mathcal{I}}$.

*Claim 1b (Zero characterization).* For every $s \in \Delta^{\mathcal{I}}$, $s \in Z^{\mathcal{I}} \iff \mathrm{val}_{\mathcal{I}}(s) = 0 \iff s \notin (\exists E.\top)^{\mathcal{I}}$.
*Proof of Claim 1b.* Immediate from (A2) and Claim 1a (for $i = n - 1$).

*Claim 1c (Decrement along $E$-edges).* For every $(s, t) \in E^{\mathcal{I}}$, we have $\mathrm{val}_{\mathcal{I}}(s) \ge 1$ and $\mathrm{val}_{\mathcal{I}}(t) = \mathrm{val}_{\mathcal{I}}(s) - 1$.
*Proof of Claim 1c.* Since $(s, t) \in E^{\mathcal{I}}$, $s \in (\exists E.\top)^{\mathcal{I}}$, so $s \notin Z^{\mathcal{I}}$ and $\mathrm{val}_{\mathcal{I}}(s) \ge 1$ by Claim 1b. For each $0 \le i \le n - 1$, the four axioms of (A3) partition all four truth assignments of $(s \in B_i^{\mathcal{I}}, s \in D_i^{\mathcal{I}})$ and enforce:
- if $\mathbf{1}_{s \in B_i^{\mathcal{I}}} = \mathbf{1}_{s \in D_i^{\mathcal{I}}}$, then $s \in (\neg \exists E.B_i)^{\mathcal{I}}$, so $t \notin B_i^{\mathcal{I}}$;
- if $\mathbf{1}_{s \in B_i^{\mathcal{I}}} \neq \mathbf{1}_{s \in D_i^{\mathcal{I}}}$, then $s \in (\neg \exists E.\neg B_i)^{\mathcal{I}}$, so $t \in B_i^{\mathcal{I}}$.

Let $j_0 := \min\{i \in \{0, \dots, n - 1\} : s \in B_i^{\mathcal{I}}\}$ (well-defined since $\mathrm{val}_{\mathcal{I}}(s) \ge 1$). By Claim 1a, $s \in D_i^{\mathcal{I}} \iff i \le j_0$. Thus:
- for $i < j_0$: $s \notin B_i^{\mathcal{I}}$ and $s \in D_i^{\mathcal{I}}$, so $t \in B_i^{\mathcal{I}}$;
- for $i = j_0$: $s \in B_{j_0}^{\mathcal{I}}$ and $s \in D_{j_0}^{\mathcal{I}}$, so $t \notin B_{j_0}^{\mathcal{I}}$;
- for $i > j_0$: $s \notin D_i^{\mathcal{I}}$, so $t \in B_i^{\mathcal{I}} \iff s \in B_i^{\mathcal{I}}$.

Therefore $\mathrm{val}_{\mathcal{I}}(t) = \sum_{i=0}^{j_0-1} 2^i + \sum_{i=j_0+1}^{n-1} 2^i \mathbf{1}_{s \in B_i^{\mathcal{I}}} = (2^{j_0} - 1) + (\mathrm{val}_{\mathcal{I}}(s) - 2^{j_0}) = \mathrm{val}_{\mathcal{I}}(s) - 1$.

*Claim 1d (Uniqueness of $W$).* Now let $\mathcal{I}, \mathcal{J}$ be any two models of $T_n$ (finite or infinite) with $\Delta^{\mathcal{I}} = \Delta^{\mathcal{J}}$, $E^{\mathcal{I}} = E^{\mathcal{J}}$, and $P^{\mathcal{I}} = P^{\mathcal{J}}$. We prove by strong induction on $v \in \{0, 1, \dots, 2^n - 1\}$ that for every $s \in \Delta^{\mathcal{I}}$ with $\mathrm{val}_{\mathcal{I}}(s) = v$:
$$\mathrm{val}_{\mathcal{J}}(s) = v \qquad \text{and} \qquad \big(s \in W^{\mathcal{I}} \iff s \in W^{\mathcal{J}}\big).$$

- *Base case $v = 0$:* By Claim 1b in $\mathcal{I}$, $s \in Z^{\mathcal{I}}$ and $s$ has no $E^{\mathcal{I}}$-successor. Since $E^{\mathcal{J}} = E^{\mathcal{I}}$, $s$ has no $E^{\mathcal{J}}$-successor, so Claim 1b in $\mathcal{J}$ gives $s \in Z^{\mathcal{J}}$ and $\mathrm{val}_{\mathcal{J}}(s) = 0$. The first two axioms of (A4) yield $s \in W^{\mathcal{I}} \iff s \in P^{\mathcal{I}} = P^{\mathcal{J}} \iff s \in W^{\mathcal{J}}$.
- *Inductive step $v \ge 1$:* By Claim 1b in $\mathcal{I}$, $s \notin Z^{\mathcal{I}}$, so there exists $t_0 \in \Delta^{\mathcal{I}}$ with $(s, t_0) \in E^{\mathcal{I}} = E^{\mathcal{J}}$. By Claim 1c in $\mathcal{I}$, every $t$ with $(s, t) \in E^{\mathcal{I}}$ satisfies $\mathrm{val}_{\mathcal{I}}(t) = v - 1 < v$, hence by the induction hypothesis $\mathrm{val}_{\mathcal{J}}(t) = v - 1$ and $(t \in W^{\mathcal{I}} \iff t \in W^{\mathcal{J}})$. Applying Claim 1c in $\mathcal{J}$ to $(s, t_0) \in E^{\mathcal{J}}$ gives $\mathrm{val}_{\mathcal{J}}(s) = \mathrm{val}_{\mathcal{J}}(t_0) + 1 = v \ge 1$, so $s \notin Z^{\mathcal{J}}$. Finally, the last two axioms of (A4) give
  $$s \in W^{\mathcal{I}} \iff \exists t\,\big((s, t) \in E^{\mathcal{I}} \land t \notin W^{\mathcal{I}}\big) \iff \exists t\,\big((s, t) \in E^{\mathcal{J}} \land t \notin W^{\mathcal{J}}\big) \iff s \in W^{\mathcal{J}}.$$

Since every $s \in \Delta^{\mathcal{I}}$ has $\mathrm{val}_{\mathcal{I}}(s) \in \{0, \dots, 2^n - 1\}$, we conclude $W^{\mathcal{I}} = W^{\mathcal{J}}$. $\square$

---

## 4. Canonical Alternating Game Trees and Model Expansion

For any integers $h \ge 0$ and $M \ge 1$, we define two finite rooted $\Sigma$-structures ($\Sigma = \{E, P\}$), denoted $T^+_{h, M}$ (with root $r^+$) and $T^-_{h, M}$ (with root $r^-$), simultaneously by induction on $h$:

- **Base case $h = 0$:**
  - $T^+_{0, M}$ consists of a single root vertex with $E = \emptyset$ and $P = \{r^+\}$.
  - $T^-_{0, M}$ consists of a single root vertex with $E = \emptyset$ and $P = \emptyset$.
- **Inductive step $h \ge 1$:**
  - $T^-_{h, M}$ consists of a root vertex $r^-$ (with $r^- \notin P$) together with $M$ pairwise disjoint copies of $T^+_{h-1, M}$, with a directed $E$-edge from $r^-$ to the root of each copy.
  - $T^+_{h, M}$ consists of a root vertex $r^+$ (with $r^+ \notin P$) together with $M$ pairwise disjoint copies of $T^+_{h-1, M}$ and $M$ pairwise disjoint copies of $T^-_{h-1, M}$, with a directed $E$-edge from $r^+$ to the root of each of the $2M$ copies.

Every vertex $u$ in $\mathcal{T} \in \{T^+_{h, M}, T^-_{h, M}\}$ has a uniquely defined **height** $\mathrm{ht}(u) \in \{0, \dots, h\}$ (distance to every leaf in its subtree, with $\mathrm{ht}(\mathrm{root}) = h$ and $\mathrm{ht}(v) = \mathrm{ht}(u) - 1$ for every $(u, v) \in E$) and **sign** $\mathrm{sgn}(u) \in \{+, -\}$ such that the subtree rooted at $u$ is isomorphic to $T^{\mathrm{sgn}(u)}_{\mathrm{ht}(u), M}$. Observe the three structural properties of these trees:
1. $u \in P^{\mathcal{T}} \iff (\mathrm{ht}(u) = 0 \land \mathrm{sgn}(u) = +)$.
2. If $\mathrm{ht}(u) \ge 1$ and $\mathrm{sgn}(u) = +$, then $u$ has $M$ children of sign $+$ and $M$ children of sign $-$.
3. If $\mathrm{ht}(u) \ge 1$ and $\mathrm{sgn}(u) = -$, then $u$ has $M$ children of sign $+$ and **no** child of sign $-$.

**Lemma 2 (Expansion to Finite Models of $T_n$).** *Let $n \ge 1$, $h := 2^n - 1$, and $M \ge 1$. Each of $\mathcal{A}_0 := T^+_{h, M}$ and $\mathcal{B}_0 := T^-_{h, M}$ expands to a finite model ($\mathcal{A}$ and $\mathcal{B}$, respectively) of $T_n$ such that $r^+ \in W^{\mathcal{A}}$ and $r^- \notin W^{\mathcal{B}}$.*

*Proof.* Given $\mathcal{T} \in \{T^+_{h, M}, T^-_{h, M}\}$, define the expansion to $\mathrm{sig}(T_n)$ by setting, for every $u \in \Delta^{\mathcal{T}}$:
- $u \in B_i^{\mathcal{T}}$ iff the $i$-th binary digit of $\mathrm{ht}(u) \in \{0, \dots, 2^n - 1\}$ is $1$ ($0 \le i \le n - 1$);
- $u \in D_i^{\mathcal{T}}$ iff $\mathrm{ht}(u) \equiv 0 \pmod{2^i}$ ($0 \le i \le n - 1$);
- $u \in Z^{\mathcal{T}}$ iff $\mathrm{ht}(u) = 0$;
- $u \in W^{\mathcal{T}}$ iff $\mathrm{sgn}(u) = +$.

We verify (A1)–(A4) at every $u \in \Delta^{\mathcal{T}}$:
- **(A1):** $\mathrm{ht}(u) \equiv 0 \pmod{2^0}$ holds identically, and $\mathrm{ht}(u) \equiv 0 \pmod{2^{i+1}} \iff (\mathrm{ht}(u) \equiv 0 \pmod{2^i} \land u \notin B_i^{\mathcal{T}})$.
- **(A2):** $\mathrm{ht}(u) = 0 \iff (\mathrm{ht}(u) \equiv 0 \pmod{2^{n-1}} \land u \notin B_{n-1}^{\mathcal{T}})$, and $\mathrm{ht}(u) = 0$ iff $u$ is a leaf, i.e., $u \notin (\exists E.\top)^{\mathcal{T}}$.
- **(A3):** Whenever $u \notin Z^{\mathcal{T}}$ (so $\mathrm{ht}(u) \ge 1$) and $(u, v) \in E^{\mathcal{T}}$, we have $\mathrm{ht}(v) = \mathrm{ht}(u) - 1$. Subtracting $1$ flips bit $i$ iff all bits $0, \dots, i-1$ of $\mathrm{ht}(u)$ are $0$, i.e., iff $u \in D_i^{\mathcal{T}}$. Hence $\mathbf{1}_{v \in B_i^{\mathcal{T}}} = \mathbf{1}_{u \in B_i^{\mathcal{T}}} \oplus \mathbf{1}_{u \in D_i^{\mathcal{T}}}$, satisfying all four CIAs of (A3).
- **(A4):** If $\mathrm{ht}(u) = 0$ ($u \in Z^{\mathcal{T}}$), then $u \in P^{\mathcal{T}} \iff \mathrm{sgn}(u) = + \iff u \in W^{\mathcal{T}}$. If $\mathrm{ht}(u) \ge 1$ ($u \notin Z^{\mathcal{T}}$), then: if $\mathrm{sgn}(u) = +$, $u$ has $M \ge 1$ children $v$ with $\mathrm{sgn}(v) = -$ ($v \notin W^{\mathcal{T}}$), so $u \in (\exists E.\neg W)^{\mathcal{T}}$; if $\mathrm{sgn}(u) = -$, all $M$ children $v$ of $u$ have $\mathrm{sgn}(v) = +$ ($v \in W^{\mathcal{T}}$), so $u \notin (\exists E.\neg W)^{\mathcal{T}}$.

Finally, $\mathrm{sgn}(r^+) = +$ gives $r^+ \in W^{\mathcal{A}}$, and $\mathrm{sgn}(r^-) = -$ gives $r^- \notin W^{\mathcal{B}}$. $\square$

---

## 5. Ehrenfeucht–Fraïssé Quantifier-Rank Lower Bound

**Lemma 3 (Duplicator Winning Strategy).** *Let $h \ge 1$, $k \in \{0, 1, \dots, h - 1\}$, and $M \ge \max(k, 1)$. Then Duplicator has a winning strategy in the $k$-round Ehrenfeucht–Fraïssé game (with equality, over $\Sigma = \{E, P\}$) on the pointed structures $(\mathcal{A}_0, r^+)$ and $(\mathcal{B}_0, r^-)$, where $\mathcal{A}_0 = T^+_{h, M}$ and $\mathcal{B}_0 = T^-_{h, M}$.*

*Proof.* Set $a_0 := r^+$ and $b_0 := r^-$. For each round $t = 0, 1, \dots, k$ (with $r := k - t$ rounds remaining, after pebbles $a_1, \dots, a_t \in \Delta^{\mathcal{A}_0}$ and $b_1, \dots, b_t \in \Delta^{\mathcal{B}_0}$ have been played), Duplicator maintains finite **ancestor-closed** subsets $U_t \subseteq \Delta^{\mathcal{A}_0}$ and $V_t \subseteq \Delta^{\mathcal{B}_0}$ together with a bijection $f_t : U_t \to V_t$ satisfying four invariants:
- **(I1)** $f_t(a_i) = b_i$ for all $0 \le i \le t$.
- **(I2)** $f_t$ is an isomorphism of the induced $\Sigma$-substructures $\mathcal{A}_0[U_t] \xrightarrow{\sim} \mathcal{B}_0[V_t]$ preserving height: $\mathrm{ht}(f_t(u)) = \mathrm{ht}(u)$ for all $u \in U_t$.
- **(I3)** For every $u \in U_t$: if $\mathrm{sgn}(u) \neq \mathrm{sgn}(f_t(u))$, then $\mathrm{ht}(u) > k - t$.
- **(I4)** For every $u \in U_t$, the number of $E^{\mathcal{A}_0}$-children of $u$ lying in $U_t$ is at most $t$. (By **(I2)**, every $v \in V_t$ likewise has at most $t$ $E^{\mathcal{B}_0}$-children in $V_t$.)

**Base case ($t = 0$, $r = k$):** Take $U_0 := \{r^+\}$, $V_0 := \{r^-\}$, and $f_0(r^+) := r^-$.
- $U_0$ and $V_0$ are ancestor-closed (roots have no parents).
- **(I1)** holds trivially.
- **(I2):** No $E$-edges exist on singletons; since $h \ge 1$, neither $r^+$ nor $r^-$ is a leaf, so $r^+ \notin P^{\mathcal{A}_0}$ and $r^- \notin P^{\mathcal{B}_0}$; and $\mathrm{ht}(r^+) = h = \mathrm{ht}(r^-)$.
- **(I3):** $\mathrm{sgn}(r^+) = + \neq - = \mathrm{sgn}(r^-)$, and $\mathrm{ht}(r^+) = h > k = k - 0$ because $k \le h - 1$.
- **(I4):** $r^+$ has $0 \le 0$ children in $U_0$.

**Inductive step ($t \to t + 1$, where $0 \le t \le k - 1$ and $r := k - t \ge 1$):**
Observe that invariants **(I1)–(I4)** are completely symmetric between $(\mathcal{A}_0, U_t, f_t)$ and $(\mathcal{B}_0, V_t, f_t^{-1})$, and the local child-sign rules of $T^+_{h, M}$ and $T^-_{h, M}$ depend solely on $\mathrm{sgn}(\cdot)$ and $\mathrm{ht}(\cdot)$. Without loss of generality, suppose Spoiler chooses $a_{t+1} \in \Delta^{\mathcal{A}_0}$ in round $t + 1$ (if Spoiler chooses $b_{t+1} \in \Delta^{\mathcal{B}_0}$, apply the identical construction with $(\mathcal{A}_0, U_t, f_t)$ and $(\mathcal{B}_0, V_t, f_t^{-1})$ interchanged).

*Case 1: $a_{t+1} \in U_t$.*
Duplicator sets $b_{t+1} := f_t(a_{t+1}) \in V_t$ and keeps $(U_{t+1}, V_{t+1}, f_{t+1}) := (U_t, V_t, f_t)$. Invariants **(I1)** and **(I2)** hold immediately; **(I3)** holds since $k - (t + 1) = r - 1 < r$; **(I4)** holds since $t < t + 1$.

*Case 2: $a_{t+1} \notin U_t$.*
Since $r^+ \in U_t$ is an ancestor of every vertex in $\mathcal{A}_0$, let $u_0 \in U_t$ be the deepest ancestor of $a_{t+1}$ in $U_t$, and let
$$u_0 \to u_1 \to u_2 \to \dots \to u_d = a_{t+1} \qquad (d \ge 1)$$
be the unique directed $E^{\mathcal{A}_0}$-path from $u_0$ to $a_{t+1}$. By choice of $u_0$ and ancestor-closure of $U_t$, $u_1, \dots, u_d$ are pairwise distinct and disjoint from $U_t$.

Let $v_0 := f_t(u_0) \in V_t$. By **(I2)**, $m := \mathrm{ht}(v_0) = \mathrm{ht}(u_0) \ge d \ge 1$. By **(I4)**, $v_0$ has at most $t \le k - 1 < M$ children in $V_t$, so $v_0$ has at least $M - t \ge 1$ children outside $V_t$ of each sign available to its children (at least one unused child of sign $+$, and if $\mathrm{sgn}(v_0) = +$, also at least one unused child of sign $-$). We construct a directed $E^{\mathcal{B}_0}$-path $v_0 \to v_1 \to \dots \to v_d$ by splitting into two subcases:

- *Subcase 2a: $\mathrm{sgn}(u_0) = \mathrm{sgn}(v_0)$ or $\mathrm{sgn}(u_1) = +$.*
  In either case, $v_0$ possesses $M$ children of sign $\mathrm{sgn}(u_1)$ (if $\mathrm{sgn}(u_0) = \mathrm{sgn}(v_0)$ both nodes have the same child signs; if $\mathrm{sgn}(u_1) = +$, every node of height $\ge 1$ has $M$ children of sign $+$). Pick a child $v_1 \notin V_t$ of $v_0$ with $\mathrm{sgn}(v_1) = \mathrm{sgn}(u_1)$. Since $\mathrm{ht}(v_1) = m - 1 = \mathrm{ht}(u_1)$ and $\mathrm{sgn}(v_1) = \mathrm{sgn}(u_1)$, inductively for $j = 1, \dots, d - 1$ pick a child $v_{j+1}$ of $v_j$ with $\mathrm{sgn}(v_{j+1}) = \mathrm{sgn}(u_{j+1})$ (always available since $M \ge 1$, $\mathrm{sgn}(v_j) = \mathrm{sgn}(u_j)$, and $\mathrm{ht}(v_j) = m - j \ge 1$).

- *Subcase 2b: $\mathrm{sgn}(u_0) \neq \mathrm{sgn}(v_0)$ and $\mathrm{sgn}(u_1) = -$.*
  Because a $-$ node has only $+$ children, $\mathrm{sgn}(u_1) = -$ forces $\mathrm{sgn}(u_0) = +$, hence $\mathrm{sgn}(v_0) = -$. By **(I3)** applied to $u_0 \in U_t$,
  $$m = \mathrm{ht}(u_0) > r = k - t \ge 1, \qquad \text{so } m \ge r + 1 \ge 2.$$
  Pick an unused child $v_1 \notin V_t$ of $v_0$; necessarily $\mathrm{sgn}(v_1) = +$ and $\mathrm{ht}(v_1) = m - 1 \ge r \ge 1$.
  If $d \ge 2$, then since $\mathrm{sgn}(u_1) = -$, its child $u_2$ must satisfy $\mathrm{sgn}(u_2) = +$. Since $\mathrm{sgn}(v_1) = +$ and $\mathrm{ht}(v_1) = m - 1 \ge 1$, pick a child $v_2$ of $v_1$ with $\mathrm{sgn}(v_2) = + = \mathrm{sgn}(u_2)$, and inductively for $j = 2, \dots, d - 1$ pick a child $v_{j+1}$ of $v_j$ with $\mathrm{sgn}(v_{j+1}) = \mathrm{sgn}(u_{j+1})$.

In both subcases, because $v_1 \notin V_t$ and $V_t$ is ancestor-closed, no descendant of $v_1$ lies in $V_t$; hence $v_1, \dots, v_d$ are pairwise distinct (of strictly decreasing heights $m - 1, \dots, m - d$) and disjoint from $V_t$. Set
$$U_{t+1} := U_t \cup \{u_1, \dots, u_d\}, \qquad V_{t+1} := V_t \cup \{v_1, \dots, v_d\}, \qquad f_{t+1} := f_t \cup \{(u_j, v_j) : 1 \le j \le d\},$$
and let Duplicator reply $b_{t+1} := v_d$. We verify all invariants at step $t + 1$:

- *Ancestor-closure:* $u_0 \in U_t$ is the parent of $u_1$ and $u_{j-1}$ is the parent of $u_j$ ($j \ge 2$), so $U_{t+1}$ is ancestor-closed; symmetrically $V_{t+1}$ is ancestor-closed.
- **(I1):** $f_{t+1}$ extends $f_t$ and $f_{t+1}(a_{t+1}) = f_{t+1}(u_d) = v_d = b_{t+1}$.
- **(I2):** $f_{t+1}$ is a bijection with $\mathrm{ht}(u_j) = m - j = \mathrm{ht}(v_j)$ for all $1 \le j \le d$.
  - *Edges $E$:* In a rooted tree every non-root vertex has a unique parent. Since $U_t$ is ancestor-closed and $u_1, \dots, u_d \notin U_t$, no vertex of $U_t$ can have its parent in $\{u_1, \dots, u_d\}$. Therefore the edges of $\mathcal{A}_0[U_{t+1}]$ not already in $\mathcal{A}_0[U_t]$ are precisely $(u_0, u_1), \dots, (u_{d-1}, u_d)$. By the same argument, the new edges of $\mathcal{B}_0[V_{t+1}]$ are precisely $(v_0, v_1), \dots, (v_{d-1}, v_d)$. Since $f_{t+1}(u_j) = v_j$ for $0 \le j \le d$, $f_{t+1}$ preserves $E$ in both directions.
  - *Predicate $P$:* For every $1 \le j \le d$ with $\mathrm{sgn}(u_j) = \mathrm{sgn}(v_j)$, equal heights and signs imply $u_j \in P^{\mathcal{A}_0} \iff v_j \in P^{\mathcal{B}_0}$. The only new pair with $\mathrm{sgn}(u_j) \neq \mathrm{sgn}(v_j)$ is $(u_1, v_1)$ in Subcase 2b, where $\mathrm{ht}(u_1) = \mathrm{ht}(v_1) = m - 1 \ge r \ge 1 > 0$, so neither $u_1$ nor $v_1$ is a leaf, hence $u_1 \notin P^{\mathcal{A}_0}$ and $v_1 \notin P^{\mathcal{B}_0}$.
- **(I3):** For every old $u \in U_t$ with $\mathrm{sgn}(u) \neq \mathrm{sgn}(f_t(u))$, $\mathrm{ht}(u) > r > r - 1 = k - (t + 1)$. Among new pairs, the only possible sign mismatch is $(u_1, v_1)$ in Subcase 2b, where $\mathrm{ht}(u_1) = m - 1 \ge (r + 1) - 1 = r > r - 1 = k - (t + 1)$.
- **(I4):** The number of children in $U$ increases by $1$ only at $u_0$ (from $\le t$ to $\le t + 1$); each $u_j$ ($1 \le j \le d - 1$) has $1 \le t + 1$ child in $U_{t+1}$; $u_d$ has $0 \le t + 1$ children in $U_{t+1}$; all other $u \in U_t$ are unchanged ($\le t < t + 1$).

After $k$ rounds, **(I1)** and **(I2)** show that $a_i \mapsto b_i$ ($0 \le i \le k$) is a partial isomorphism from $(\mathcal{A}_0, a_0, \dots, a_k)$ to $(\mathcal{B}_0, b_0, \dots, b_k)$ (preserving $=$, $E$, and $P$). Hence Duplicator wins the $k$-round EF game. $\square$

---

## 6. Proof of Theorem 1 and Corollaries

*Proof of Theorem 1.*
1. **Implicit definability:** Proved in Lemma 1.
2. **FO lower bound:** Fix $n \ge 1$, set $h := 2^n - 1$, $k := h - 1 = 2^n - 2$, and $M := \max(k, 1)$. Suppose $\phi(x)$ is any FO formula over $\Sigma = \{E, P\}$ (with equality) such that $\pi(T_n) \models_f \forall x\,(W(x) \leftrightarrow \phi(x))$ (in particular, this holds for every FO explicit definition under $\models$). Let $\mathcal{A}$ and $\mathcal{B}$ be the finite models of $T_n$ from Lemma 2 expanding $\mathcal{A}_0 = T^+_{h, M}$ and $\mathcal{B}_0 = T^-_{h, M}$. Since $r^+ \in W^{\mathcal{A}}$ and $r^- \notin W^{\mathcal{B}}$, and $\mathrm{sig}(\phi) \subseteq \Sigma$, we must have
   $$\mathcal{A}_0 \models \phi[r^+] \qquad \text{and} \qquad \mathcal{B}_0 \not\models \phi[r^-].$$
   By Lemma 3 and the Ehrenfeucht–Fraïssé Theorem (for FO with equality over relational signature $\Sigma$), no FO formula of quantifier rank $\le k = 2^n - 2$ can distinguish $(\mathcal{A}_0, r^+)$ from $(\mathcal{B}_0, r^-)$. Hence
   $$\mathrm{qr}(\phi) \ge k + 1 = 2^n - 1.$$
   By Proposition 0, $|\phi| \ge \mathrm{dag}(\phi) \ge \mathrm{qr}(\phi) + 1 \ge 2^n = 2^{(|T_n| - 47)/62}$.
3. **Exact matching upper bound:** Define $\mathcal{ALC}(\Sigma)$-concepts $C_0, C_1, \dots, C_{2^n - 1}$ inductively by
   $$C_0 := P, \qquad C_{m+1} := (\neg \exists E.\top \sqcap P) \sqcup \exists E.\neg C_m \qquad (m \ge 0).$$
   By straightforward induction on $m$, in every model $\mathcal{I} \models T_n$ and for every $s \in \Delta^{\mathcal{I}}$ with $\mathrm{val}_{\mathcal{I}}(s) \le m$, we have $s \in C_m^{\mathcal{I}} \iff s \in W^{\mathcal{I}}$ (for $m = 0$, $\mathrm{val}_{\mathcal{I}}(s) = 0 \implies s \in Z^{\mathcal{I}} \implies (s \in W^{\mathcal{I}} \iff s \in P^{\mathcal{I}})$; for $m + 1$, if $\mathrm{val}_{\mathcal{I}}(s) = 0$ then $s \in (\neg \exists E.\top)^{\mathcal{I}}$ and $s \in C_{m+1}^{\mathcal{I}} \iff s \in P^{\mathcal{I}} \iff s \in W^{\mathcal{I}}$, while if $1 \le \mathrm{val}_{\mathcal{I}}(s) \le m + 1$ then $s \notin (\neg \exists E.\top)^{\mathcal{I}}$ and every $E$-successor $t$ of $s$ has $\mathrm{val}_{\mathcal{I}}(t) = \mathrm{val}_{\mathcal{I}}(s) - 1 \le m$, so $s \in C_{m+1}^{\mathcal{I}} \iff s \in (\exists E.\neg C_m)^{\mathcal{I}} \iff s \in (\exists E.\neg W)^{\mathcal{I}} \iff s \in W^{\mathcal{I}}$). Since $\mathrm{val}_{\mathcal{I}}(s) \le 2^n - 1$ for all $s \in \Delta^{\mathcal{I}}$, $T_n \models W \equiv C_{2^n - 1}$. Because $C_m$ occurs only once inside $C_{m+1}$, $|C_{2^n - 1}| = O(2^n)$ and its standard FO translation $\pi_x(C_{2^n - 1})$ has exact quantifier rank $2^n - 1$ and size $O(2^n)$. $\square$

### Corollaries

**Corollary 1 (Tightness of Theorem 3.36 for FO Craig Interpolants).** *Let $\widetilde{T}_n, \widetilde{W}$ be obtained from $T_n, W$ by replacing every concept name in $\mathrm{sig}(T_n) \setminus \Sigma$ by a fresh copy. By Lemma 1 and Lemma 4.2 of ten Cate et al. (2013), $T_n \cup \widetilde{T}_n \models W \sqsubseteq \widetilde{W}$, with $|T_n| + |\widetilde{T}_n| + |W| + |\widetilde{W}| = 124n + 96$. Every FO interpolant $\phi(x)$ of $W$ and $\widetilde{W}$ under $\langle T_n, \widetilde{T}_n \rangle$ (Definition 3.29) is an FO explicit definition of $W$ from $\Sigma$ under $T_n$ (expanding any $\mathcal{I} \models T_n$ by copying each non-$\Sigma$ concept to its tilde copy yields $\mathcal{I}' \models T_n \cup \widetilde{T}_n$ with $W^{\mathcal{I}'} = \widetilde{W}^{\mathcal{I}'}$), and therefore satisfies $\mathrm{qr}(\phi) \ge 2^n - 1$ and $|\phi| \ge \mathrm{dag}(\phi) \ge 2^n$.*

**Corollary 2 (All Extensions $\mathcal{ALC}\mathcal{X}$ and Concept-Name Beth Definability).** *Because $E \in N_R \setminus N_{R^+}$ and $T_n$ uses only $\mathcal{ALC}$ constructors, Theorem 1 and Corollary 1 hold identically for every description logic $\mathcal{ALC}\mathcal{X}$ with $\mathcal{X} \subseteq \{\mathcal{S}, \mathcal{H}, \mathcal{I}, \mathcal{F}\}$ (covering every logic in Theorem 3.36). Moreover, since $E \in \Sigma$ is the unique role name in $T_n$, Theorem 1 simultaneously yields the matching single-exponential FO lower bound for the concept-name Beth definability property (CBP) (interpreting any extra role names $R \in N_R \setminus \{E\}$, including transitive roles in $N_{R^+}$ when $\mathcal{S} \in \mathcal{X}$, as $\emptyset$ on the canonical models $\mathcal{A}, \mathcal{B}$ of Lemma 2).*

**Corollary 3 (Pure-Role Signature Variant, Matching Theorem 4.11 & Remark 4.17).** *Replacing the two occurrences of $P$ in (A4) by $\exists F.\top$ for a second role name $F \in N_R \setminus N_{R^+}$ gives an $\mathcal{ALC}$-TBox $T'_n$ of size $62n + 51$ that implicitly defines $W$ from the pure-role signature $\Sigma' = \{E, F\} \subseteq N_R$ (hence CBP with empty concept signature $\Sigma_C = \emptyset$). Interpreting $F^{\mathcal{T}} := \{(u, u) : u \in P^{\mathcal{T}}\}$ on $T^{\pm}_{2^n - 1, M}$ gives $(\exists F.\top)^{\mathcal{T}} = P^{\mathcal{T}}$, and every bijection $f_t$ from Lemma 3 automatically preserves $F$ since $(u, u') \in F^{\mathcal{A}_0} \iff (u = u' \land u \in P^{\mathcal{A}_0}) \iff (f_t(u) = f_t(u') \land f_t(u) \in P^{\mathcal{B}_0}) \iff (f_t(u), f_t(u')) \in F^{\mathcal{B}_0}$. Thus the exact lower bounds $\mathrm{qr}(\phi) \ge 2^n - 1$ and $|\phi| \ge \mathrm{dag}(\phi) \ge 2^n$ persist for $\Sigma' = \{E, F\}$.*

**Corollary 4 (Non-Projective Beth Definability).** *Because Lemma 2 interprets every auxiliary concept $B_0, \dots, B_{n-1}, D_0, \dots, D_{n-1}, Z$ purely as a function of $\mathrm{ht}(u)$, Lemma 3's height-preservation invariant **(I2)** ($\mathrm{ht}(f_t(u)) = \mathrm{ht}(u)$) guarantees that $f_t$ automatically preserves all of $B_i, D_i, Z$ as well. Hence the exact lower bounds $\mathrm{qr}(\phi) \ge 2^n - 1$ and $|\phi| \ge \mathrm{dag}(\phi) \ge 2^n$ hold even **non-projectively** for $\Sigma_{\mathrm{full}} = \mathrm{sig}(T_n) \setminus \{W\}$, matching Theorem 1's projective ($\Sigma = \{E, P\}$) and Corollary 3's pure-role ($\Sigma' = \{E, F\}$) bounds simultaneously.*

**Remark (Simultaneous Double-Exponential $\mathcal{ALC}$ / Single-Exponential FO Witness).** Taking the disjoint-signature union of $T_n$ and the Theorem 4.11 TBox $T_n^{\mathrm{Thm\,4.11}}$ (with $W \sqcap C_{2^n - 1}^{\mathrm{Thm\,4.11}}$ as target concept) yields a single $\mathrm{poly}(n)$-size $\mathcal{ALC}$-TBox whose smallest $\mathcal{ALC}$ explicit definitions have size $2^{2^{\Omega(n)}}$ while its smallest FO explicit definitions have size $2^{\Theta(n)}$: (i) on $T^{\pm}_{2^n - 1, M}$, setting $R := E$, $S := \emptyset$, and $A_j := B_{j-1}$ satisfies $T_n^{\mathrm{Thm\,4.11}}$ with $r^+, r^- \in C_{2^n - 1}^{\mathrm{Thm\,4.11}}$ and preserves $R, S$ under $f_t$; (ii) on $\mathcal{I}_p$ of Claim 4.14, setting $E := \emptyset$, $P = D_i = Z = W := \Delta^{\mathcal{I}_p}$, and $B_i := \emptyset$ satisfies $T_n$ with $W^{\mathcal{I}_p} = \Delta^{\mathcal{I}_p}$, preserving the $2^{2^n - 1}$ $\mathcal{ALC}$ lower bound.

---

## 7. Independent Computational Verification

The zero-float stdlib-only script [`verify.py`](verify.py) (with an AST self-audit confirming zero float/complex literals and zero true divisions `/`) independently verifies all mechanical parts of the construction and proof:
1. Exact primitive-$\mathcal{ALC}$ AST construction of $T_n$, CIA count $6n + 7$, exact symbol count $62n + 47$, and signature for $n = 1, \dots, 6$.
2. Exact $\mathcal{ALC}$ model-checking of the canonical expansions of $T^+_{2^n - 1, M}$ and $T^-_{2^n - 1, M}$ against $T_n$ and $C_{2^n - 1} \equiv W$ for $n = 1, 2, 3$.
3. Exhaustive brute-force enumeration of all interpretations on all $\Sigma$-structures of size $N \le 3$ ($n = 1$, 118 expandable structures) and $N \le 2$ ($n = 2$, 14 expandable structures), verifying 100% uniqueness of every auxiliary predicate and exact agreement with $C_{2^n - 1}$.
4. Independent exact minimax solver for the $k$-round EF game on $(T^+_{h, M}, r^+)$ vs. $(T^-_{h, M}, r^-)$ for $(h, M) \in \{(1,1), (1,2), (2,1), (2,2), (3,2)\}$, verifying Duplicator wins iff $k \le h - 1$ and Spoiler's canonical winning strategy succeeds at $k = h$.
5. Exhaustive verification (modulo exact tree automorphisms fixing every marked vertex pointwise, never collapsing distinct vertices in $U$ or $V$) of Duplicator's explicit strategy and invariants **(I1)–(I4)** across all Spoiler move sequences for $(h, M, k) \in \{(1, 1, 0), (2, 1, 1), (3, 2, 2), (4, 3, 3)\}$ (`175,746` true pointwise-fixing orbit states at $h = 4, M = 3, k = 3$).
6. Verification of the pure-role variant $T'_n$ over $\Sigma' = \{E, F\}$ for $n = 1, 2$.
