# Bounded-Replication-Rank Persistence Formulas in Unmodified Ambient Logic

**Target:** Daniel Hirschkoff, Étienne Lozes, and Davide Sangiorgi, *"On the Expressiveness of the Ambient Logic"*, *Logical Methods in Computer Science* **2**(2:3):1–35 (2006; submitted Apr. 4, 2005; published Mar. 24, 2006; `doi:10.2168/LMCS-2(2:3)2006`, `lmcs:2251`, `arXiv:cs/0510010v2`), Section 4.3 (*"Formulas for persistence"*, p. 18).

## Main Result

Using **only** the unmodified syntax and semantics of the Ambient Logic (`AL`, Table 3, p. 7) together with the paper's own defined formulas $\mathsf{1comp}$ (Lemma 3.1, p. 9), $\mathcal{B}^\omega$ (Lemma 3.2, p. 9), $\phi_{\mathrm{fin}}$ (Theorem 4.3, p. 17), and $\copyright h$ (Theorem 4.5, p. 18), we construct for every integer $k \ge 0$ and every closed `AL` formula $\mathcal{A}$ a finite closed `AL` formula $\mathsf{Rep}^{\le k}(\mathcal{A})$ satisfying:

- **Soundness over all of `MA`:** Whenever all models of $\mathcal{A}$ are single processes, every closed process $P \in \mathrm{MA}$ with $P \models \mathsf{Rep}^{\le k}(\mathcal{A})$ has the exact Section 4.3 form
  $$P \;\equiv\; \prod_{i=1}^{r} {!}P_i \;\mid\; \prod_{i=r+1}^{s} P_i \qquad (r \ge 1,\; s \ge r,\; \forall i \in \{1, \dots, s\},\; P_i \models \mathcal{A}).$$
- **Completeness on $\mathrm{MA}_{\mathrm{br} \le k}$ (and whenever some replicated component has $\mathrm{br}(P_{i_0}) \le k$):** Conversely, if $P \equiv \prod_{i=1}^{r} {!}P_i \mid \prod_{i=r+1}^{s} P_i$ with $r \ge 1$, $s \ge r$, $\forall i,\, P_i \models \mathcal{A}$, and $\mathrm{br}(P_{i_0}) \le k$ for some $1 \le i_0 \le r$, then $P \models \mathsf{Rep}^{\le k}(\mathcal{A})$.

In particular, on the subcalculus $\mathrm{MA}_{\mathrm{br} \le k}$ of processes of replication-nesting rank $\le k$ (and over **all** of `MA` whenever all models of $\mathcal{A}$ satisfy $\mathrm{br} \le k$), $\mathsf{Rep}^{\le k}(\mathcal{A})$ satisfies the exact Section 4.3 specification of $!\mathcal{A}$ with **no** sequential selectivity, **no** depth selectivity, and **no** constructor-expressiveness ($\mathsf{cap}$-/$n$-/input-expressiveness) hypothesis — allowing arbitrary mixtures of $\mathrm{in}$, $\mathrm{out}$, $\mathrm{open}$, $n[\cdot]$, $\{n\}$, and $(x)$, and unbounded sequentiality degree $\mathrm{sd}$ and depth degree $\mathrm{dd}$. At $k = 0$, the single-line formula $\mathsf{Rep}^{\le 0}(\mathcal{A}) = \mathcal{A}^\omega \land ((\phi_{\mathrm{fin}}^\omega \land \neg\phi_{\mathrm{fin}}) \mid \top)$ settles $!\mathcal{A}$ for all finite single-process formulas $\mathcal{A}$.

We also prove a complementary **bounded-depth $n$-expressive corollary** (Section 5.1, removing depth selectivity for arbitrary non-finite models of depth degree $\mathrm{dd} \le K$ and unbounded $\mathrm{br}$), flag a minor VoR typo in Table 5 (p. 19), and prove that the hierarchy $\Phi^{(k)}$ is strictly increasing (Section 5.2).

**Explicit non-claims:**
1. This proof does **not** determine whether a *single* finite `AL` formula can define $!\mathcal{A}$ uniformly across unbounded replication-nesting rank $k \to \infty$ over all of `MA` (e.g., for $\mathcal{A} = \mathsf{1comp}$ or $\mathcal{A} = n[\top]$). Note that Table 5's selective formulas already cover certain unbounded-$\mathrm{br}$, fixed-$\mathrm{sd}$ / fixed-$\mathrm{dd}$ subclasses within a single constructor, so $\mathsf{Rep}^{\le k}$ and Table 5 are complementary rather than strictly ordered on all of `MA`.
2. This proof does **not** resolve Remark 3.2 (p. 12, definability of the weak action modality $\langle\mathrm{open}\,n\rangle_{\Rightarrow}\mathcal{A}$ in `AL`).
3. This proof has not been externally peer reviewed and is not formalized in Lean 4.

---

## 1. Preliminaries: Canonical Decomposition, Single Processes, and Replication Rank

We work in the exact restriction-free, name-passing Mobile Ambients calculus (`MA`) and Ambient Logic (`AL`) of the *LMCS* `2(2:3)2006` VoR (Tables 1–3, pp. 5–7; structural congruence $\equiv$, p. 6; reduction $\longrightarrow$ and reflexive-transitive closure $\Longrightarrow$, Table 2, p. 6; satisfaction $\models$, Definition 2.3, pp. 7–8). Recall that $\eta$ ranges over $\mathrm{Names} \cup \mathrm{Variables}$ (both infinite), and unless noted otherwise all definitions and results concern closed processes and closed formulas.

As in Lemma 3.1 (p. 9), call an (open or closed) process *prime* (and, when closed, *single*) if its outermost constructor is one of $\mathsf{cap}.$ ($\mathrm{in}\,\eta$, $\mathrm{out}\,\eta$, $\mathrm{open}\,\eta$), $\eta[\cdot]$, $(x)$, or $\{\eta\}$. *(Note: Definition 2.1 on p. 5 omits $\{\eta\}$ in prose, while $\mathsf{1comp} = \neg(\neg\mathbf{0} \mid \neg\mathbf{0}) \land \neg\mathbf{0}$ of Lemma 3.1 holds of $\{m\}$ as well, and Table 5 includes $\mathcal{F}_{!\{n\}}$; our proof handles all four prime constructors uniformly.)*

