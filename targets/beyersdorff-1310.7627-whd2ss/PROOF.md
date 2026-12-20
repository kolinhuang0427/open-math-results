# Positive Resolution of Beyersdorff–Kullmann (`arXiv:1310.7627v2`) Question 6.7 (`que:whd2ss`)

## 1. Exact Statement and Main Theorem

**Source.** Olaf Beyersdorff and Oliver Kullmann, *"Hardness measures and resolution lower bounds"*, `arXiv:1310.7627v2` [cs.CC] (2014-02-17), §6 (`main.tex` L2810–2815); conference version *"Unified Characterisations of Resolution Hardness Measures"*, *SAT 2014*, LNCS 8561, pp. 170–187 (`doi:10.1007/978-3-319-09284-3_13`, where $\mathrm{whd}$, $\mathrm{semspace}$, $\mathrm{resspace}$ are written $\mathrm{awid}$, $\mathrm{css}$, $\mathrm{crs}$).

**Verbatim Question (`que:whd2ss`, Question 6.7):**
> Do there exist $F \in \mathrm{USAT}$ with $\mathrm{whd}(F) = 2$ and $\mathrm{semspace}(F)$ arbitrary high?
> 1. How to show lower bounds on semantic space different from $\mathrm{whd}$ ?

**Answer:** **YES.** There is an explicit, polynomial-size family $\{F_{\mathrm{sub}}(\Pi_h)\}_{h \ge 1} \subset \mathrm{USAT}$ of $4$-CNF formulas over the height-$h$ pyramid DAG $\Pi_h$ (with $n = (h+1)(h+2)$ variables and $m = \frac{3}{2}h^2 + \frac{5}{2}h + 3$ clauses) such that every formula has exact asymmetric width $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$ while its semantic clause space (under Definition 3.1 of `arXiv:1310.7627v2`, integrated erasure) grows as $\Omega(\sqrt{h}) = \Omega(n^{1/4}) \to \infty$.

**Main Theorem.** *For every integer $h \ge 1$, the unsatisfiable $4$-CNF formula $F_{\mathrm{sub}}(\Pi_h)$ defined in Section 2 satisfies:*
1. *$\mathrm{whd}\big(F_{\mathrm{sub}}(\Pi_h)\big) = 2$ (Definition 2.6 of `arXiv:1310.7627v2`);*
2. *$\mathrm{semspace}\big(F_{\mathrm{sub}}(\Pi_h)\big) \ge \sqrt{\dfrac{h - 160}{864}}$ for all $h \ge 161$ (Definition 3.1 of `arXiv:1310.7627v2`).*

*In particular, for every integer $k \ge 1$, setting $h := 864 k^2 + 160$ yields $F_{\mathrm{sub}}(\Pi_h) \in \mathrm{USAT}$ with $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$ and $\mathrm{resspace}(F_{\mathrm{sub}}(\Pi_h)) \ge \mathrm{semspace}(F_{\mathrm{sub}}(\Pi_h)) \ge k$.*

**Method (answering Item 1).** Asymmetric width $\mathrm{whd}(F) = 2$ rules out any lower bound via Atserias–Dalmau / $k$-consistency (Theorem 6.4 gives only $\mathrm{semspace}(F) \ge 2$). We bypass $\mathrm{whd}$ by combining:
1. a **background-theory projection** $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$ relative to the Horn-like $3$-clause transition theory $\Omega^+ = \{L_v^+, R_v^+\}$ (whose download steps become semantic no-ops while the $4$-clause pebbling axioms $M_v$ become exact $\mathrm{OR}_2$-pebbling implications over $\Omega^+$), translating any semantic refutation of $F_{\mathrm{sub}}(\Pi_h)$ into a complete chain-blob pebbling of $\Pi_h$ in the sense of Nordström–Håstad (`arXiv:0803.0661v1` §6; cf. *Theory of Computing* 9(14):471–557, 2013, fn. 5 p. 527 for the journal version using general blobs);
2. a new **Global Hall–Absorption Cost Bound** (Theorem 4 below) proving that any clause configuration $\mathcal{C}$ of size $s$ entailed by $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ has at most $16 s^2 + 1$ chargeable pebbles in $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$, proved by partitioning vertices into $16$ congruence classes with pairwise disjoint modification zones, taking a maximal-in-$a$ satisfying assignment $\varphi_1 \in \Omega^+$ (whose zero-set $Z(\varphi_1)$ has size $\le |\mathcal{C}_1|$ by unique-literal injectivity), and iterating Hall's Marriage Theorem at most $s$ times; and
3. Nordström–Håstad's unconditional chain-blob pebbling lower bound $\mathrm{multipebbling\text{-}price}(\Pi_h) \ge (h+2)/27$ (`arXiv:0803.0661v1` §9–§10).

*Remark on small witnesses.* For completeness, we note that finite separations $\mathrm{whd}(F) = 2, \mathrm{semspace}(F) = 4$ already occur at very small sizes (e.g., $F_{10} = B_6(1,2,3,4;+6) \cup B_3(5,7;-6)$ on $7$ variables and $10$ clauses); the Main Theorem above resolves the asymptotic question for arbitrarily high semantic space.

---

## 2. Preliminaries and Construction of $F_{\mathrm{sub}}(\Pi_h)$

### 2.1 Definitions from Beyersdorff–Kullmann (`arXiv:1310.7627v2`)

Let $\mathrm{Cl}$ denote the set of non-tautological clauses (finite sets of literals without complementary pairs) and $\mathrm{Cls}$ the set of finite clause-sets, with $\bot = \emptyset \in \mathrm{Cl}$ and $\top = \emptyset \in \mathrm{Cls}$. For a clause-set $F$, $c(F) = |F|$. Partial assignments $\varphi$ act on $F$ by instantiation $\varphi * F$ (removing satisfied clauses and falsified literals).

- **Asymmetric width (`def:whd`, Definition 2.6, L2021–2027):** For a resolution tree $T$, $\mathrm{whd}(T) = 0$ if $|\mathrm{nds}(T)| = 1$, and otherwise for children $w_1, w_2$ with subtrees $T_1, T_2$,
  $$\mathrm{whd}(T) := \max\big(\mathrm{whd}(T_1),\; \mathrm{whd}(T_2),\; \min(|C(w_1)|, |C(w_2)|)\big).$$
  For $F \in \mathrm{USAT}$, $\mathrm{whd}(F) := \min\{\mathrm{whd}(T) : T \text{ is a resolution refutation of } F\}$. By Definition 2.6 and §2.3 (L1973–1978), $\mathrm{whd}(\varphi * F) \le \mathrm{whd}(F)$ whenever $\varphi * F \in \mathrm{USAT}$.
- **Semantic space (`def:spaceres`, Definition 3.1, L2081–2092):** A *semantic $s$-sequence* for $F \in \mathrm{Cls}$ is a sequence $\mathcal{C}_1, \dots, \mathcal{C}_p \in \mathrm{Cls}$ with $\mathcal{C}_1 = \top$, $c(\mathcal{C}_t) \le s$ for all $t \in \{1, \dots, p\}$, and for each $t \ge 2$ either
  1. $\mathcal{C}_{t-1} \models \mathcal{C}_t$ (*inference*, which integrates simultaneous clause erasure and multi-clause semantic entailment), or
  2. $\mathcal{C}_t = \mathcal{C}_{t-1} \cup \{A\}$ for some $A \in F$ (*axiom download*).
  The sequence is *complete* if $\mathcal{C}_p \in \mathrm{USAT}$. For $F \in \mathrm{USAT}$, $\mathrm{semspace}(F)$ is the minimal $s \in \mathbb{N}$ admitting a complete semantic $s$-sequence for $F$. By Lemma 3.11 (`lem:relssrs`) and Theorem 3.20 (`thm:relssts`), $\mathrm{semspace}(F) \le \mathrm{resspace}(F) \le 3\,\mathrm{semspace}(F) - 2$.

### 2.2 The Pyramid DAG $\Pi_h$ and the Formula $F_{\mathrm{sub}}(\Pi_h)$

For an integer $h \ge 1$, the **pyramid DAG** $\Pi_h = (V(\Pi_h), E(\Pi_h))$ (`arXiv:0803.0661v1` §6, `def:pyramid-graphs`) is the layered DAG on levels $0, 1, \dots, h$ with vertex set
$$V(\Pi_h) := \big\{ (i, j) \in \mathbb{Z}^2 : 0 \le i \le h,\;\; 0 \le j \le h - i \big\},$$
sources $S(\Pi_h) = \{(0, j) : 0 \le j \le h\}$ at level $0$, unique sink $z = (h, 0)$ at level $h$, and for each internal vertex $v = (i, j)$ ($1 \le i \le h$), two directed incoming edges from its immediate predecessors
$$\mathrm{pred}(v) = \{u, w\} \quad\text{where}\quad u = (i-1, j),\;\; w = (i-1, j+1).$$
Similarly, $\mathrm{succ}(v) := \{p \in V(\Pi_h) : v \in \mathrm{pred}(p)\} \subseteq \{(i+1, j-1), (i+1, j)\}$. Because $\Pi_h$ is layered, every directed path from $(i_1, j_1)$ to $(i_2, j_2)$ has length $i_2 - i_1$ and satisfies
$$(i_1, j_1) \in \mathrm{below}(i_2, j_2) \;\Longleftrightarrow\; i_1 \le i_2 \text{ and } j_2 \le j_1 \le j_2 + (i_2 - i_1).$$
In particular, $\Pi_h$ is a layered pebbling DAG satisfying the sibling non-reachability property (`arXiv:0803.0661v1` §6, `def:blob-pebbling-DAG`).

**Definition of $F_{\mathrm{sub}}(\Pi_h)$.** Introduce two distinct Boolean variables $a_v, b_v$ for every vertex $v \in V(\Pi_h)$ (total $2|V(\Pi_h)| = (h+1)(h+2)$ variables). Define $F_{\mathrm{sub}}(\Pi_h)$ as the clause-set consisting of:
1. **Source clauses:** for each source $s = (0, j) \in S(\Pi_h)$,
   $$S_s := \{a_s,\; b_s\} \qquad (\text{length } 2).$$
2. **Edge-transition clauses ($\Omega^+$):** for every directed edge $(u \to v) \in E(\Pi_h)$,
   $$E_{u, v}^+ := \{a_u,\; \neg b_u,\; a_v\} \qquad (\text{length } 3).$$
   For an internal vertex $v$ with $\mathrm{pred}(v) = \{u, w\}$, we also write $L_v^+ := E_{u, v}^+$ and $R_v^+ := E_{w, v}^+$.
3. **Internal pebbling clauses:** for each internal vertex $v \in V(\Pi_h) \setminus S(\Pi_h)$ with $\mathrm{pred}(v) = \{u, w\}$,
   $$M_v := \{\neg a_u,\; \neg a_w,\; a_v,\; b_v\} \qquad (\text{length } 4).$$
4. **Sink clauses:** at the unique sink $z = (h, 0)$,
   $$Z_a := \{\neg a_z\}, \qquad Z_b := \{\neg b_z\} \qquad (\text{length } 1).$$

We denote the sink-free core by
$$F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h) := F_{\mathrm{sub}}(\Pi_h) \setminus \{Z_a, Z_b\},$$
and let $\Omega^+ \subseteq \{0, 1\}^{2|V(\Pi_h)|}$ denote the set of total truth assignments satisfying all edge-transition clauses:
$$\Omega^+ := \big\{ \varphi : \mathrm{var}(F_{\mathrm{sub}}(\Pi_h)) \to \{0, 1\} \;\big|\; \varphi \models E_{u, v}^+ \text{ for all } (u \to v) \in E(\Pi_h) \big\}.$$
Abusing notation slightly, we also write $\Omega^+$ for the clause-set $\{E_{u, v}^+ : (u \to v) \in E(\Pi_h)\}$ and write $\mathcal{F} \models_{\Omega^+} \mathcal{G}$ to mean $\mathcal{F} \cup \Omega^+ \models \mathcal{G}$ (equivalently, every $\varphi \in \Omega^+$ satisfying $\mathcal{F}$ satisfies $\mathcal{G}$).

---

## 3. Exact Asymmetric Width: $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$

**Theorem 1.** *For every integer $h \ge 1$, $F_{\mathrm{sub}}(\Pi_h) \in \mathrm{USAT}$ and $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$.*

*Proof.* **Upper bound ($\mathrm{whd} \le 2$ and unsatisfiability).** We construct a $2$-resolution derivation of the $2$-clause $\{a_v, b_v\}$ for every vertex $v \in V(\Pi_h)$ by induction on the level $i = \mathrm{level}(v) \in \{0, 1, \dots, h\}$:
- *Base ($i = 0$):* For every source $s = (0, j)$, $\{a_s, b_s\} = S_s \in F_{\mathrm{sub}}(\Pi_h)$ is an axiom (tree of asymmetric width $0 \le 2$).
- *Inductive step ($i \ge 1$):* Let $v = (i, j)$ with predecessors $u = (i-1, j)$ and $w = (i-1, j+1)$. By the induction hypothesis, there are $2$-resolution proofs deriving $\{a_u, b_u\}$ and $\{a_w, b_w\}$ from $F_{\mathrm{sub}}(\Pi_h)$. Perform four resolution steps:
  1. $\{a_u, b_u\} \otimes_{b_u} L_v^+ = \{a_u, b_u\} \otimes_{b_u} \{a_u, \neg b_u, a_v\} = \{a_u, a_v\}$, with $\min(2, 3) = 2$;
  2. $\{a_w, b_w\} \otimes_{b_w} R_v^+ = \{a_w, b_w\} \otimes_{b_w} \{a_w, \neg b_w, a_v\} = \{a_w, a_v\}$, with $\min(2, 3) = 2$;
  3. $M_v \otimes_{a_u} \{a_u, a_v\} = \{\neg a_u, \neg a_w, a_v, b_v\} \otimes_{a_u} \{a_u, a_v\} = \{\neg a_w, a_v, b_v\}$, with $\min(4, 2) = 2$;
  4. $\{\neg a_w, a_v, b_v\} \otimes_{a_w} \{a_w, a_v\} = \{a_v, b_v\}$, with $\min(3, 2) = 2$.
  Thus $\{a_v, b_v\}$ has a $2$-resolution derivation from $F_{\mathrm{sub}}(\Pi_h)$.
- *Termination at sink $z = (h, 0)$:* Resolve $\{a_z, b_z\}$ with $Z_a = \{\neg a_z\}$ (min parent length $1$) to obtain $\{b_z\}$, and resolve $\{b_z\}$ with $Z_b = \{\neg b_z\}$ (min parent length $1$) to obtain $\bot$.

Hence $F_{\mathrm{sub}}(\Pi_h) \in \mathrm{USAT}$ and $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) \le 2$.

**Lower bound ($\mathrm{whd} \ge 2$).** Consider the partial assignment $\varphi_0 := \{a_z \mapsto 0,\; b_z \mapsto 0\}$ and let $F' := \varphi_0 * F_{\mathrm{sub}}(\Pi_h)$.
- The sink unit clauses $Z_a = \{\neg a_z\}$ and $Z_b = \{\neg b_z\}$ are satisfied by $\varphi_0$ and removed.
- At the sink $z$ (with predecessors $z_L = (h-1, 0)$ and $z_R = (h-1, 1)$), $L_z^+ \mapsto \{a_{z_L}, \neg b_{z_L}\}$ (length $2$), $R_z^+ \mapsto \{a_{z_R}, \neg b_{z_R}\}$ (length $2$), and $M_z \mapsto \{\neg a_{z_L}, \neg a_{z_R}\}$ (length $2$).
- Every other clause of $F_{\mathrm{sub}}(\Pi_h)$ does not mention $a_z$ or $b_z$ and retains its original length $\in \{2, 3, 4\}$.

Thus $F' \in \mathrm{USAT}$ contains no clause of length $\le 1$ (every clause in $F'$ has length $\ge 2$). In any resolution tree $T$ with premises in $F'$, every leaf has clause-length $\ge 2$; therefore a non-trivial tree $T$ must contain an internal node whose two children are both leaves, giving $\mathrm{whd}(T) \ge 2$. Since $\bot \notin F'$, any resolution refutation of $F'$ is non-trivial, so $\mathrm{whd}(F') \ge 2$. By monotonicity of $\mathrm{whd}$ under partial assignments (`arXiv:1310.7627v2` §2.3, L1973–1978), $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) \ge \mathrm{whd}(F') \ge 2$. Therefore $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$. $\blacksquare$

---

## 4. Reduction to Sink-Free Core Derivations

**Theorem 2 (Sink-Clause Elimination).** *Suppose $F_{\mathrm{sub}}(\Pi_h)$ admits a complete semantic $s$-sequence $\mathcal{C}_1, \dots, \mathcal{C}_p$ (Definition 3.1 of `arXiv:1310.7627v2`). Then there exists a semantic $s$-sequence $\widetilde{\mathcal{C}}_1, \dots, \widetilde{\mathcal{C}}_q$ for $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ such that $c(\widetilde{\mathcal{C}}_t) \le s$ for all $1 \le t \le q$ and $\widetilde{\mathcal{C}}_q \models \{a_z, b_z\}$.*

*Proof.* For each clause-set $\mathcal{C}$, define the sink-weakened clause-set
$$W_z(\mathcal{C}) := \big\{ C \cup \{a_z, b_z\} \;\big|\; C \in \mathcal{C},\;\; \neg a_z \notin C,\;\; \neg b_z \notin C \big\}.$$
Clearly $c(W_z(\mathcal{C})) \le c(\mathcal{C})$, and $W_z(\top) = \top$. Observe two semantic properties:
1. *Preservation of entailment:* If $\mathcal{C} \models \mathcal{D}$, then $W_z(\mathcal{C}) \models W_z(\mathcal{D})$. Indeed, let $\varphi$ satisfy $W_z(\mathcal{C})$ and suppose for contradiction that $\varphi$ falsifies some $D \cup \{a_z, b_z\} \in W_z(\mathcal{D})$ (where $D \in \mathcal{D}$ contains neither $\neg a_z$ nor $\neg b_z$). Then $\varphi(a_z) = \varphi(b_z) = 0$ and $\varphi$ falsifies $D$. For every $C \in \mathcal{C}$: if $\neg a_z \in C$ or $\neg b_z \in C$, then $\varphi$ satisfies $C$ because $\varphi(a_z) = \varphi(b_z) = 0$; otherwise $C \cup \{a_z, b_z\} \in W_z(\mathcal{C})$ is satisfied by $\varphi$ while $\varphi(a_z) = \varphi(b_z) = 0$, so $\varphi$ satisfies $C$. Thus $\varphi$ satisfies $\mathcal{C}$ and falsifies $D$, contradicting $\mathcal{C} \models \mathcal{D}$.
2. *Final entailment:* Since $\mathcal{C}_p \in \mathrm{USAT}$, we have $\mathcal{C}_p \models \bot$, so by the same argument any $\varphi$ satisfying $W_z(\mathcal{C}_p)$ cannot set $\varphi(a_z) = \varphi(b_z) = 0$; hence $W_z(\mathcal{C}_p) \models \{a_z, b_z\}$.

Now expand the sequence $W_z(\mathcal{C}_1), \dots, W_z(\mathcal{C}_p)$ into a valid semantic $s$-sequence for $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$:
- Start with $\widetilde{\mathcal{C}}_1 = W_z(\mathcal{C}_1) = \top$.
- For each step $\mathcal{C}_{t-1} \to \mathcal{C}_t$ ($t \ge 2$):
  - If $\mathcal{C}_{t-1} \models \mathcal{C}_t$ (inference), then $W_z(\mathcal{C}_{t-1}) \models W_z(\mathcal{C}_t)$ by Property 1, which is a single inference step of size $\le s$.
  - If $\mathcal{C}_t = \mathcal{C}_{t-1} \cup \{A\}$ with $A \in \{Z_a, Z_b\}$ or $A \in \mathcal{C}_{t-1}$, then $W_z(\mathcal{C}_t) = W_z(\mathcal{C}_{t-1})$ (no-op).
  - If $\mathcal{C}_t = \mathcal{C}_{t-1} \cup \{A\}$ with $A \in F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h) \setminus \mathcal{C}_{t-1}$, then $c(\mathcal{C}_{t-1}) = c(\mathcal{C}_t) - 1 \le s - 1$, hence $c(W_z(\mathcal{C}_{t-1})) \le s - 1$. First download the axiom $A \in F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ to form $W_z(\mathcal{C}_{t-1}) \cup \{A\}$ (size $\le s$), and then apply one inference step $W_z(\mathcal{C}_{t-1}) \cup \{A\} \models W_z(\mathcal{C}_{t-1}) \cup \{A \cup \{a_z, b_z\}\} = W_z(\mathcal{C}_t)$ (size $\le s$; note $A \in F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ contains neither $\neg a_z$ nor $\neg b_z$, and $A \models A \cup \{a_z, b_z\}$).

Every configuration in the resulting sequence has size $\le s$, all downloads come from $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$, and the final configuration $W_z(\mathcal{C}_p)$ entails $\{a_z, b_z\}$. $\blacksquare$