Define *nesting depth* $\mathrm{td}(P) \in \mathbb{N}$ on open or closed `MA` processes by:
$$\mathrm{td}(0) = \mathrm{td}(\{\eta\}) = 0, \qquad \mathrm{td}(P \mid Q) = \max(\mathrm{td}(P), \mathrm{td}(Q)), \qquad \mathrm{td}({!}P) = \mathrm{td}(P),$$
$$\mathrm{td}(\eta[P]) = \mathrm{td}(\mathsf{cap}.\,P) = \mathrm{td}((x)P) = 1 + \mathrm{td}(P).$$
Every structural congruence axiom (p. 6: $A \mid 0 \equiv A$, AC of $\mid$, ${!}A \equiv {!}A \mid A$, ${!}0 \equiv 0$, ${!}(A \mid B) \equiv {!}A \mid {!}B$, ${!}{!}A \equiv {!}A$) preserves $\mathrm{td}$, as does name-for-variable substitution $P\{b/x\}$ (and $\alpha$-conversion of bound variables). By induction on $\mathrm{td}(P)$, assign to every process $P$ a canonical pair $(\mathrm{Rep}(P), \mathrm{Lin}(P))$ consisting of a finite set $\mathrm{Rep}(P)$ and a finite multiset $\mathrm{Lin}(P)$ of $\equiv$-classes of prime processes of nesting depth $\le \mathrm{td}(P)$ with $\mathrm{supp}(\mathrm{Lin}(P)) \cap \mathrm{Rep}(P) = \emptyset$:
- $0 \mapsto (\emptyset, \emptyset)$,
- $s$ prime $\mapsto (\emptyset, \{[s]_\equiv\})$,
- $A \mid B \mapsto \bigl(\mathrm{Rep}(A) \cup \mathrm{Rep}(B),\; (\mathrm{Lin}(A) \uplus \mathrm{Lin}(B)) \setminus (\mathrm{Rep}(A) \cup \mathrm{Rep}(B))\bigr)$ (deleting all multiplicities of classes in $\mathrm{Rep}(A) \cup \mathrm{Rep}(B)$),
- ${!}A \mapsto \bigl(\mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A)),\; \emptyset\bigr)$.

*(Non-circularity: two prime terms of depth $d$ are $\equiv$-congruent iff they have the same outermost constructor — up to $\alpha$-conversion for $(x)$ — and $\equiv$-congruent immediate bodies of depth $\le d - 1$.)*

**Lemma 1 (Canonical decomposition and prime extraction).**
1. For all (open or closed) processes $P, Q$, $P \equiv Q \iff (\mathrm{Rep}(P), \mathrm{Lin}(P)) = (\mathrm{Rep}(Q), \mathrm{Lin}(Q))$, and $P \equiv \prod_{[t] \in \mathrm{Rep}(P)} {!}t \mid \prod_{[u] \in \mathrm{Lin}(P)} u$ (empty product $= 0$).
2. For every closed process $P$ and closed formula $\mathcal{B}$, the single parallel components of $P$ (up to $\equiv$) are precisely the elements of $\mathrm{Rep}(P) \cup \mathrm{supp}(\mathrm{Lin}(P))$. Hence:
   - $P \models \mathcal{B}^\omega \iff \forall [t] \in \mathrm{Rep}(P) \cup \mathrm{supp}(\mathrm{Lin}(P)),\; t \models \mathcal{B}$ (vacuously true when $P \equiv 0$);
   - $P \mid Q \models \mathcal{B}^\omega \iff (P \models \mathcal{B}^\omega \land Q \models \mathcal{B}^\omega)$;
   - for single $P_1$, ${!}P_1 \models \mathcal{B}^\omega \iff P_1 \models \mathcal{B}$.