Note also a basic soundness invariant: for every $\widetilde{\mathcal{C}}_t$ in a semantic sequence for $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$, we have $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h) \models \widetilde{\mathcal{C}}_t$. Because the all-ones assignment $\mathbf{1}_{\mathrm{all}}$ (setting $a_v = b_v = 1$ for all $v \in V(\Pi_h)$) satisfies every clause of $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ (every clause of $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ contains at least one positive literal $+a_v$), $\mathbf{1}_{\mathrm{all}}$ satisfies $\widetilde{\mathcal{C}}_t \cup \Omega^+$ as well as every source-like clause $\{a_v, b_v\}$ ($v \in V(\Pi_h)$).

---

## 5. $\Omega^+$-Induced Chain-Blob Pebbling Translation

We recall the exact chain-blob pebble game of Nordström–Håstad (`arXiv:0803.0661v1` §6, `def:C-multi-pebble-configuration`, `def:C-modified-pebble-game`, `def:C-multi-pebbling-price`; cf. *Theory of Computing* 9(14):471–557, 2013, Defs. 4.5–4.7 and fn. 5 p. 527, where the journal version generalized blobs to arbitrary nonempty vertex sets and dropped $\cap\,\mathrm{lpp}(B)$ from Merger and Inflation) specialized to $\Pi_h$:

- A **chain** $B \subseteq V(\Pi_h)$ is a nonempty totally ordered set under reachability in $\Pi_h$, with unique bottom vertex $\mathrm{bot}(B)$ and unique top vertex $\mathrm{top}(B)$.
- Let $\mathrm{paths}(B)$ denote the set of vertices lying on at least one directed path from $\mathrm{bot}(B)$ to $\mathrm{top}(B)$ that visits every vertex of $B$. Let $\mathrm{below}^\circ(v) := \mathrm{below}(v) \setminus \{v\}$. The set of **legal white pebble positions** for a chain $B$ is
  $$\mathrm{lpp}(B) := \mathrm{below}^\circ(\mathrm{bot}(B)) \;\cup\; (\mathrm{paths}(B) \setminus B).$$
  Note that $v \in \mathrm{lpp}(B)$ implies $v \notin B$ and $B \cup \{v\}$ is a chain, and $\mathrm{lpp}(B \cup \{v\}) \subseteq \mathrm{lpp}(B)$.
- A **chain-blob subconfiguration** is a pair $[B]W$ where $B \neq \emptyset$ is a chain and $W \subseteq \mathrm{lpp}(B)$ (hence $B \cap W = \emptyset$). A **configuration** $\mathcal{P}$ is a set of subconfigurations.
- **Moves** from $\mathcal{P}_{t-1}$ to $\mathcal{P}_t$:
  1. *Introduction:* $\mathcal{P}_t = \mathcal{P}_{t-1} \cup \{[v]\mathrm{pred}(v)\}$ for any $v \in V(\Pi_h)$ (with $\mathrm{pred}(s) = \emptyset$ for sources $s$).
  2. *Merger:* $\mathcal{P}_t = \mathcal{P}_{t-1} \cup \{[B]W\}$ if there exist $[B_1]W_1, [B_2]W_2 \in \mathcal{P}_{t-1}$ such that $B_1 \cup B_2$ is a chain, $B_1 \cap W_2 = \emptyset$, $B_2 \cap W_1 = \{v\}$ (a singleton), $B = (B_1 \cup B_2) \setminus \{v\}$, and $W = ((W_1 \cup W_2) \setminus \{v\}) \cap \mathrm{lpp}(B)$.
  3. *Inflation:* $\mathcal{P}_t = \mathcal{P}_{t-1} \cup \{[B]W\}$ if there exists $[B']W' \in \mathcal{P}_{t-1}$ such that $B \supseteq B'$ ($B$ a chain), $B \cap W' = \emptyset$, and $W \supseteq W' \cap \mathrm{lpp}(B)$ (with $W \subseteq \mathrm{lpp}(B)$).
  4. *Erasure:* $\mathcal{P}_t = \mathcal{P}_{t-1} \setminus \{[B]W\}$.
- A **complete chain-blob pebbling** of $\Pi_h$ is a sequence $\mathcal{P}_0 = \emptyset, \mathcal{P}_1, \dots, \mathcal{P}_\tau = \{[z]\emptyset\}$ following the rules above.
- **Cost (`def:C-multi-pebbling-price`):** For a configuration $\mathcal{P}$, its chargeable black vertices, chargeable white vertices, chargeable vertex set, and cost are:
  $$B_{\mathrm{chg}}(\mathcal{P}) := \big\{\mathrm{bot}(B) : [B]W \in \mathcal{P}\big\}, \qquad W_{\mathrm{chg}}(\mathcal{P}) := \bigcup_{[B]W \in \mathcal{P}} \big(W \cap \mathrm{below}(\mathrm{bot}(B))\big),$$
  $$R(\mathcal{P}) := B_{\mathrm{chg}}(\mathcal{P}) \cup W_{\mathrm{chg}}(\mathcal{P}), \qquad \mathrm{cost}(\mathcal{P}) := |R(\mathcal{P})|.$$
  The cost of a pebbling $\mathcal{P} = (\mathcal{P}_0, \dots, \mathcal{P}_\tau)$ is $\mathrm{cost}(\mathcal{P}) := \max_{0 \le t \le \tau} \mathrm{cost}(\mathcal{P}_t)$, and $\mathrm{multipebbling\text{-}price}(\Pi_h)$ is the minimum cost of any complete chain-blob pebbling of $\Pi_h$.

### 5.1 Global-Minimal $\Omega^+$-Induced Subconfigurations

For any vertex sets $S, B \subseteq V(\Pi_h)$, define
$$\mathrm{blacktruth}(S) := \big\{\{a_v, b_v\} : v \in S\big\}, \qquad \mathrm{cl}(B) := \bigvee_{b \in B} (a_b \lor b_b) = \bigcup_{b \in B} \{a_b, b_b\} \in \mathrm{Cl}$$
(with $\mathrm{cl}(\emptyset) := \bot$).

**Definition (Global-Minimal $\Omega^+$-Induced Configuration $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$).** Let $\mathcal{C}$ be a clause-set entailed by $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$. A chain-blob subconfiguration $[B]W$ ($B \neq \emptyset$ a chain, $W \subseteq \mathrm{lpp}(B)$) belongs to $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$ if and only if there exists a vertex set $S \subseteq V(\Pi_h) \setminus B$ such that $W = S \cap \mathrm{lpp}(B)$ and:
1. $\mathcal{C} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B)$;
2. for every strict subset $S' \subsetneq S$, $\mathcal{C} \cup \mathrm{blacktruth}(S') \not\models_{\Omega^+} \mathrm{cl}(B)$;
3. for every strict subset $B' \subsetneq B$, $\mathcal{C} \cup \mathrm{blacktruth}(S) \not\models_{\Omega^+} \mathrm{cl}(B')$.

We write $R(\mathcal{C}) := R(\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C}))$.

**Lemma 3.1 (Basic Properties of $\mathcal{P}_{\Omega^+}^{\min}$).**
1. *($\Omega^+$-cleanliness):* For every $B \subseteq V(\Pi_h)$, the assignment $\psi_B^{\mathrm{clean}}$ setting $(a_v, b_v) := (0, 0)$ for $v \in B$ and $(a_v, b_v) := (1, 1)$ for $v \notin B$ belongs to $\Omega^+$. Consequently, $\mathcal{P}_{\Omega^+}^{\min}(\top) = \emptyset$.
2. *(Inflation closure):* Suppose $\mathcal{C}$ is entailed by $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$, $B \neq \emptyset$ is a chain, $S \subseteq V(\Pi_h) \setminus B$, and $\mathcal{C} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B)$. Then $[B](S \cap \mathrm{lpp}(B))$ is derivable from $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$ by at most one Inflation move.
3. *(Equivalence of $M_r$ over $\Omega^+$):* For every internal vertex $r \in V(\Pi_h) \setminus S(\Pi_h)$ with $\mathrm{pred}(r) = \{u, w\}$,
   $$\Omega^+ \cup \{M_r\} \;\equiv\; \Omega^+ \cup \big\{\big((a_u \lor b_u) \land (a_w \lor b_w)\big) \implies (a_r \lor b_r)\big\}.$$
4. *(End configuration):* If $\mathcal{C}$ is entailed by $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ and $\mathcal{C} \models \{a_z, b_z\}$, then $[z]\emptyset \in \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$.

*Proof.*
1. For any edge $(u \to v) \in E(\Pi_h)$, check $E_{u, v}^+ = \{a_u, \neg b_u, a_v\}$ under $\psi_B^{\mathrm{clean}}$: if $u \in B$, then $b_u = 0$ satisfies $\neg b_u$; if $u \notin B$, then $a_u = 1$ satisfies $a_u$. Hence $\psi_B^{\mathrm{clean}} \in \Omega^+$. For any nonempty chain $B$ and $S \subseteq V(\Pi_h) \setminus B$, $\psi_B^{\mathrm{clean}}$ satisfies $\mathrm{blacktruth}(S)$ and falsifies $\mathrm{cl}(B)$, so $\top \cup \mathrm{blacktruth}(S) \not\models_{\Omega^+} \mathrm{cl}(B)$, proving $\mathcal{P}_{\Omega^+}^{\min}(\top) = \emptyset$.
2. Choose $S' \subseteq S$ minimal such that $\mathcal{C} \cup \mathrm{blacktruth}(S') \models_{\Omega^+} \mathrm{cl}(B)$, and then choose $B' \subseteq B$ minimal such that $\mathcal{C} \cup \mathrm{blacktruth}(S') \models_{\Omega^+} \mathrm{cl}(B')$ (then shrink $S'$ again if needed, iterating until $(S', B')$ is simultaneously minimal for both conditions — which terminates since $|S'| + |B'|$ decreases strictly). Since $\mathbf{1}_{\mathrm{all}}$ satisfies $\mathcal{C} \cup \mathrm{blacktruth}(S') \cup \Omega^+$, we must have $B' \neq \emptyset$. Since $B' \subseteq B$ and $B$ is a chain, $B'$ is a chain, and $S' \subseteq S \subseteq V(\Pi_h) \setminus B \subseteq V(\Pi_h) \setminus B'$. Thus $[B']W' \in \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$ where $W' = S' \cap \mathrm{lpp}(B')$. Check the Inflation conditions from $[B']W'$ to $[B](S \cap \mathrm{lpp}(B))$: $B \supseteq B'$; $B \cap W' \subseteq B \cap S' \subseteq B \cap S = \emptyset$; and $W' \cap \mathrm{lpp}(B) \subseteq S' \cap \mathrm{lpp}(B) \subseteq S \cap \mathrm{lpp}(B)$. Thus $[B](S \cap \mathrm{lpp}(B))$ is obtained by one Inflation (or is already equal to $[B']W'$).
3. Clearly $((a_u \lor b_u) \land (a_w \lor b_w) \implies (a_r \lor b_r))$ implies $M_r = \{\neg a_u, \neg a_w, a_r, b_r\}$. Conversely, let $\varphi \in \Omega^+$ satisfy $M_r$, and assume $\varphi(a_u \lor b_u) = \varphi(a_w \lor b_w) = 1$. If $\varphi(a_u) = 0$, then $\varphi(b_u) = 1$, so $L_r^+ = \{a_u, \neg b_u, a_r\} \in \Omega^+$ forces $\varphi(a_r) = 1$. Similarly if $\varphi(a_w) = 0$, then $R_r^+ \in \Omega^+$ forces $\varphi(a_r) = 1$. If $\varphi(a_u) = \varphi(a_w) = 1$, then $M_r$ forces $\varphi(a_r \lor b_r) = 1$.
4. Take $B = \{z\}$ and $S = \emptyset$. Condition 1 holds since $\mathcal{C} \models \{a_z, b_z\} = \mathrm{cl}(\{z\})$; Condition 2 is vacuous; Condition 3 holds because $B' = \emptyset$ requires $\mathcal{C} \cup \Omega^+ \in \mathrm{USAT}$, contradicting $\mathbf{1}_{\mathrm{all}} \models \mathcal{C} \cup \Omega^+$. $\blacksquare$

**Lemma 3.2 (Axiom-Download Building Blocks, analogue of `lem:C-lemma-axiom-download-pebble-induction`).** *Let $\mathcal{C}_t = \mathcal{C}_{t-1} \cup \{A\}$ where $A \in \{S_r, M_r\}$ for a vertex $r \in V(\Pi_h)$, and let $[B]W \in \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C}_t) \setminus \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C}_{t-1})$ with witness $S \subseteq V(\Pi_h) \setminus B$ ($W = S \cap \mathrm{lpp}(B)$). If $\mathcal{C}_{t-1} \cup \mathrm{blacktruth}(S) \not\models_{\Omega^+} \mathrm{cl}(B)$, then:*
1. *$r \notin S$;*
2. *$\mathrm{pred}(r) \cap B = \emptyset$;*
3. *if $r \notin B$, then $[B](W \cup (\{r\} \cap \mathrm{lpp}(B)))$ is derivable from $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C}_{t-1})$ by at most one Inflation;*
4. *if $r$ is internal and $v \in \mathrm{pred}(r)$ satisfies $v \in \mathrm{lpp}(B) \setminus S$, then $[B \cup \{v\}](S \cap \mathrm{lpp}(B \cup \{v\}))$ is derivable from $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C}_{t-1})$ by at most one Inflation.*

*Proof.* Note first that $\mathrm{blacktruth}(\{r\}) = \{\{a_r, b_r\}\}$ implies $A$ (for both $A = S_r = \{a_r, b_r\}$ and $A = M_r = \{\neg a_u, \neg a_w, a_r, b_r\}$).
1. If $r \in S$, then $\mathrm{blacktruth}(S) \models A$, so $\mathcal{C}_{t-1} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B)$, contradicting the hypothesis.
2. For a source $r$, $\mathrm{pred}(r) = \emptyset$. For an internal $r$ with $A = M_r = \{\neg a_u, \neg a_w, a_r, b_r\}$, suppose $v \in \{u, w\} \cap B$. Every assignment falsifying $\mathrm{cl}(B)$ sets $a_v = 0$, which satisfies $\neg a_v \in M_r$; hence $M_r$ is redundant in $\mathcal{C}_{t-1} \cup \{M_r\} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B)$, contradicting the hypothesis.
3. Since $\mathrm{blacktruth}(\{r\}) \models A$, we have $\mathcal{C}_{t-1} \cup \mathrm{blacktruth}(S \cup \{r\}) \models_{\Omega^+} \mathrm{cl}(B)$. When $r \notin B$, $S \cup \{r\} \subseteq V(\Pi_h) \setminus B$, so Lemma 3.1(2) yields $[B]((S \cup \{r\}) \cap \mathrm{lpp}(B)) = [B](W \cup (\{r\} \cap \mathrm{lpp}(B)))$ by at most one Inflation from $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C}_{t-1})$.
4. Since $A = M_r$ contains $\neg a_v$, any assignment falsifying $\mathrm{cl}(B \cup \{v\})$ sets $a_v = 0$ and thus satisfies $M_r$. Hence $\mathcal{C}_{t-1} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B \cup \{v\})$. Since $v \in \mathrm{lpp}(B) \setminus S$, $B \cup \{v\}$ is a chain disjoint from $S$, so Lemma 3.1(2) yields $[B \cup \{v\}](S \cap \mathrm{lpp}(B \cup \{v\}))$ by at most one Inflation from $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C}_{t-1})$. $\blacksquare$

**Theorem 3 (Complete Chain-Blob Pebbling Translation).** *Let $\widetilde{\mathcal{C}}_1 = \top, \widetilde{\mathcal{C}}_2, \dots, \widetilde{\mathcal{C}}_q$ be a semantic $s$-sequence for $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ with $\widetilde{\mathcal{C}}_q \models \{a_z, b_z\}$, and let $\mathcal{P}_t := \mathcal{P}_{\Omega^+}^{\min}(\widetilde{\mathcal{C}}_t)$ ($1 \le t \le q$). Then there is a complete chain-blob pebbling $\mathcal{P}$ of $\Pi_h$ with*
$$\mathrm{cost}(\mathcal{P}) \;\le\; \max_{2 \le t \le q} \Big(\mathrm{cost}(\mathcal{P}_{t-1}) + \mathrm{cost}(\mathcal{P}_t)\Big) + 4.$$

*Proof.* By Lemma 3.1(1) and 3.1(4), $\mathcal{P}_1 = \emptyset$ and $[z]\emptyset \in \mathcal{P}_q$. We show how to transition legally from $\mathcal{P}_{t-1}$ to $\mathcal{P}_t$ for each $t \in \{2, \dots, q\}$ while keeping every intermediate configuration's chargeable vertex set contained in $R(\mathcal{P}_{t-1}) \cup R(\mathcal{P}_t)$ plus at most $4$ vertices (after reaching $\mathcal{P}_q$, erase all subconfigurations except $[z]\emptyset$, which only decreases cost).

- **Inference step ($\widetilde{\mathcal{C}}_{t-1} \models \widetilde{\mathcal{C}}_t$):** For every $[B]W \in \mathcal{P}_t \setminus \mathcal{P}_{t-1}$ with witness $S$, we have $\widetilde{\mathcal{C}}_{t-1} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B)$, so by Lemma 3.1(2) $[B]W$ is derived from $\mathcal{P}_{t-1}$ by a single Inflation. Perform these Inflations sequentially to reach $\mathcal{P}_{t-1} \cup \mathcal{P}_t$, then erase $\mathcal{P}_{t-1} \setminus \mathcal{P}_t$. Every intermediate configuration is a subset of $\mathcal{P}_{t-1} \cup \mathcal{P}_t$, whose cost is $|R(\mathcal{P}_{t-1}) \cup R(\mathcal{P}_t)| \le \mathrm{cost}(\mathcal{P}_{t-1}) + \mathrm{cost}(\mathcal{P}_t)$.

- **Edge-transition download ($\widetilde{\mathcal{C}}_t = \widetilde{\mathcal{C}}_{t-1} \cup \{E_{u, v}^+\}$):** Because $E_{u, v}^+ \in \Omega^+$, $\widetilde{\mathcal{C}}_t \equiv_{\Omega^+} \widetilde{\mathcal{C}}_{t-1}$, so $\mathcal{P}_t = \mathcal{P}_{t-1}$ (zero moves).