3. If $s$ is prime and ${!}P_1 \mid U \equiv s \mid X$, then $X \equiv {!}P_1 \mid U'$ for some $U'$ with $\mathrm{fn}(U') \subseteq \mathrm{fn}({!}P_1 \mid U)$.
4. A closed process $P$ is finite (Definition 2.1, p. 5) iff $\mathrm{Rep}(P) = \emptyset$ and every $[u] \in \mathrm{supp}(\mathrm{Lin}(P))$ is finite.

*Proof.*
- **(1):** Checking all 7 axioms of $\equiv$ confirms invariance of $(\mathrm{Rep}, \mathrm{Lin})$: $A \mid 0 \equiv A$ uses $(\emptyset, \emptyset)$; AC of $\mid$ follows from AC of $\cup$ and $\uplus$ and set deletion; ${!}A \equiv {!}A \mid A$ and ${!}{!}A \equiv {!}A$ both yield $(\mathrm{Rep}(A) \cup \mathrm{supp}(\mathrm{Lin}(A)), \emptyset)$; ${!}0 \equiv 0$ yields $(\emptyset, \emptyset)$; and ${!}(A \mid B) \equiv {!}A \mid {!}B$ holds because $\mathrm{Rep}(A) \cup \mathrm{Rep}(B) \cup \mathrm{supp}((\mathrm{Lin}(A) \uplus \mathrm{Lin}(B)) \setminus (\mathrm{Rep}(A) \cup \mathrm{Rep}(B))) = \mathrm{Rep}(A) \cup \mathrm{Rep}(B) \cup \mathrm{supp}(\mathrm{Lin}(A)) \cup \mathrm{supp}(\mathrm{Lin}(B))$. Congruence preservation follows by induction on $\mathrm{td}$. The normal form follows by structural induction using ${!}(A \mid B) \equiv {!}A \mid {!}B$, ${!}0 \equiv 0$, ${!}{!}A \equiv {!}A$, and ${!}t \mid t \equiv {!}t$, giving $\Leftarrow$.
- **(2):** By (1), if $Q$ is single and $P \equiv Q \mid R$, then $[Q]_\equiv \in \mathrm{Rep}(P) \cup \mathrm{supp}(\mathrm{Lin}(P))$; conversely, any $[t] \in \mathrm{Rep}(P) \cup \mathrm{supp}(\mathrm{Lin}(P))$ factors as $P \equiv t \mid R$ (using ${!}t \equiv t \mid {!}t$ when $[t] \in \mathrm{Rep}(P)$). Apply Lemma 3.2 (p. 9). The second and third bullets follow directly from $\mathrm{Rep}(P \mid Q) \cup \mathrm{supp}(\mathrm{Lin}(P \mid Q)) = (\mathrm{Rep}(P) \cup \mathrm{supp}(\mathrm{Lin}(P))) \cup (\mathrm{Rep}(Q) \cup \mathrm{supp}(\mathrm{Lin}(Q)))$ and $\mathrm{Rep}({!}P_1) = \{[P_1]_\equiv\}$, $\mathrm{Lin}({!}P_1) = \emptyset$.
- **(3):** By (1), $\mathrm{Rep}(X) = \mathrm{Rep}({!}P_1 \mid U) \supseteq \mathrm{Rep}({!}P_1) = \{[P_1]_\equiv\}$. Rebuilding $U'$ from $\mathrm{Rep}(X) \setminus \{[P_1]_\equiv\}$ and $\mathrm{Lin}(X)$ yields $X \equiv {!}P_1 \mid U'$ by (1), with $\mathrm{fn}(U') \subseteq \mathrm{fn}({!}P_1 \mid U)$ since $\mathrm{fn}$ is invariant under $\equiv$.
- **(4):** If $P \equiv P'$ with no `!`, then $\mathrm{Rep}(P) = \mathrm{Rep}(P') = \emptyset$ and every representative in $\mathrm{Lin}(P')$ is `!`-free (hence finite). Conversely, if $\mathrm{Rep}(P) = \emptyset$ and every $[u] \in \mathrm{supp}(\mathrm{Lin}(P))$ has a `!`-free representative $u'$, then $\prod u'$ is `!`-free and $\equiv P$. $\square$

Define the **replication-nesting rank** $\mathrm{br}(P) \in \mathbb{N}$ on all (open or closed) `MA` processes, invariant under $\equiv$ and $\alpha$-conversion, by induction on $\mathrm{td}(P)$:
- $\mathrm{br}(0) = \mathrm{br}(\{\eta\}) = 0$;
- $\mathrm{br}(\mathsf{cap}.\,Q) = \mathrm{br}(\eta[Q]) = \mathrm{br}((x)Q) = \mathrm{br}(Q)$;
- for general $P$ (with $\max \emptyset = 0$):
  $$\mathrm{br}(P) \;\stackrel{\mathrm{def}}{=}\; \max\Bigl(\max_{[u] \in \mathrm{supp}(\mathrm{Lin}(P))} \mathrm{br}(u),\;\; \max_{[t] \in \mathrm{Rep}(P)} \bigl(1 + \mathrm{br}(t)\bigr)\Bigr).$$

*(Well-defined: every $u \in \mathrm{supp}(\mathrm{Lin}(P))$ and $t \in \mathrm{Rep}(P)$ is prime of nesting depth $\le \mathrm{td}(P)$, so the prime clause reduces it to strictly smaller $\mathrm{td}$.)*

Basic properties:
- $\mathrm{br}(P) = 0 \iff P$ is finite (for closed $P$, by Lemma 1(4) and induction on $\mathrm{td}(P)$).
- $\mathrm{br}(P \mid Q) = \max(\mathrm{br}(P), \mathrm{br}(Q))$ (if $[t] \in \mathrm{Rep}(P) \cap \mathrm{supp}(\mathrm{Lin}(Q))$, then $\mathrm{br}(t) < 1 + \mathrm{br}(t)$).
- For any single $P_1$, $\mathrm{br}({!}P_1) = 1 + \mathrm{br}(P_1)$ (since $\mathrm{Rep}({!}P_1) = \{[P_1]_\equiv\}$ and $\mathrm{Lin}({!}P_1) = \emptyset$).
- For every (open or closed) process $Q$, name $b$, and variable $x$, $\mathrm{br}(Q\{b/x\}) = \mathrm{br}(Q)$: by induction on $\mathrm{td}(Q)$, substitution preserves prime constructors (up to $\alpha$-conversion when binding $x$), cannot map a prime process to $0$, maps $\mathrm{Rep}(Q)$ onto $\mathrm{Rep}(Q\{b/x\})$ and $\mathrm{supp}(\mathrm{Lin}(Q))$ into $\mathrm{supp}(\mathrm{Lin}(Q\{b/x\})) \cup \mathrm{Rep}(Q\{b/x\})$, and preserves $\mathrm{br}$ on every prime term. (In particular, collapsing distinct classes such as $x[0]$ and $b[0]$ inside $!(x[0] \mid b[0])$ leaves $\max(1 + 0) = 1$ unchanged.)

Define the subcalculus $\mathrm{MA}_{\mathrm{br} \le k} \stackrel{\mathrm{def}}{=} \{P \in \mathrm{MA} \text{ closed} \mid \mathrm{br}(P) \le k\}$. Note $\mathrm{MA}_{\mathrm{br} \le 0}$ is the set of all finite closed processes, and $\mathrm{MA} = \bigcup_{k=0}^{\infty} \mathrm{MA}_{\mathrm{br} \le k}$.

---

## 2. The Universal Persistence Hierarchy $\Phi^{(k)}$ and $\mathsf{Rep}^{\le k}(\mathcal{A})$

Recall the paper's defined closed formulas:
- $\mathsf{1comp} \stackrel{\mathrm{def}}{=} \neg(\neg\mathbf{0} \mid \neg\mathbf{0}) \land \neg\mathbf{0}$ (Lemma 3.1, p. 9),
- $\mathcal{B}^\omega \stackrel{\mathrm{def}}{=} (\mathsf{1comp} \to \mathcal{B})^\forall = \neg((\mathsf{1comp} \land \neg\mathcal{B}) \mid \top)$ (Lemma 3.2, p. 9),
- $\phi_{\mathrm{fin}}$ characterizing finite processes (Theorem 4.3, p. 17),
- $\copyright h$ characterizing $h \in \mathrm{fn}(P)$ (Theorem 4.5, p. 18),
- $\mathcal{B} \blacktriangleright \mathcal{C} \stackrel{\mathrm{def}}{=} \neg(\mathcal{B} \triangleright \neg\mathcal{C})$, so $P \models \mathcal{B} \blacktriangleright \mathcal{C} \iff \exists R,\, (R \models \mathcal{B} \land P \mid R \models \mathcal{C})$ (p. 8).

Define inductively on $k \ge 0$ (using fresh bound name variables $h$ distinct across nesting levels, $\alpha$-renamed as needed):
$$\Phi^{(0)} \;\stackrel{\mathrm{def}}{=}\; \phi_{\mathrm{fin}},$$
$$\Phi^{(k)} \;\stackrel{\mathrm{def}}{=}\; \forall h.\,\Bigl(\neg\copyright h \;\to\; \Bigl(\neg\copyright h \;\blacktriangleright\; \bigl(\neg\copyright h \;\blacktriangleright\; \Diamond\bigl(h\bigl[(\Phi^{(k-1)})^\omega\bigr] \mid \top\bigr)\bigr)@h\Bigr)\Bigr) \qquad (k \ge 1).$$

Unfolding Definition 2.3 (pp. 7–8), for every closed process $S$ and $k \ge 1$:
$$S \models \Phi^{(k)} \iff \forall h \notin \mathrm{fn}(S),\; \exists R_{\mathrm{in}}, R_{\mathrm{out}}, S', G \text{ with } h \notin \mathrm{fn}(R_{\mathrm{in}}) \cup \mathrm{fn}(R_{\mathrm{out}}),\; h[S \mid R_{\mathrm{in}}] \mid R_{\mathrm{out}} \Longrightarrow h[S'] \mid G,\; S' \models (\Phi^{(k-1)})^\omega.$$

For any closed formula $\mathcal{A}$ and any integer $k \ge 0$, define the single finite closed `AL` formula:
$$\mathsf{Rep}^{\le k}(\mathcal{A}) \;\stackrel{\mathrm{def}}{=}\; \mathcal{A}^{\omega} \;\land\; \bigvee_{j=0}^{k} \Bigl(\bigl((\Phi^{(j)})^{\omega} \;\land\; \neg\Phi^{(j)}\bigr) \;\mid\; \top\Bigr).$$

At $k = 0$: $\mathsf{Rep}^{\le 0}(\mathcal{A}) = \mathcal{A}^{\omega} \land \bigl((\phi_{\mathrm{fin}}^{\omega} \land \neg\phi_{\mathrm{fin}}) \mid \top\bigr)$.

---

## 3. Three Core Lemmas

### Lemma 2 (Monoid closure of $\Phi^{(k)}$)
For every $k \ge 0$:
1. $0 \models \Phi^{(k)}$.
2. For all closed processes $S_1, S_2$, if $S_1 \models \Phi^{(k)}$ and $S_2 \models \Phi^{(k)}$, then $S_1 \mid S_2 \models \Phi^{(k)}$.

*Proof.*
- **$k = 0$:** $0$ is finite, and the parallel composition of two finite processes is finite.
- **$k \ge 1$:**
  1. For any $h \notin \mathrm{fn}(0) = \emptyset$, take $R_{\mathrm{in}} = R_{\mathrm{out}} = S' = G = 0$: $h[0] \Rightarrow h[0]$, and $0 \models (\Phi^{(k-1)})^\omega$ vacuously by Lemma 1(2).
  2. Suppose $S_1, S_2 \models \Phi^{(k)}$, and let $h \notin \mathrm{fn}(S_1 \mid S_2) = \mathrm{fn}(S_1) \cup \mathrm{fn}(S_2)$. For each $i \in \{1, 2\}$, choose $R_{\mathrm{in},i}, R_{\mathrm{out},i}, S'_i, G_i$ with $h \notin \mathrm{fn}(R_{\mathrm{in},i}) \cup \mathrm{fn}(R_{\mathrm{out},i})$,
     $$h[S_i \mid R_{\mathrm{in},i}] \mid R_{\mathrm{out},i} \;\Longrightarrow\; h[S'_i] \mid G_i, \qquad\text{and}\qquad S'_i \models (\Phi^{(k-1)})^\omega.$$
     Call a closed process $T$ *$h$-isolated* if $T \equiv C[h[U]]$ where $h \notin \mathrm{fn}(U)$ and $C[\cdot]$ is a one-hole ambient context generated by
     $$C[\cdot] ::= [\cdot] \;\mid\; C[\cdot] \mid V \;\mid\; m[C[\cdot]] \qquad (m \neq h,\; h \notin \mathrm{fn}(V)).$$
     In any $h$-isolated process, $h$ never occurs under `!`, a capability prefix, or an input, never occurs as a message or capability name, and occurs as an ambient label strictly once (the unique hole wrapper $h[\cdot]$).

     **Spectator preservation:** If $T \equiv C[h[U]]$ is $h$-isolated and $T \to T'$, then: (a) $T' \equiv C'[h[U']]$ is again $h$-isolated (by Lemma 2.3, pp. 6–7: `Red-Open`/`Red-In`/`Red-Out` targeting $h$ are impossible because $h$ never occurs in any capability; `Red-Amb` reduces inside $U$ or $C$; `Red-In`/`Red-Out` executed by $h$ itself move all direct contents of $h$ together and modify only $C$; `Red-In`/`Red-Out`/`Red-Open` on non-$h$ ambients modify only $C$; and `Red-Com` never introduces $h$ since $h$ is absent from all messages and bodies); and (b) for any closed processes $W, E$ with $h \notin \mathrm{fn}(W) \cup \mathrm{fn}(E)$, we have $C[h[U \mid W]] \mid E \to C'[h[U' \mid W]] \mid E$ (by `Red-Par`, `Red-Amb`, and the fact that `Red-In`/`Red-Out` of $h$ carry $W$ along inside $h$, while all rules inside $U$ or $C$ ignore parallel spectators $W, E$).

     Note $h[S_1 \mid R_{\mathrm{in},1}] \mid R_{\mathrm{out},1}$ is $h$-isolated. Set $R_{\mathrm{in}} = R_{\mathrm{in},1} \mid R_{\mathrm{in},2}$ and $R_{\mathrm{out}} = R_{\mathrm{out},1} \mid R_{\mathrm{out},2}$ ($h \notin \mathrm{fn}(R_{\mathrm{in}}) \cup \mathrm{fn}(R_{\mathrm{out}})$). Applying spectator preservation step-by-step to trace $1$ with $W_1 = S_2 \mid R_{\mathrm{in},2}$ and $E_1 = R_{\mathrm{out},2}$ (and noting that at the end of trace $1$ the unique ambient $h$ sits at top level: $C_1[\cdot] = [\cdot] \mid G_1$) yields
     $$h[S_1 \mid S_2 \mid R_{\mathrm{in},1} \mid R_{\mathrm{in},2}] \mid R_{\mathrm{out},1} \mid R_{\mathrm{out},2} \;\Longrightarrow\; h[S'_1 \mid S_2 \mid R_{\mathrm{in},2}] \mid G_1 \mid R_{\mathrm{out},2}.$$
     Since reduction never introduces new free names, $h \notin \mathrm{fn}(S'_1) \cup \mathrm{fn}(G_1)$. Applying spectator preservation step-by-step to trace $2$ (which starts at the $h$-isolated process $h[S_2 \mid R_{\mathrm{in},2}] \mid R_{\mathrm{out},2}$) with $W_2 = S'_1$ and $E_2 = G_1$ yields
     $$h[S'_1 \mid S_2 \mid R_{\mathrm{in},2}] \mid G_1 \mid R_{\mathrm{out},2} \;\Longrightarrow\; h[S'_1 \mid S'_2] \mid G_1 \mid G_2.$$
     By Lemma 1(2), $S'_1 \mid S'_2 \models (\Phi^{(k-1)})^\omega$, so $S_1 \mid S_2 \models \Phi^{(k)}$. $\square$

### Lemma 3 (Survival of replication)
For every $k \ge 0$ and every single closed process $P_1$:
- if $k = 0$, then ${!}P_1 \models \neg\Phi^{(0)}$;
- if $k \ge 1$ and $P_1 \not\models \Phi^{(k-1)}$, then ${!}P_1 \models \neg\Phi^{(k)}$.

*Proof.*
- **$k = 0$:** Since $P_1$ is single, $P_1 \not\equiv 0$, so $\mathrm{Rep}({!}P_1) = \{[P_1]_\equiv\} \neq \emptyset$. By Lemma 1(4), ${!}P_1$ is not finite, so ${!}P_1 \models \neg\phi_{\mathrm{fin}} = \neg\Phi^{(0)}$.
- **$k \ge 1$:** Choose any name $h \notin \mathrm{fn}({!}P_1) = \mathrm{fn}(P_1)$ (possible since names are infinite), and let $R_{\mathrm{in}}, R_{\mathrm{out}}$ be arbitrary closed processes with $h \notin \mathrm{fn}(R_{\mathrm{in}}) \cup \mathrm{fn}(R_{\mathrm{out}})$. Call a closed process $T$ *$(h, P_1)$-guarded* if $T \equiv C[h[{!}P_1 \mid U]]$ for some closed $U$ with $h \notin \mathrm{fn}(U)$ and some one-hole ambient context $C[\cdot]$ as in Lemma 2 (in particular, $T$ is $h$-isolated with ${!}P_1$ in the body of the unique $h$-ambient). Clearly $T_0 = h[{!}P_1 \mid R_{\mathrm{in}}] \mid R_{\mathrm{out}}$ is $(h, P_1)$-guarded.

  **Claim:** If $T$ is $(h, P_1)$-guarded and $T \to T'$, then $T'$ is $(h, P_1)$-guarded.
  *Proof of Claim.* By Lemma 2.3 (pp. 6–7) and induction on the ambient nesting depth of $C[\cdot]$ (flattening top-level parallel compositions as $C[\cdot] = D[\cdot] \mid V$ with $h \notin \mathrm{fn}(V)$ and $D[\cdot] \in \{[\cdot], m[C_1[\cdot]]\}$ with $m \neq h$):
  1. Any step disjoint from $D[h[{!}P_1 \mid U]]$ reduces $V \to V'$ with $h \notin \mathrm{fn}(V')$, preserving $(h, P_1)$-guardedness.
  2. *Case $D[\cdot] = [\cdot]$ ($T \equiv h[{!}P_1 \mid U] \mid V$):* `Red-Open` on $h$, `Red-In` into $h$, and `Red-Out` out of $h$ are impossible since $h$ never occurs in any capability; `Red-Out` of $h$ is impossible at top level; `Red-Com` cannot consume an ambient.
     - `Red-In` of $h$ into $m[V_2]$ (from $V \equiv m[V_2] \mid V_0$, $m \neq h$) pulls one prime $\mathrm{in}\,m.\,A_1$ from ${!}P_1 \mid U$; by Lemma 1(3) the remainder is $\equiv {!}P_1 \mid U'$ ($h \notin \mathrm{fn}(U')$), yielding $T' \equiv m[h[{!}P_1 \mid A_1 \mid U'] \mid V_2] \mid V_0$, which is $(h, P_1)$-guarded.
     - `Red-Amb` inside $h$: ${!}P_1 \mid U \to W$. Each of the 5 cases of Lemma 2.3 pulls $1$ or $2$ primes out of ${!}P_1 \mid U$; applying Lemma 1(3) once or twice leaves ${!}P_1 \mid U_0$ intact (and introduces no occurrence of $h$), yielding $W \equiv {!}P_1 \mid U'$ with $h \notin \mathrm{fn}(U')$.
  3. *Case $D[\cdot] = m[C_1[\cdot]]$ ($m \neq h$, $T \equiv m[C_1[h[{!}P_1 \mid U]]] \mid V$):*
     - `Red-Amb` inside $m$: apply IH to $C_1[h[{!}P_1 \mid U]]$.
     - `Red-Open` on $m$ (from $V \equiv \mathrm{open}\,m.\,V_1 \mid V_0$): yields $C_1[h[{!}P_1 \mid U]] \mid V_1 \mid V_0$, still $(h, P_1)$-guarded.
     - `Red-In` of $k[V_2]$ into $m$ ($k \neq h$): places $k[V_2]$ in parallel inside $m$, still $(h, P_1)$-guarded.
     - `Red-In` of $m$ into $k[V_2]$ ($k \neq h$): consumes a top-level prime $\mathrm{in}\,k.\,A_1$ from $C_1[h[{!}P_1 \mid U]]$, which cannot be $h[\cdot]$ itself, so lies in a side-process of $C_1$; wraps $m$ inside $k[\cdot \mid V_2]$, still $(h, P_1)$-guarded.
     - `Red-Out` of $h$ out of $m$ (only when $C_1[\cdot] = [\cdot] \mid V_1$): consumes one prime $\mathrm{out}\,m.\,A_1$ from ${!}P_1 \mid U$; by Lemma 1(3) leaves ${!}P_1 \mid U'$, yielding $T' \equiv h[{!}P_1 \mid A_1 \mid U'] \mid m[V_1] \mid V$, still $(h, P_1)$-guarded.
     - `Red-Out` of an ambient $a[\cdot]$ ($a \neq h$) out of $m$: whether $a[\cdot]$ is a side-process of $C_1$ or encloses $h[{!}P_1 \mid U]$, moving $a[\cdot]$ outside $m$ preserves $(h, P_1)$-guardedness.
     - `Red-Out` of $m$ is impossible at top level.

  By induction on step count, every $T$ with $T_0 \Longrightarrow T$ is $(h, P_1)$-guarded. If $T \equiv h[S'] \mid G$, then because $h[\cdot]$ appears strictly once as an ambient label and lies at top level, Lemma 1(1) forces $C[\cdot] = [\cdot] \mid V$ and $S' \equiv {!}P_1 \mid U$. Hence $[P_1]_\equiv \in \mathrm{Rep}(S')$, and since $P_1 \not\models \Phi^{(k-1)}$, Lemma 1(2) gives $S' \not\models (\Phi^{(k-1)})^\omega$. Therefore ${!}P_1 \models \neg\Phi^{(k)}$. $\square$

### Lemma 4 (Completeness up to replication rank $k$)
For every $k \ge 0$ and every closed process $P$, if $\mathrm{br}(P) \le k$, then $P \models \Phi^{(k)}$.

*Proof.* By outer induction on $k \ge 0$.
- **$k = 0$:** $\mathrm{br}(P) = 0$ implies $P$ is finite, so $P \models \phi_{\mathrm{fin}} = \Phi^{(0)}$.
- **$k \ge 1$:** By Lemma 1(1) and Lemma 2, it suffices to verify $P \models \Phi^{(k)}$ for $P = {!}P_1$ (with $P_1$ single, $\mathrm{br}({!}P_1) \le k$) and for single $P = P_1$ ($\mathrm{br}(P_1) \le k$).
  - **Replicated case ($P = {!}P_1$):** Since $1 + \mathrm{br}(P_1) = \mathrm{br}({!}P_1) \le k$, we have $\mathrm{br}(P_1) \le k - 1$. By outer IH, $P_1 \models \Phi^{(k-1)}$, so ${!}P_1 \models (\Phi^{(k-1)})^\omega$ by Lemma 1(2). For any $h \notin \mathrm{fn}({!}P_1)$, taking $R_{\mathrm{in}} = R_{\mathrm{out}} = 0$ gives $h[{!}P_1] \Rightarrow h[{!}P_1]$ with ${!}P_1 \models (\Phi^{(k-1)})^\omega$.
  - **Single case ($P = P_1$, $\mathrm{br}(P_1) \le k$):** Proceed by inner induction on $\mathrm{td}(P_1)$. If $\mathrm{br}(P_1) \le k - 1$, outer IH gives $P_1 \models \Phi^{(k-1)}$, so $R_{\mathrm{in}} = R_{\mathrm{out}} = 0$ works directly. Otherwise $\mathrm{br}(P_1) = k \ge 1$, so $P_1$ cannot be $\{m\}$ (which has $\mathrm{br} = 0$). Fix any $h \notin \mathrm{fn}(P_1)$ (and $\alpha$-convert any bound variable of $P_1$ colliding with $h$, leaving $\mathrm{td}$ and $\mathrm{br}$ unchanged). Every name $m$ occurring free in $P_1$ satisfies $m \neq h$. Whenever $Q$ is closed with $\mathrm{br}(Q) \le k$, $\mathrm{td}(Q) \le \mathrm{td}(P_1) - 1$, and $h \notin \mathrm{fn}(Q)$, writing $Q \equiv \prod_{[t] \in \mathrm{Rep}(Q)} {!}t \mid \prod_{[u] \in \mathrm{Lin}(Q)} u$ (Lemma 1(1)), each ${!}t$ has $\mathrm{br}({!}t) = 1 + \mathrm{br}(t) \le \mathrm{br}(Q) \le k$ (satisfying $\Phi^{(k)}$ by the replicated case above) and each $u$ is single with $\mathrm{br}(u) \le k$ and $\mathrm{td}(u) \le \mathrm{td}(Q) \le \mathrm{td}(P_1) - 1$ (satisfying $\Phi^{(k)}$ by inner IH); hence by Lemma 2, $Q \models \Phi^{(k)}$, yielding $R'_{\mathrm{in}}, R'_{\mathrm{out}}, S', G$ with $h \notin \mathrm{fn}(R'_{\mathrm{in}}) \cup \mathrm{fn}(R'_{\mathrm{out}})$, $h[Q \mid R'_{\mathrm{in}}] \mid R'_{\mathrm{out}} \Longrightarrow h[S'] \mid G$, and $S' \models (\Phi^{(k-1)})^\omega$. Checking all 5 remaining constructors:
    1. $P_1 = \mathrm{open}\,m.\,Q$: take $R_{\mathrm{in}} = m[0] \mid R'_{\mathrm{in}}$, $R_{\mathrm{out}} = R'_{\mathrm{out}}$; then $h[\mathrm{open}\,m.\,Q \mid m[0] \mid R'_{\mathrm{in}}] \mid R'_{\mathrm{out}} \to h[Q \mid R'_{\mathrm{in}}] \mid R'_{\mathrm{out}} \Longrightarrow h[S'] \mid G$.
    2. $P_1 = m[Q]$: take $R_{\mathrm{in}} = \mathrm{open}\,m.\,0 \mid R'_{\mathrm{in}}$, $R_{\mathrm{out}} = R'_{\mathrm{out}}$; then $h[m[Q] \mid \mathrm{open}\,m.\,0 \mid R'_{\mathrm{in}}] \mid R'_{\mathrm{out}} \to h[Q \mid R'_{\mathrm{in}}] \mid R'_{\mathrm{out}} \Longrightarrow h[S'] \mid G$.
    3. $P_1 = (x)Q$: pick any name $b \neq h$. Since $\mathrm{br}$ is defined identically on open terms, $\mathrm{br}(Q\{b/x\}) = \mathrm{br}(Q) = k$, $\mathrm{td}(Q\{b/x\}) = \mathrm{td}(Q) = \mathrm{td}(P_1) - 1$, and $h \notin \mathrm{fn}(Q\{b/x\})$. Apply the observation above to $Q\{b/x\}$ and set $R_{\mathrm{in}} = \{b\} \mid R'_{\mathrm{in}}$, $R_{\mathrm{out}} = R'_{\mathrm{out}}$; then $h[(x)Q \mid \{b\} \mid R'_{\mathrm{in}}] \mid R'_{\mathrm{out}} \to h[Q\{b/x\} \mid R'_{\mathrm{in}}] \mid R'_{\mathrm{out}} \Longrightarrow h[S'] \mid G$.
    4. $P_1 = \mathrm{in}\,m.\,Q$: take $R_{\mathrm{in}} = R'_{\mathrm{in}}$, $R_{\mathrm{out}} = m[0] \mid \mathrm{open}\,m.\,0 \mid R'_{\mathrm{out}}$; then
       $$h[\mathrm{in}\,m.\,Q \mid R'_{\mathrm{in}}] \mid m[0] \mid \mathrm{open}\,m.\,0 \mid R'_{\mathrm{out}} \;\to\; m[h[Q \mid R'_{\mathrm{in}}]] \mid \mathrm{open}\,m.\,0 \mid R'_{\mathrm{out}} \;\to\; h[Q \mid R'_{\mathrm{in}}] \mid R'_{\mathrm{out}} \;\Longrightarrow\; h[S'] \mid G.$$
    5. $P_1 = \mathrm{out}\,m.\,Q$: take $R_{\mathrm{in}} = \mathrm{in}\,m.\,0 \mid R'_{\mathrm{in}}$, $R_{\mathrm{out}} = m[0] \mid R'_{\mathrm{out}}$; then
       $$h[\mathrm{out}\,m.\,Q \mid \mathrm{in}\,m.\,0 \mid R'_{\mathrm{in}}] \mid m[0] \mid R'_{\mathrm{out}} \;\to\; m[h[\mathrm{out}\,m.\,Q \mid R'_{\mathrm{in}}]] \mid R'_{\mathrm{out}} \;\to\; h[Q \mid R'_{\mathrm{in}}] \mid m[0] \mid R'_{\mathrm{out}} \;\Longrightarrow\; h[S'] \mid m[0] \mid G.$$
    In all five cases $h \notin \mathrm{fn}(R_{\mathrm{in}}) \cup \mathrm{fn}(R_{\mathrm{out}})$ (since $m \neq h$ and $b \neq h$), and in (5) $m[0]$ sits passively at top level via `Red-Par`. $\square$

---

## 4. Main Theorem

**Theorem 1 (Universal Persistence Characterization for Bounded Replication Rank).**
Let $k \ge 0$ be an integer and let $\mathcal{A}$ be any closed `AL` formula whose models are single processes only.
1. *(Soundness over all of `MA`)* For every closed process $P \in \mathrm{MA}$, if $P \models \mathsf{Rep}^{\le k}(\mathcal{A})$, then there exist $r \ge 1$, $s \ge r$, and processes $P_1, \dots, P_s$ such that
   $$P \;\equiv\; \prod_{i=1}^{r} {!}P_i \;\mid\; \prod_{i=r+1}^{s} P_i \qquad\text{and}\qquad \forall i \in \{1, \dots, s\},\; P_i \models \mathcal{A}.$$
2. *(Completeness up to rank $k$)* Conversely, if $P \equiv \prod_{i=1}^{r} {!}P_i \mid \prod_{i=r+1}^{s} P_i$ with $r \ge 1$, $s \ge r$, $\forall i \in \{1, \dots, s\},\, P_i \models \mathcal{A}$, and there exists $i_0 \in \{1, \dots, r\}$ with $\mathrm{br}(P_{i_0}) \le k$, then $P \models \mathsf{Rep}^{\le k}(\mathcal{A})$.

In particular, on $\mathrm{MA}_{\mathrm{br} \le k}$ (and over all of `MA` whenever all models of $\mathcal{A}$ satisfy $\mathrm{br} \le k$), $\mathsf{Rep}^{\le k}(\mathcal{A})$ satisfies the exact Section 4.3 specification of $!\mathcal{A}$ with no selectivity or constructor-expressiveness hypothesis.

*Proof.*
1. Suppose $P \models \mathsf{Rep}^{\le k}(\mathcal{A})$. Then $P \models \mathcal{A}^\omega$, and for some $j \in \{0, \dots, k\}$ there exist closed $S, U$ with $P \equiv S \mid U$, $S \models (\Phi^{(j)})^\omega$, and $S \models \neg\Phi^{(j)}$. Write $S$ in canonical form (Lemma 1(1)). If $\mathrm{Rep}(S) = \emptyset$, then every $[u] \in \mathrm{supp}(\mathrm{Lin}(S))$ satisfies $u \models \Phi^{(j)}$ (by Lemma 1(2)), so repeated application of Lemma 2 (and $0 \models \Phi^{(j)}$ if $\mathrm{Lin}(S) = \emptyset$) gives $S \models \Phi^{(j)}$, contradicting $S \models \neg\Phi^{(j)}$. Hence $\mathrm{Rep}(S) \neq \emptyset$. Since $\mathrm{Rep}(P) = \mathrm{Rep}(S) \cup \mathrm{Rep}(U) \neq \emptyset$, setting $\{P_1, \dots, P_r\} = \mathrm{Rep}(P)$ ($r \ge 1$) and $P_{r+1}, \dots, P_s$ to the elements of $\mathrm{Lin}(P)$ gives the required decomposition, and Lemma 1(2) applied to $P \models \mathcal{A}^\omega$ gives $P_i \models \mathcal{A}$ for all $1 \le i \le s$.
2. Suppose $P \equiv \prod_{i=1}^{r} {!}P_i \mid \prod_{i=r+1}^{s} P_i$ with $r \ge 1$, all $P_i \models \mathcal{A}$ (hence single), and $\mathrm{br}(P_{i_0}) \le k$ for some $1 \le i_0 \le r$. By Lemma 1(2), $P \models \mathcal{A}^\omega$. By Lemma 4, $P_{i_0} \models \Phi^{(\mathrm{br}(P_{i_0}))}$. Let $j \in \{0, \dots, \mathrm{br}(P_{i_0})\} \subseteq \{0, \dots, k\}$ be the **least** integer such that $P_{i_0} \models \Phi^{(j)}$. Set $S = {!}P_{i_0}$ and let $U$ be the remaining parallel factors of $P$. By Lemma 1(2), $S \models (\Phi^{(j)})^\omega$. If $j = 0$, Lemma 3 ($k = 0$) gives $S \models \neg\Phi^{(0)}$; if $j \ge 1$, minimality of $j$ gives $P_{i_0} \not\models \Phi^{(j-1)}$, so Lemma 3 gives $S \models \neg\Phi^{(j)}$. Hence $P \models ((\Phi^{(j)})^\omega \land \neg\Phi^{(j)}) \mid \top$, so $P \models \mathsf{Rep}^{\le k}(\mathcal{A})$. $\square$

---

## 5. Complementary Corollary and Strictness of the $\Phi^{(k)}$ Hierarchy

### 5.1 Bounded-depth $n$-expressive persistence without depth selectivity
For any name $n$, integer $K \ge 1$, and any closed $n$-expressive `AL` formula $\mathcal{A}$ whose models all have depth degree $\mathrm{dd}(P) \le K$ (Definition 4.2, p. 19 — allowing non-finite models of unbounded $\mathrm{br}$!), define:
$$\mathsf{DD}_{\le 0} \stackrel{\mathrm{def}}{=} (\neg\mathsf{1amb})^\omega, \qquad \mathsf{DD}_{\le j+1} \stackrel{\mathrm{def}}{=} (\neg\mathsf{1amb} \lor \exists x.\,x[\mathsf{DD}_{\le j}])^\omega, \qquad \mathsf{DD}_{= j} \stackrel{\mathrm{def}}{=} \mathsf{DD}_{\le j} \land \neg\mathsf{DD}_{\le j-1} \;(j \ge 1),$$
$$\mathrm{Rep}^{\mathrm{fix}}_{n[]}(\mathcal{B}) \stackrel{\mathrm{def}}{=} \mathcal{B}^\omega \land \bigl([[\mathrm{open}\,n]].\,\mathbf{0}\bigr)^\omega \triangleright \Box(\mathcal{B} \mid \top), \qquad \mathsf{Rep}^{\mathrm{dd} \le K}_{n[]}(\mathcal{A}) \stackrel{\mathrm{def}}{=} \mathcal{A}^\omega \land \bigvee_{j=1}^{K} \bigl(\mathrm{Rep}^{\mathrm{fix}}_{n[]}(\mathcal{A} \land \mathsf{DD}_{= j}) \mid \top\bigr).$$

**Corollary 1.** For every closed $n$-expressive formula $\mathcal{A}$ whose models satisfy $\mathrm{dd}(P) \le K$, $\mathsf{Rep}^{\mathrm{dd} \le K}_{n[]}(\mathcal{A})$ satisfies the exact Section 4.3 specification of $!\mathcal{A}$ over all of `MA` (and is sound over all of `MA` even if $\mathcal{A}$ has models of depth $> K$).

*(VoR typo note: Table 5 on p. 19 prints $(n[\mathcal{A}])^\omega \land ([[\mathrm{open}\,n]].\,\mathbf{0})^\omega \triangleright \Box(n[\mathcal{A}] \mid \top)$ although Lemma 4.7(2) assumes $\mathcal{A}$ is already $n$-expressive and asserts $n[P_i] \models \mathcal{A}$; $\mathrm{Rep}^{\mathrm{fix}}_{n[]}(\mathcal{B})$ replaces $n[\mathcal{B}]$ by $\mathcal{B}$.)*

*Proof.* By induction on $j$ using Definition 4.2 (p. 19) and Lemma 1(2), $P \models \mathsf{DD}_{\le j} \iff \mathrm{dd}(P) \le j$, so $P \models \mathsf{DD}_{= j} \iff \mathrm{dd}(P) = j$ ($j \ge 1$). For each $j \in \{1, \dots, K\}$, $\mathcal{A} \land \mathsf{DD}_{= j}$ is depth-selective and $n$-expressive, so Lemma 4.7(2) (p. 20, with $\mathrm{Rep}^{\mathrm{fix}}_{n[]}$) applies directly. Soundness follows since $P \equiv S \mid U$ with $S \models \mathrm{Rep}^{\mathrm{fix}}_{n[]}(\mathcal{A} \land \mathsf{DD}_{= j})$ gives $\mathrm{Rep}(S) \neq \emptyset$ (hence $\mathrm{Rep}(P) \neq \emptyset$), while $P \models \mathcal{A}^\omega$ ensures every single component satisfies $\mathcal{A}$. Completeness follows by taking $S = {!}P_1$ where $P_1$ is any replicated component of $P$ and setting $j = \mathrm{dd}(P_1) \in \{1, \dots, K\}$. $\square$

### 5.2 Strictness of the $\Phi^{(k)}$ hierarchy
Fix any name $n$ and define recursively $U_0 \stackrel{\mathrm{def}}{=} 0$ and $U_{k+1} \stackrel{\mathrm{def}}{=} n[{!}U_k]$ for $k \ge 0$ (so $U_1 \equiv n[0]$, $U_2 = n[{!}n[0]]$, $U_3 = n[{!}n[{!}n[0]]]$, etc.). Clearly $U_{k+1}$ is single and $\mathrm{br}(U_{k+1}) = k$ for all $k \ge 0$.

Define for every closed process $V$ and integer $k \ge 1$ the property $\mathcal{J}_k(V)$: *$V$ contains a subterm of the form ${!}U_k$ reachable from the root of $V$ through only ambients, parallel composition $\mid$, and replication `!` (no capability prefix and no input).*

**Proposition 1.** For every $k \ge 0$:
1. *(Unreachability)* If $k \ge 0$ and $V$ satisfies $\mathcal{J}_{k+1}(V)$, then $V \not\models \Phi^{(k)}$.
2. *(Strict separation)* $U_{k+1} \models \Phi^{(k)}$ for all $k \ge 0$, and $U_{k+2} \models \Phi^{(k+1)} \land \neg\Phi^{(k)}$ for all $k \ge 0$.

*Proof.*
1. By induction on $k \ge 0$.
   - **$k = 0$:** If $\mathcal{J}_1(V)$ holds, then ${!}U_1 = {!}n[0]$ occurs under only ambients, $\mid$, and `!`, so $V$ cannot be structurally congruent to any `!`-free process (every axiom of $\equiv$ preserves the existence of a non-zero replicated subterm under only ambients, $\mid$, and `!` — indeed, by induction on $\mathrm{td}$, $\mathcal{J}_1(V)$ implies $V$ is not finite). Hence $V \not\models \phi_{\mathrm{fin}} = \Phi^{(0)}$.
   - **$k \ge 1$:** Suppose $\mathcal{J}_{k+1}(V)$ holds, and suppose for contradiction $V \models \Phi^{(k)}$. Pick $h \notin \mathrm{fn}(V)$. Then there exist $R_{\mathrm{in}}, R_{\mathrm{out}}, S', G$ with $h \notin \mathrm{fn}(R_{\mathrm{in}}) \cup \mathrm{fn}(R_{\mathrm{out}})$, $h[V \mid R_{\mathrm{in}}] \mid R_{\mathrm{out}} \Longrightarrow h[S'] \mid G$, and $S' \models (\Phi^{(k-1)})^\omega$.
     Observe that the property *"the body of the unique $h$-ambient satisfies $\mathcal{J}_{k+1}$"* (combined with $h$-isolation as in Lemma 2) is invariant under **every** reduction step of Lemma 2.3:
     - `Red-In`/`Red-Out` of $h$ itself carry the body of $h$ intact; `Red-Open`/`Red-In`/`Red-Out` targeting $h$ are impossible ($h$ is fresh).
     - Inside the body of $h$, the witness occurrence of ${!}U_{k+1}$ lies under only ambients, $\mid$, and `!`; by Lemma 1(3), unfolding/consuming one copy of $U_{k+1}$ leaves ${!}U_{k+1}$ intact (even inside an ambient opened by `Red-Open`, which simply removes one ambient layer above ${!}U_{k+1}$); and `Red-In`/`Red-Out` on any ambient enclosing ${!}U_{k+1}$ keeps ${!}U_{k+1}$ under only ambients, $\mid$, and `!` inside $h$.
     - `Red-Amb` inside an unfolded copy of $U_{k+1}$ leaves ${!}U_{k+1}$ untouched.
     Therefore at the end of the trace, $S'$ satisfies $\mathcal{J}_{k+1}(S')$. Let $S_1$ be the single top-level component of $S'$ (from $\mathrm{Rep}(S') \cup \mathrm{supp}(\mathrm{Lin}(S'))$) carrying the witness ${!}U_{k+1}$:
     - if ${!}U_{k+1}$ sits at top level of $S'$, then $[U_{k+1}]_\equiv \in \mathrm{Rep}(S')$, so we take $S_1 = U_{k+1} = n[{!}U_k]$, which satisfies $\mathcal{J}_k(S_1)$;
     - otherwise, ${!}U_{k+1}$ lies inside $S_1$ under only ambients, $\mid$, and `!`; since ${!}U_{k+1}$ itself contains $U_{k+1} = n[{!}U_k]$ under `!`, $S_1$ again satisfies $\mathcal{J}_k(S_1)$.
     In both cases, by the inductive hypothesis $S_1 \not\models \Phi^{(k-1)}$, so by Lemma 1(2) $S' \not\models (\Phi^{(k-1)})^\omega$, contradiction.
2. Since $\mathrm{br}(U_{k+1}) = k$, Lemma 4 gives $U_{k+1} \models \Phi^{(k)}$ for all $k \ge 0$ (and hence $U_{k+2} \models \Phi^{(k+1)}$). Since $U_{k+2} = n[{!}U_{k+1}]$ satisfies $\mathcal{J}_{k+1}(U_{k+2})$, part (1) gives $U_{k+2} \not\models \Phi^{(k)}$. $\square$

*(Remark: Monotonicity $P \models \Phi^{(k)} \implies P \models \Phi^{(k+1)}$ also holds immediately by induction on $k$ via $R_{\mathrm{in}} = R_{\mathrm{out}} = 0$, so $\Phi^{(0)} \subsetneq \Phi^{(1)} \subsetneq \Phi^{(2)} \subsetneq \cdots$ is a strictly ascending chain of `AL`-definable process classes.)*