- **Pebbling-axiom download ($\widetilde{\mathcal{C}}_t = \widetilde{\mathcal{C}}_{t-1} \cup \{A\}$, $A \in \{S_r, M_r\}$):** We derive each new subconfiguration $[B]W \in \mathcal{P}_t \setminus \mathcal{P}_{t-1}$ (with witness $S$, $W = S \cap \mathrm{lpp}(B)$, bottom vertex $b := \mathrm{bot}(B)$) one at a time from $\mathcal{P}_{t-1}$ (keeping already-derived elements of $\mathcal{P}_t$ and immediately erasing any temporary intermediate subconfigurations not in $\mathcal{P}_{t-1} \cup \mathcal{P}_t$ after deriving $[B]W$), and finally erase $\mathcal{P}_{t-1} \setminus \mathcal{P}_t$.
  If $\widetilde{\mathcal{C}}_{t-1} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B)$, then $[B]W$ follows in one Inflation from $\mathcal{P}_{t-1}$ (Lemma 3.1(2), $0$ extra chargeable vertices). Otherwise Lemma 3.2 applies. Let $\mathrm{pred}(r) = \{p, q\}$ when $r$ is internal. Following the five exhaustive cases for the location of $r$ relative to $B$ (`arXiv:0803.0661v1` §7, Cases 1–5):

  - *Case 1: $r \notin B \cup \mathrm{lpp}(B)$.* Then $\{r\} \cap \mathrm{lpp}(B) = \emptyset$, so Lemma 3.2(3) derives $[B]W$ in one Inflation from $\mathcal{P}_{t-1}$ ($0$ extra vertices).

  - *Case 2: $r \in \mathrm{paths}(B) \setminus B$.* Then $r$ is internal (strictly above $b$), $r \in \mathrm{lpp}(B)$, so Lemma 3.2(3) derives $[B](W \cup \{r\})$ by Inflation from $\mathcal{P}_{t-1}$ (chargeable vertices $\subseteq R([B]W)$ since $r \notin \mathrm{below}(b)$). Since $r \in \mathrm{paths}(B)$ is above $b$, at least one predecessor of $r$ lies in $\mathrm{paths}(B)$. By Lemma 3.2(2), $\{p, q\} \cap B = \emptyset$. By symmetry:
    - *Subcase 2a ($p \in \mathrm{paths}(B), q \notin \mathrm{paths}(B)$):* Since $r \in \mathrm{paths}(B) \setminus B$ and $\Pi_h$ is layered (a directed path visits at most one vertex per level), no vertex of $B$ shares $\mathrm{level}(r)$, and similarly no vertex of $B$ shares $\mathrm{level}(p)$ (since $p \in \mathrm{paths}(B) \setminus B$). Thus $v := \max(\mathrm{below}(p) \cap B)$ exists uniquely, and every vertex of $B$ has level either $\le \mathrm{level}(v)$ (lying below $v$ on a path through $B$ and $p$) or $> \mathrm{level}(r)$ (lying above $r$ on a path through $B$ and $r$). Hence concatenating a path via $B$ up to $v$, any path from $v$ to $r$, and a path via $B$ from $r$ upward splices into a path in $\mathrm{paths}(B)$, so $q \notin \mathrm{paths}(B) \implies q \notin \mathrm{paths}(\{v, r\})$; since $\mathrm{level}(q) = \mathrm{level}(p) > \mathrm{level}(v)$, $q \notin \mathrm{below}^\circ(v)$, giving $q \notin \mathrm{lpp}(\{v, r\})$ and $p \in \mathrm{lpp}(\{v, r\})$. Introduce $[r]\{p, q\}$ and inflate it to $[\{v, r\}]\{p\}$.
      - If $p \in W$: merge $[B](W \cup \{r\})$ with $[\{v, r\}]\{p\}$ on $r$ to obtain $[B \cup \{v\}]((W \cup \{p\}) \cap \mathrm{lpp}(B)) = [B]W$.
      - If $p \notin W$: then $p \notin S$ (since $p \in \mathrm{lpp}(B)$), so Lemma 3.2(4) derives $[B \cup \{p\}]W_p$ with $W_p = S \cap \mathrm{lpp}(B \cup \{p\}) \subseteq W$ (as $\mathrm{lpp}(B \cup \{p\}) \subseteq \mathrm{lpp}(B)$). Merge $[\{v, r\}]\{p\}$ with $[B \cup \{p\}]W_p$ on $p$ to obtain $[B \cup \{r\}](W_p \cap \mathrm{lpp}(B \cup \{r\}))$, then merge $[B](W \cup \{r\})$ with $[B \cup \{r\}](W_p \cap \mathrm{lpp}(B \cup \{r\}))$ on $r$ to obtain $[B]W$ (since $W_p \subseteq W \subseteq \mathrm{lpp}(B)$ and $r \notin W$).
    - *Subcase 2b ($\{p, q\} \subseteq \mathrm{paths}(B) \setminus B \subseteq \mathrm{lpp}(B)$):* Introduce $[r]\{p, q\}$.
      - If $\{p, q\} \subseteq W$: merge $[B](W \cup \{r\})$ with $[r]\{p, q\}$ on $r$ to obtain $[B]W$.
      - If $p \in W, q \notin W$: $q \in \mathrm{lpp}(B) \setminus S$, so Lemma 3.2(4) derives $[B \cup \{q\}]W_q$ ($W_q \subseteq W$). Merge $[r]\{p, q\}$ with $[B \cup \{q\}]W_q$ on $q$ to get $[B \cup \{r\}]((W_q \cup \{p\}) \cap \mathrm{lpp}(B \cup \{r\}))$, then merge $[B](W \cup \{r\})$ with it on $r$ to obtain $[B]W$ (since $W_q \cup \{p\} \subseteq W \subseteq \mathrm{lpp}(B)$ and $r \notin W$).
      - If $\{p, q\} \cap W = \emptyset$: Lemma 3.2(4) derives $[B \cup \{p\}]W_p$ and $[B \cup \{q\}]W_q$ ($W_p, W_q \subseteq W$). First merge $[r]\{p, q\}$ with $[B \cup \{p\}]W_p$ on $p$ to get $[B \cup \{r\}]((W_p \cup \{q\}) \cap \mathrm{lpp}(B \cup \{r\}))$. Because $q, r \in \mathrm{paths}(B) \setminus B$ with $q \in \mathrm{pred}(r)$, splicing a path through $B$ up to $q$, the edge $(q \to r)$, and a path through $B$ from $r$ upward gives $q \in \mathrm{paths}(B \cup \{r\}) \setminus (B \cup \{r\}) \subseteq \mathrm{lpp}(B \cup \{r\})$, so $q$ is retained in the white set and the second merger with $[B \cup \{q\}]W_q$ on $q$ satisfies $B_2 \cap W_1 = \{q\}$, yielding $[B \cup \{r\}]((W_p \cup W_q) \cap \mathrm{lpp}(B \cup \{r\}))$; finally merge $[B](W \cup \{r\})$ with it on $r$ to obtain $[B]W$ (since $W_p \cup W_q \subseteq W \subseteq \mathrm{lpp}(B)$ and $r \notin W$).
    - *Extra chargeable vertices in Case 2:* All blobs containing $B$ have bottom vertex $b$ and chargeable whites $\subseteq W \cap \mathrm{below}(b)$ (already in $R([B]W)$). Only $[r]\{p, q\}$ and $[\{v, r\}]\{p\}$ can add temporary chargeable vertices, all lying in $\{p, q, r, v\}$ (at most $4$).

  - *Case 3: $r \in B \setminus \{b\}$.* Then $r$ is internal and strictly above $b$; again $\{p, q\} \cap B = \emptyset$ and at least one of $p, q$ lies in $\mathrm{paths}(B)$. The exact same subcases as Case 2 apply, without needing $[B](W \cup \{r\})$ since $r \in B$ already:
    - *Subcase 3a ($p \in \mathrm{paths}(B), q \notin \mathrm{paths}(B)$):* Define $v = \max(\mathrm{below}(p) \cap B)$ as in Subcase 2a, introduce $[r]\{p, q\}$, and inflate to $[\{v, r\}]\{p\}$. If $p \in W$, inflate $[\{v, r\}]\{p\}$ directly to $[B]W$ (since $\{v, r\} \subseteq B$ and $p \in W$). If $p \notin W$, derive $[B \cup \{p\}]W_p$ ($W_p \subseteq W$) by Lemma 3.2(4), merge $[\{v, r\}]\{p\}$ with $[B \cup \{p\}]W_p$ on $p$ to get $[B]W_p$, and inflate to $[B]W$.
    - *Subcase 3b ($\{p, q\} \subseteq \mathrm{paths}(B) \setminus B$):* Introduce $[r]\{p, q\}$. If $\{p, q\} \subseteq W$, inflate $[r]\{p, q\}$ directly to $[B]W$. If $p \in W, q \notin W$, derive $[B \cup \{q\}]W_q$ ($W_q \subseteq W$) via Lemma 3.2(4), merge with $[r]\{p, q\}$ on $q$ to get $[B](W_q \cup \{p\})$, and inflate to $[B]W$. If $\{p, q\} \cap W = \emptyset$, derive $[B \cup \{p\}]W_p$ and $[B \cup \{q\}]W_q$, merge $[r]\{p, q\}$ on $p$ then $q$ to get $[B](W_p \cup W_q)$, and inflate to $[B]W$.
    - *Extra chargeable vertices in Case 3:* At most $4$ (from $\{p, q, r, v\}$).

  - *Case 4: $r = b = \mathrm{bot}(B)$.* If $r$ is a source, introduce $[r]\emptyset$ and inflate directly to $[B]W$ (at most $1$ extra vertex). If $r$ is internal, $\{p, q\} \subseteq \mathrm{below}^\circ(r) \subseteq \mathrm{lpp}(B)$ and $\{p, q\} \cap B = \emptyset$. Introduce $[r]\{p, q\}$.
    - If $\{p, q\} \subseteq W$: inflate $[r]\{p, q\}$ directly to $[B]W$.
    - If $p \in W, q \notin W$: derive $[B \cup \{q\}]W_q$ ($W_q \subseteq W$) via Lemma 3.2(4), merge with $[r]\{p, q\}$ on $q$ to get $[B](W_q \cup \{p\})$, and inflate to $[B]W$.
    - If $\{p, q\} \cap W = \emptyset$: derive $[B \cup \{p\}]W_p$ and $[B \cup \{q\}]W_q$ ($W_p, W_q \subseteq W$), merge $[r]\{p, q\}$ on $p$ then $q$ to get $[B](W_p \cup W_q)$, and inflate to $[B]W$.
    - *Extra chargeable vertices in Case 4:* At most $3$ (from $\{p, q, r\}$).

  - *Case 5: $r \in \mathrm{below}^\circ(b)$.* Then $r \in \mathrm{lpp}(B) \setminus B$, so Lemma 3.2(3) derives $[B](W \cup \{r\})$ by Inflation from $\mathcal{P}_{t-1}$. If $r$ is a source, introduce $[r]\emptyset$ and merge with $[B](W \cup \{r\})$ on $r$ to get $[B]W$ (at most $1$ extra vertex, $r$). If $r$ is internal, $\{p, q\} \subseteq \mathrm{below}^\circ(r) \subseteq \mathrm{lpp}(B)$ and $\{p, q\} \cap B = \emptyset$:
    - If $\{p, q\} \subseteq W$: introduce $[r]\{p, q\}$ and merge with $[B](W \cup \{r\})$ on $r$ to get $[B]W$.
    - If $p \in W, q \notin W$: derive $[B \cup \{q\}]W_q$ ($W_q \subseteq W$) via Lemma 3.2(4), introduce $[r]\{p, q\}$, merge on $q$ to get $[B \cup \{r\}]((W_q \cup \{p\}) \cap \mathrm{lpp}(B \cup \{r\}))$, and merge $[B](W \cup \{r\})$ with it on $r$ to get $[B]W$ (since $W_q \cup \{p\} \subseteq W \subseteq \mathrm{lpp}(B)$ and $r \notin W$).
    - If $\{p, q\} \cap W = \emptyset$: derive $[B \cup \{p\}]W_p$ and $[B \cup \{q\}]W_q$ ($W_p, W_q \subseteq W$), introduce $[r]\{p, q\}$, and merge on $p$ to get $[B \cup \{r\}]((W_p \cup \{q\}) \cap \mathrm{lpp}(B \cup \{r\}))$. Since $r = \mathrm{bot}(B \cup \{r\})$, we have $q \in \mathrm{below}^\circ(r) \subseteq \mathrm{lpp}(B \cup \{r\})$, so $q$ is retained in the white set and the second merger with $[B \cup \{q\}]W_q$ on $q$ satisfies $B_2 \cap W_1 = \{q\}$, yielding $[B \cup \{r\}]((W_p \cup W_q) \cap \mathrm{lpp}(B \cup \{r\}))$; finally merge $[B](W \cup \{r\})$ with it on $r$ to get $[B]W$ (since $W_p \cup W_q \subseteq W \subseteq \mathrm{lpp}(B)$ and $r \notin W$).
    - *Extra chargeable vertices in Case 5:* At most $3$ (from $\{p, q, r\}$).

  (In every merger above, non-collision of black and white sets holds directly because $B \cap W = \emptyset$, $r \notin S \supseteq W$, $\{p, q\} \cap B = \emptyset$, and $p, q$ are incomparable by layeredness.)

Thus at every intermediate step between $\mathcal{P}_{t-1}$ and $\mathcal{P}_t$, the active chargeable vertex set is contained in $R(\mathcal{P}_{t-1}) \cup R(\mathcal{P}_t)$ plus at most $4$ vertices, giving $\mathrm{cost}(\mathcal{P}) \le \max_{2 \le t \le q}(\mathrm{cost}(\mathcal{P}_{t-1}) + \mathrm{cost}(\mathcal{P}_t)) + 4$. $\blacksquare$

---

## 6. Global Hall–Absorption Cost Bound on $\Pi_h$

This section proves our core new combinatorial bound relating the number of chargeable pebbles $|R(\mathcal{C})|$ to the clause-space size $s = |\mathcal{C}|$.

For every vertex $v = (i, j) \in V(\Pi_h)$, define its **mention zone** $M(v)$ and its **modification zone** $N_{\mathrm{mod}}(v)$ by:
$$M(v) := \{v\} \cup \mathrm{pred}(v),$$
$$N_{\mathrm{mod}}(v) := \big(M(v) \cup \mathrm{succ}(M(v)) \cup \mathrm{pred}(M(v))\big) \;\subseteq\; \big\{(i', j') \in V(\Pi_h) : i - 2 \le i' \le i + 1,\;\; j - 1 \le j' \le j + 2\big\}.$$
Let us check the coordinate containment for every $x \in M(v) \subseteq \{(i, j), (i-1, j), (i-1, j+1)\}$:
- For $x = (i, j)$: $\mathrm{succ}(x) \subseteq \{(i+1, j-1), (i+1, j)\}$ and $\mathrm{pred}(x) \subseteq \{(i-1, j), (i-1, j+1)\}$;
- For $x = (i-1, j)$: $\mathrm{succ}(x) \subseteq \{(i, j-1), (i, j)\}$ and $\mathrm{pred}(x) \subseteq \{(i-2, j), (i-2, j+1)\}$;
- For $x = (i-1, j+1)$: $\mathrm{succ}(x) \subseteq \{(i, j), (i, j+1)\}$ and $\mathrm{pred}(x) \subseteq \{(i-2, j+1), (i-2, j+2)\}$.

All of these lie inside the $4 \times 4$ coordinate box $[i-2, i+1] \times [j-1, j+2]$.

For a clause $C$ and a subset $R^* \subseteq V(\Pi_h)$, define $N_M(C) := \{v \in R^* : C \text{ mentions at least one variable in } \{a_x, b_x : x \in M(v)\}\}$, and for a clause-set $\mathcal{D}$, $N_M(\mathcal{D}) := \bigcup_{C \in \mathcal{D}} N_M(C)$.

**Lemma 4.1 (Disjointness and Separation of Congruence Classes).** *Let $R^* \subseteq V(\Pi_h) \setminus \{z\}$ be a set of vertices all having the same residues $(i \bmod 4,\; j \bmod 4)$. Then:*
1. *For all distinct $v, v' \in R^*$, $N_{\mathrm{mod}}(v) \cap N_{\mathrm{mod}}(v') = \emptyset$.*
2. *Let $r = (i_r, j_r) \in R^*$ and let $[B]W$ be a chain-blob subconfiguration with $r = \mathrm{bot}(B)$ or $r \in W \cap \mathrm{below}(\mathrm{bot}(B))$. Then for every $v = (i_v, j_v) \in R^* \setminus \{r\}$ with $i_v \le i_r$, we have $N_{\mathrm{mod}}(v) \cap B = \emptyset$.*

*Proof.*
1. Since $v = (i, j)$ and $v' = (i', j')$ are distinct and satisfy $i \equiv i' \pmod 4$, $j \equiv j' \pmod 4$, either $|i - i'| \ge 4$ or $|j - j'| \ge 4$. Because $N_{\mathrm{mod}}(v) \subseteq [i-2, i+1] \times [j-1, j+2]$ (a box of width $4$ in both coordinates), the two boxes are disjoint in whichever coordinate differs by at least $4$.
2. Because $r \in \mathrm{below}(\mathrm{bot}(B))$ and $B$ is a chain with bottom vertex $\mathrm{bot}(B)$, every vertex $b \in B$ is reachable from $r$, so $\mathrm{level}(b) \ge i_r$ and $j_r - (\mathrm{level}(b) - i_r) \le j(b) \le j_r$.
   - If $i_v < i_r$, then $i_v \equiv i_r \pmod 4$ implies $i_v \le i_r - 4$; every vertex in $N_{\mathrm{mod}}(v)$ has level at most $i_v + 1 \le i_r - 3 < i_r \le \mathrm{level}(b)$, so $N_{\mathrm{mod}}(v) \cap B = \emptyset$.
   - If $i_v = i_r$, then $v \neq r$ and $j_v \equiv j_r \pmod 4$ imply $|j_v - j_r| \ge 4$. The vertices of $N_{\mathrm{mod}}(v)$ at level $\ge i_r$ lie at level $i_r$ with columns in $\{j_v - 1, j_v, j_v + 1\}$, or at level $i_r + 1$ with columns in $\{j_v - 1, j_v\}$. Meanwhile, any $b \in B$ at level $i_r$ has column $j_r$, and any $b \in B$ at level $i_r + 1$ has column in $\{j_r - 1, j_r\}$. Since $|j_v - j_r| \ge 4$, we have $\{j_v - 1, j_v, j_v + 1\} \cap \{j_r - 1, j_r\} = \emptyset$ (if $j_v \ge j_r + 4$ then $j_v - 1 \ge j_r + 3 > j_r$; if $j_v \le j_r - 4$ then $j_v + 1 \le j_r - 3 < j_r - 1$). Thus $N_{\mathrm{mod}}(v) \cap B = \emptyset$. $\blacksquare$

**Lemma 4.2 (Necessary Mention in $M(r)$).** *Let $\mathcal{D}$ be a clause-set, $B \neq \emptyset$ a chain, $S \subseteq V(\Pi_h) \setminus B$, and assume $\mathcal{D} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B)$.*
1. *If $r \in S$ and $\mathcal{D} \cup \mathrm{blacktruth}(S \setminus \{r\}) \not\models_{\Omega^+} \mathrm{cl}(B)$, then some clause in $\mathcal{D}$ contains $\neg a_r$ (hence mentions $M(r)$).*
2. *If $r = \mathrm{bot}(B)$ and $\mathcal{D} \cup \mathrm{blacktruth}(S) \not\models_{\Omega^+} \mathrm{cl}(B \setminus \{r\})$, then some clause in $\mathcal{D}$ mentions a variable in $\{a_x, b_x : x \in M(r)\}$.*

*Proof.*
1. By assumption, there exists $\varphi \in \Omega^+$ satisfying $\mathcal{D} \cup \mathrm{blacktruth}(S \setminus \{r\})$ and falsifying $\mathrm{cl}(B)$ and $\{a_r, b_r\}$ (so $\varphi(a_r) = \varphi(b_r) = 0$). Define $\varphi'$ identical to $\varphi$ except $\varphi'(a_r) := 1$. Increasing $a_r$ from $0$ to $1$ preserves $\Omega^+$ (every $a$-literal in $\Omega^+$ is positive), preserves $\mathrm{blacktruth}(S \setminus \{r\})$, satisfies $\{a_r, b_r\}$, and still falsifies $\mathrm{cl}(B)$ (since $r \notin B$). Hence $\varphi'$ must falsify some clause $C \in \mathcal{D}$ satisfied by $\varphi$, which therefore contains $\neg a_r$.
2. By assumption, there exists $\varphi \in \Omega^+$ satisfying $\mathcal{D} \cup \mathrm{blacktruth}(S)$ and falsifying $\mathrm{cl}(B \setminus \{r\})$ while satisfying $\{a_r, b_r\}$. Define $\varphi'$ from $\varphi$ by setting $(a_r, b_r) := (0, 0)$ and, for each $u \in \mathrm{pred}(r)$ with $\varphi(a_u, b_u) = (0, 1)$, setting $(a_u, b_u) := (1, 0)$. Check $\varphi'$:
   - *$\varphi' \in \Omega^+$:* For every $p \in \mathrm{succ}(r)$, $E_{r, p}^+ = \{a_r, \neg b_r, a_p\}$ is satisfied because $\varphi'(b_r) = 0$. For every $u \in \mathrm{pred}(r)$ and every $p' \in \mathrm{succ}(u)$ (including $p' = r$), $E_{u, p'}^+ = \{a_u, \neg b_u, a_{p'}\}$ is satisfied because $\varphi'(a_u, b_u) \neq (0, 1)$. For every $u \in \mathrm{pred}(r)$ and $x \in \mathrm{pred}(u)$, $E_{x, u}^+ = \{a_x, \neg b_x, a_u\}$ remains satisfied because $\varphi'(a_u) \ge \varphi(a_u)$ (only $(0, 1) \to (1, 0)$ changed $u$). All other edges are untouched.
   - *$\varphi' \models \mathrm{blacktruth}(S)$:* Since $r \in B$, $r \notin S$; for any $u \in \mathrm{pred}(r) \cap S$, changing $(0, 1) \to (1, 0)$ keeps $a_u \lor b_u = 1$.
   - *$\varphi'$ falsifies $\mathrm{cl}(B)$:* Since $r = \mathrm{bot}(B)$ is the unique bottom vertex of the chain $B$, $\mathrm{pred}(r) \cap B = \emptyset$, so $B \setminus \{r\}$ is untouched and $\varphi'(a_r, b_r) = (0, 0)$.
   Since $\mathcal{D} \cup \mathrm{blacktruth}(S) \models_{\Omega^+} \mathrm{cl}(B)$, $\varphi'$ must falsify some clause $C \in \mathcal{D}$ satisfied by $\varphi$. Since $\varphi'$ differs from $\varphi$ only on variables of $M(r) = \{r\} \cup \mathrm{pred}(r)$, $C$ mentions a variable of $M(r)$. $\blacksquare$

**Theorem 4 (Quadratic Cost Bound for $\mathcal{P}_{\Omega^+}^{\min}$ on $\Pi_h$).** *Let $\mathcal{C}$ be any clause-set entailed by $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$, and let $s := |\mathcal{C}|$. Then*
$$\mathrm{cost}\big(\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})\big) \;=\; |R(\mathcal{C})| \;\le\; 16\,s^2 + 1.$$

*Proof.* If $s = 0$, then $\mathcal{C} = \top$, so $|R(\mathcal{C})| = 0 \le 1$ by Lemma 3.1(1). Assume $s \ge 1$ and suppose for contradiction that $|R(\mathcal{C})| \ge 16 s^2 + 2$. Then $|R(\mathcal{C}) \setminus \{z\}| \ge 16 s^2 + 1$. Partitioning $R(\mathcal{C}) \setminus \{z\}$ into $16$ classes according to $(i \bmod 4,\; j \bmod 4)$, by the pigeonhole principle some class $R^* \subseteq R(\mathcal{C}) \setminus \{z\}$ satisfies
$$|R^*| \;\ge\; s^2 + 1.$$

We construct an increasing sequence of pairs $(\mathcal{C}_1, R_1)$ with $\mathcal{C}_1 \subseteq \mathcal{C}$ and $R_1 \subseteq R^*$ satisfying the invariant:
$$\text{(I1)}\;\; N_M(\mathcal{C}_1) \subseteq R_1, \qquad\qquad \text{(I2)}\;\; |R_1| \le |\mathcal{C}_1| \cdot s.$$
Start with $\mathcal{C}_1 := \emptyset$ and $R_1 := \emptyset$, which trivially satisfy (I1)–(I2). At each iteration, set $\mathcal{C}_2 := \mathcal{C} \setminus \mathcal{C}_1$ and $R_2 := R^* \setminus R_1$. Because $|\mathcal{C}_1| \le s$ and $|R^*| \ge s^2 + 1$, invariant (I2) guarantees
$$|R_2| \;=\; |R^*| - |R_1| \;\ge\; (s^2 + 1) - s^2 \;=\; 1, \qquad \text{so } R_2 \neq \emptyset.$$

Choose $r \in R_2$ of **maximum level** in $R_2$, i.e., $\mathrm{level}(v) \le \mathrm{level}(r)$ for all $v \in R_2$. Since $r \in R^* \subseteq R(\mathcal{C})$, there exists $[B_i]W_i \in \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$ (with minimal witness $S_i \subseteq V(\Pi_h) \setminus B_i$ and $W_i = S_i \cap \mathrm{lpp}(B_i)$) such that either $r = \mathrm{bot}(B_i)$ or $r \in W_i \cap \mathrm{below}(\mathrm{bot}(B_i))$.

**Claim A:** $\mathcal{C}_1 \cup \mathrm{blacktruth}(S_i) \not\models_{\Omega^+} \mathrm{cl}(B_i)$.

*Proof of Claim A.* Suppose for contradiction that $\mathcal{C}_1 \cup \mathrm{blacktruth}(S_i) \models_{\Omega^+} \mathrm{cl}(B_i)$. Choose $S'_i \subseteq S_i$ and $B'_i \subseteq B_i$ simultaneously minimal such that $\mathcal{C}_1 \cup \mathrm{blacktruth}(S'_i) \models_{\Omega^+} \mathrm{cl}(B'_i)$. Since $\mathbf{1}_{\mathrm{all}}$ satisfies $\mathcal{C}_1 \cup \mathrm{blacktruth}(S'_i) \cup \Omega^+$, $B'_i \neq \emptyset$ (and $B'_i$ is a sub-chain of $B_i$).
- If $r = \mathrm{bot}(B_i)$ and $r \in B'_i$, then $r = \mathrm{bot}(B'_i)$, so Lemma 4.2(2) applied to $\mathcal{D} = \mathcal{C}_1$ implies $r \in N_M(\mathcal{C}_1) \subseteq R_1$, contradicting $r \in R_2 = R^* \setminus R_1$. Hence $r \notin B'_i$, so $B'_i \subsetneq B_i$. Because $\mathcal{C}_1 \subseteq \mathcal{C}$ and $S'_i \subseteq S_i$, this yields $\mathcal{C} \cup \mathrm{blacktruth}(S_i) \models_{\Omega^+} \mathrm{cl}(B'_i)$, contradicting Condition 3 of $[B_i]W_i \in \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$.
- If $r \in W_i \cap \mathrm{below}(\mathrm{bot}(B_i)) \subseteq S_i$ and $r \in S'_i$, then Lemma 4.2(1) applied to $\mathcal{D} = \mathcal{C}_1$ implies $r \in N_M(\mathcal{C}_1) \subseteq R_1$, contradicting $r \in R_2$. Hence $r \notin S'_i$, so $S'_i \subsetneq S_i$. Because $\mathcal{C}_1 \subseteq \mathcal{C}$ and $B'_i \subseteq B_i$, this yields $\mathcal{C} \cup \mathrm{blacktruth}(S'_i) \models_{\Omega^+} \mathrm{cl}(B_i)$, contradicting Condition 2 of $[B_i]W_i \in \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$. $\square$

In particular, Claim A implies $\mathcal{C}_1 \neq \mathcal{C}$, so **$\mathcal{C}_2 \neq \emptyset$** at every iteration.

By Claim A, there exists an assignment $\varphi_1 \in \Omega^+$ satisfying $\mathcal{C}_1 \cup \mathrm{blacktruth}(S_i)$ and falsifying $\mathrm{cl}(B_i)$. Among all such assignments, choose $\varphi_1$ to **maximize** the number of vertices $y \in V(\Pi_h) \setminus B_i$ with $\varphi_1(a_y) = 1$. Define
$$Z(\varphi_1) := \big\{ y \in V(\Pi_h) \setminus B_i : \varphi_1(a_y) = 0 \big\}.$$

**Claim B:** $|Z(\varphi_1)| \le |\mathcal{C}_1|$.

*Proof of Claim B.* For each $y \in Z(\varphi_1)$, let $\varphi_1^{(y)}$ be obtained from $\varphi_1$ by changing only $a_y$ from $0$ to $1$. Since every $a$-literal in $\Omega^+$ and $\mathrm{blacktruth}(S_i)$ is positive, $\varphi_1^{(y)} \in \Omega^+$ and $\varphi_1^{(y)} \models \mathrm{blacktruth}(S_i)$; since $y \notin B_i$, $\varphi_1^{(y)}$ still falsifies $\mathrm{cl}(B_i)$. By the maximality of $\varphi_1$, $\varphi_1^{(y)}$ must falsify some clause $D_y \in \mathcal{C}_1$. Because $\varphi_1$ satisfied $D_y$ and $\varphi_1^{(y)}$ changed only $a_y$ from $0$ to $1$, $\neg a_y$ is the **unique** literal of $D_y$ satisfied by $\varphi_1$. A clause $D \in \mathcal{C}_1$ can have at most one unique satisfied literal under $\varphi_1$, so the map $y \mapsto D_y$ is injective from $Z(\varphi_1)$ into $\mathcal{C}_1$. Hence $|Z(\varphi_1)| \le |\mathcal{C}_1|$. $\square$

Now define
$$R_{\mathrm{bad}} := \big\{ v \in R_2 \setminus \{r\} : N_{\mathrm{mod}}(v) \cap Z(\varphi_1) \neq \emptyset \big\}, \qquad R_{\mathrm{good}} := R_2 \setminus \big(\{r\} \cup R_{\mathrm{bad}}\big).$$
By Lemma 4.1(1), the sets $N_{\mathrm{mod}}(v)$ ($v \in R^*$) are pairwise disjoint, so each element of $Z(\varphi_1)$ lies in at most one $N_{\mathrm{mod}}(v)$. Combined with Claim B, this gives
$$|R_{\mathrm{bad}}| \;\le\; |Z(\varphi_1)| \;\le\; |\mathcal{C}_1|.$$

Consider the bipartite graph $H = (\mathcal{C}_2, R_{\mathrm{good}})$ with edge $(C, v)$ iff $v \in N_M(C)$. Apply Hall's Marriage Theorem to $H$:

- **Branch 1 (a matching $M : \mathcal{C}_2 \hookrightarrow R_{\mathrm{good}}$ exists):**
  For each $C \in \mathcal{C}_2$, let $v_C := M(C) \in R_{\mathrm{good}}$. By definition of $H$, $C$ contains at least one literal $\ell_C$ on a variable of some vertex $x_C \in M(v_C)$. Notice that:
  - By Lemma 4.1(2) (since $v_C \in R_2 \setminus \{r\}$ has $\mathrm{level}(v_C) \le \mathrm{level}(r)$), $N_{\mathrm{mod}}(v_C) \cap B_i = \emptyset$.
  - Since $v_C \notin R_{\mathrm{bad}}$, $N_{\mathrm{mod}}(v_C) \cap Z(\varphi_1) = \emptyset$. Together with $N_{\mathrm{mod}}(v_C) \cap B_i = \emptyset$, this implies **$\varphi_1(a_y) = 1$ for every $y \in N_{\mathrm{mod}}(v_C)$**.

  Define a total assignment $\varphi_2$ from $\varphi_1$ by modifying **only** the variables $(a_{x_C}, b_{x_C})$ for each $C \in \mathcal{C}_2$ as follows:
  - if $\ell_C = +a_{x_C}$: leave $(a_{x_C}, b_{x_C})$ unchanged (already $\varphi_1(a_{x_C}) = 1$);
  - if $\ell_C = +b_{x_C}$: set $(a_{x_C}, b_{x_C}) := (1, 1)$;
  - if $\ell_C = \neg b_{x_C}$: set $(a_{x_C}, b_{x_C}) := (1, 0)$;
  - if $\ell_C = \neg a_{x_C}$: set $(a_{x_C}, b_{x_C}) := (0, 1)$.

  Since $M$ is injective and the zones $N_{\mathrm{mod}}(v_C)$ are pairwise disjoint (Lemma 4.1(1)), the vertices $x_C \in M(v_C) \subseteq N_{\mathrm{mod}}(v_C)$ are pairwise distinct and the definition of $\varphi_2$ is unambiguous. Check all four properties of $\varphi_2$:
  1. *$\varphi_2 \in \Omega^+$:* Let $(u \to w) \in E(\Pi_h)$ be any edge and consider $E_{u, w}^+ = \{a_u, \neg b_u, a_w\}$. Note that $u$ and $w$ cannot *both* be modified: if $u = x_C \in M(v_C)$, then $w \in \mathrm{succ}(u) \subseteq N_{\mathrm{mod}}(v_C)$, so $w$ cannot belong to $M(v_{C'}) \subseteq N_{\mathrm{mod}}(v_{C'})$ for any $C' \neq C$ (as $N_{\mathrm{mod}}(v_C) \cap N_{\mathrm{mod}}(v_{C'}) = \emptyset$), and $w \neq x_C = u$.
     - If neither $u$ nor $w$ is modified, $\varphi_2$ agrees with $\varphi_1 \in \Omega^+$ on $\{u, w\}$.
     - If $u = x_C$ is modified, then $w \in \mathrm{succ}(u) \subseteq N_{\mathrm{mod}}(v_C)$ is unmodified, so $\varphi_2(a_w) = \varphi_1(a_w) = 1$, satisfying $E_{u, w}^+$.
     - If $w = x_C$ is modified, then $u \in \mathrm{pred}(w) \subseteq N_{\mathrm{mod}}(v_C)$ is unmodified, so $\varphi_2(a_u) = \varphi_1(a_u) = 1$, satisfying $E_{u, w}^+$.
  2. *$\varphi_2 \models \mathrm{blacktruth}(S_i)$:* Every modified vertex $x_C$ receives $(a_{x_C}, b_{x_C}) \in \{(1, 1), (1, 0), (0, 1)\}$, satisfying $\{a_{x_C}, b_{x_C}\}$; every unmodified vertex agrees with $\varphi_1 \models \mathrm{blacktruth}(S_i)$.
  3. *$\varphi_2$ falsifies $\mathrm{cl}(B_i)$:* Every modified vertex $x_C$ lies in $N_{\mathrm{mod}}(v_C)$, which is disjoint from $B_i$, so $\varphi_2$ agrees with $\varphi_1$ on $B_i$.
  4. *$\varphi_2 \models \mathcal{C} = \mathcal{C}_1 \cup \mathcal{C}_2$:* Every modified vertex $x_C \in M(v_C)$ has $v_C \in R_{\mathrm{good}} \subseteq R_2 = R^* \setminus R_1 \subseteq R^* \setminus N_M(\mathcal{C}_1)$, so no clause in $\mathcal{C}_1$ mentions $x_C$; thus $\varphi_2 \models \mathcal{C}_1$. Each $C \in \mathcal{C}_2$ is satisfied by its literal $\ell_C$ on $x_C$.

  Therefore $\varphi_2 \in \Omega^+$ satisfies $\mathcal{C} \cup \mathrm{blacktruth}(S_i)$ and falsifies $\mathrm{cl}(B_i)$, contradicting $[B_i]W_i \in \mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$!

- **Branch 2 (no matching exists in $H$):**
  By Hall's Marriage Theorem, there exists a nonempty subset $\mathcal{C}' \subseteq \mathcal{C}_2$ such that $|N_M(\mathcal{C}') \cap R_{\mathrm{good}}| \le |\mathcal{C}'| - 1$. Since $R_2 = R_{\mathrm{good}} \cup \{r\} \cup R_{\mathrm{bad}}$ and $\mathcal{C}_1, \mathcal{C}'$ are disjoint subsets of $\mathcal{C}$, we obtain
  $$|N_M(\mathcal{C}') \cap R_2| \;\le\; |N_M(\mathcal{C}') \cap R_{\mathrm{good}}| + 1 + |R_{\mathrm{bad}}| \;\le\; (|\mathcal{C}'| - 1) + 1 + |\mathcal{C}_1| \;=\; |\mathcal{C}'| + |\mathcal{C}_1| \;\le\; |\mathcal{C}| \;=\; s.$$
  Update $\mathcal{C}_1^{\mathrm{new}} := \mathcal{C}_1 \cup \mathcal{C}'$ and $R_1^{\mathrm{new}} := R_1 \cup (N_M(\mathcal{C}') \cap R_2)$. Check invariants (I1)–(I2):
  - $N_M(\mathcal{C}_1^{\mathrm{new}}) = N_M(\mathcal{C}_1) \cup N_M(\mathcal{C}') \subseteq R_1 \cup (N_M(\mathcal{C}') \cap R_2) = R_1^{\mathrm{new}}$;
  - since $|\mathcal{C}'| \ge 1$, $|\mathcal{C}_1^{\mathrm{new}}| = |\mathcal{C}_1| + |\mathcal{C}'| \ge |\mathcal{C}_1| + 1$, so
    $$|R_1^{\mathrm{new}}| \;\le\; |R_1| + s \;\le\; |\mathcal{C}_1| \cdot s + s \;\le\; |\mathcal{C}_1^{\mathrm{new}}| \cdot s.$$

Because $|\mathcal{C}_1|$ strictly increases by at least $1$ in every Branch 2 iteration and is bounded above by $s$, Branch 2 can occur at most $s$ times; yet Claim A guarantees $\mathcal{C}_2 \neq \emptyset$ (so $|\mathcal{C}_1| \le s - 1$) at every iteration. Hence Branch 1 must occur, yielding a contradiction. Thus $|R(\mathcal{C})| \le 16 s^2 + 1$. $\blacksquare$

---

## 7. Proof of the Main Theorem

Let $h \ge 1$ and set $s := \mathrm{semspace}(F_{\mathrm{sub}}(\Pi_h))$.
1. By Theorem 1, $F_{\mathrm{sub}}(\Pi_h) \in \mathrm{USAT}$ and $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$.
2. By Theorem 2, there is a semantic $s$-sequence $\widetilde{\mathcal{C}}_1 = \top, \dots, \widetilde{\mathcal{C}}_q$ for $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$ with $\widetilde{\mathcal{C}}_q \models \{a_z, b_z\}$.
3. By Theorem 3 and Theorem 4, there exists a complete chain-blob pebbling $\mathcal{P}$ of $\Pi_h$ satisfying
   $$\mathrm{multipebbling\text{-}price}(\Pi_h) \;\le\; \mathrm{cost}(\mathcal{P}) \;\le\; \max_{2 \le t \le q}\Big(\mathrm{cost}(\mathcal{P}_{t-1}) + \mathrm{cost}(\mathcal{P}_t)\Big) + 4 \;\le\; 2(16 s^2 + 1) + 4 \;=\; 32 s^2 + 6.$$
4. By Nordström and Håstad (`arXiv:0803.0661v1` §9 `th:pyramids-are-spreading-graphs` and §10 `th:lower-bound-mpebbling-assuming-GKP`, `obs:blob-pebbling-potential-of-spreading-graph`, `th:pyramids-possess-GKP`; preliminary *STOC 2008*, pp. 701–710; cf. *Theory of Computing* 9(14):471–557, 2013, fn. 5 p. 527 for the journal version using general blobs), every pyramid graph $\Pi_h$ is a layered spreading pebbling DAG possessing the Generalized Klawe Property with parameter $C_K = 13$ and final potential $\mathrm{pot}(\{[z]\emptyset\}) = h + 2$, whence every complete chain-blob pebbling of $\Pi_h$ satisfies
   $$\mathrm{multipebbling\text{-}price}(\Pi_h) \;\ge\; \frac{h + 2}{2 C_K + 1} \;=\; \frac{h + 2}{27}.$$
   *(Self-contained patch of a source-introduction proof typo in `arXiv:0803.0661v1` `multipebblinglayereddags.tex` L1021–1056 and ToC 2013 p. 531 eqs. (8.5)–(8.6):)* in the induction step for source introduction $\mathcal{P}_{t+1} = \mathcal{P}_t \cup \{[v]\emptyset\}$ ($\mathrm{level}(v) = 0$) with $c := \mathrm{cost}(\mathcal{P}_{t+1}) \ge 1$, the source paper bounds $m_0(U_{t+1}) = 2|U_{t+1}| \le 2(C_K c + 1) \le 2(C_K + 1)c = 28c$ and then writes $(2C_K + 1)c = 27c$ on the next line. The bound $27c$ holds directly without loss: for $c \ge 2$, $2(C_K c + 1) = 2C_K c + 2 \le (2C_K + 1)c = 27c$; for $c = 1$, $|R(\mathcal{P}_{t+1})| = 1$ with $[v]\emptyset \in \mathcal{P}_{t+1}$ forces $B_{\mathrm{chg}}(\mathcal{P}_{t+1}) = \{v\}$ and $W_{\mathrm{chg}}(\mathcal{P}_{t+1}) = \emptyset$, so every subconfiguration $[B]W \in \mathcal{P}_{t+1}$ has $\mathrm{bot}(B) = v$, whence $U_{t+1} := \{v\}$ blocks $\mathcal{P}_{t+1}$ with partial measures $m_0(\{v\}) = 2$ and $m_j(\{v\}) = 0$ for $j > 0$, giving $\mathrm{pot}(\mathcal{P}_{t+1}) \le 2 \le 27 = (2C_K + 1)\cdot 1$.
5. Combining Steps 3 and 4 gives
   $$\frac{h + 2}{27} \;\le\; 32 s^2 + 6 \quad\Longrightarrow\quad 864\,s^2 \;\ge\; h - 160 \quad\Longrightarrow\quad \mathrm{semspace}\big(F_{\mathrm{sub}}(\Pi_h)\big) \;\ge\; \sqrt{\frac{h - 160}{864}} \qquad (\forall\, h \ge 161).$$

For every $k \in \mathbb{N}$, setting $h := 864 k^2 + 160$ yields $F_{\mathrm{sub}}(\Pi_h) \in \mathrm{USAT}$ with $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$ and $\mathrm{semspace}(F_{\mathrm{sub}}(\Pi_h)) \ge k$. This unconditionally settles Beyersdorff–Kullmann Question 6.7 (`que:whd2ss`) in the affirmative. $\blacksquare$

---

## 8. Computational Verification Scope

The companion script `verify.py` (exact integer arithmetic, zero floating-point operations) independently verifies:
1. **Theorem 1 ($\mathrm{whd} = 2$, exact):** Explicit construction of $F_{\mathrm{sub}}(\Pi_h)$ for $h = 1, \dots, 8$, direct checking of every resolution step in the bottom-up $2$-resolution refutation ($\min(|C_1|, |C_2|) \le 2$ and final $\bot$), and direct checking that $\varphi_0 * F_{\mathrm{sub}}(\Pi_h)$ contains zero clauses of length $\le 1$ (confirming $\mathrm{whd}(F_{\mathrm{sub}}(\Pi_h)) = 2$).
2. **Theorem 2 & Lemma 3.1:** Exhaustive truth-table verification of $M_r \equiv_{\Omega^+} ((a_u \lor b_u) \land (a_w \lor b_w) \implies (a_r \lor b_r))$ on all $2^6 = 64$ assignments to $(a_u, b_u, a_w, b_w, a_r, b_r)$, verification of $\psi_B^{\mathrm{clean}} \in \Omega^+$ for all $2^6 = 64$ subsets $B \subseteq V(\Pi_2)$, and verification of sink-weakening entailment preservation on $\Pi_1$ and $\Pi_2$.
3. **Lemma 4.1 (Coordinate Disjointness & Separation):** Exhaustive verification on $\Pi_h$ for $h = 1, \dots, 12$ that for every residue class $(r_i, r_j) \in \{0,1,2,3\}^2$: (a) $N_{\mathrm{mod}}(v) \cap N_{\mathrm{mod}}(v') = \emptyset$ for all distinct $v, v'$ in the class, (b) $M(v) \cup \mathrm{succ}(M(v)) \cup \mathrm{pred}(M(v)) \subseteq [i-2, i+1] \times [j-1, j+2]$, and (c) $N_{\mathrm{mod}}(v) \cap B = \emptyset$ whenever $\mathrm{level}(v) \le \mathrm{level}(r)$, $v \neq r$, and $B \subseteq \mathrm{above}(r)$.
4. **Lemma 4.2 & Theorem 4 (Exact $\mathcal{P}_{\Omega^+}^{\min}$ and Hall–Absorption Test):** Exact SAT/truth-table computation of $\mathcal{P}_{\Omega^+}^{\min}(\mathcal{C})$ and $R(\mathcal{C})$ on $\Pi_1$ ($6$ vars) and $\Pi_2$ ($12$ vars) across deterministic suites of clause-sets entailed by $F_{\mathrm{sub}}^{\mathrm{core}}(\Pi_h)$, directly verifying Lemma 4.2, Claim A, Claim B ($|Z(\varphi_1)| \le |\mathcal{C}_1|$), and $|R(\mathcal{C})| \le 16|\mathcal{C}|^2 + 1$.
5. **Final Arithmetic Bound:** Exact integer check that $h = 864 k^2 + 160 \implies 27(32(k-1)^2 + 6) < h + 2$ for $k = 1, \dots, 50$.
