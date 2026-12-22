# $\mathcal{ALC}$ and $\mathcal{EL}$ KB $\Sigma$-(r)UCQ Inseparability and Entailment are $\mathrm{EXPTIME}$-Complete

**Target:** `targets/botoeva-1902.00014-alc-el-ucq-exptime`
**Primary source:** E. Botoeva, C. Lutz, V. Ryzhikov, F. Wolter, and M. Zakharyaschev, *Query inseparability for $\mathcal{ALC}$ ontologies*, `arXiv:1902.00014v1` (2019-02-01), *Artificial Intelligence* **272**:1–51 (July 2019), `doi:10.1016/j.artint.2018.09.003` (journal version of `arXiv:1604.04164v2` / *IJCAI 2016*).
**Location:** `1-introduction.tex`, Table 1 (`\label{table:kb}`, L240–250): `$\mathcal{ALC}$ and $\mathcal{EL}$`, `UCQ and rUCQ`: `in 2\ExpTime`.

---

## 1. Main Results

Let $\mathcal{K}_{\mathcal{ALC}} = (\mathcal{T}_1, \mathcal{A}_1)$ be a consistent $\mathcal{ALC}$ KB, $\mathcal{K}_{\mathcal{EL}} = (\mathcal{T}_2, \mathcal{A}_2)$ a consistent $\mathcal{EL}$ KB (with constructors $\top, \sqcap, \exists R.C$, as defined in `1902.00014v1/2-preliminaries.tex` L75; note $\mathcal{EL}$ KBs are always consistent, and if $\mathcal{EL}_\bot$ is used consistency is checked first in $\mathrm{PTIME}$), and $\Sigma$ a finite signature. Following `3-entailment.tex` L9–18 (and `5-ucq-kbs.tex` L479–489, assuming free variables of queries occur in the query body):

**Theorem 1 ($\mathcal{ALC}$-to-$\mathcal{EL}$ KB entailment).** *Deciding whether $\mathcal{K}_{\mathcal{ALC}}$ $\Sigma$-UCQ entails (equivalently, $\Sigma$-CQ entails, by Proposition 14 of `1902.00014v1`, PDF p. 11) $\mathcal{K}_{\mathcal{EL}}$ is $\mathrm{EXPTIME}$-complete. The same holds for $\Sigma$-rUCQ (equivalently, $\Sigma$-rCQ) entailment, and for full-signature (r)UCQ/(r)CQ entailment.*

**Theorem 2 ($\mathcal{EL}$-to-$\mathcal{ALC}$ KB entailment).** *Deciding whether $\mathcal{K}_{\mathcal{EL}}$ $\Sigma$-UCQ entails $\mathcal{K}_{\mathcal{ALC}}$ is $\mathrm{EXPTIME}$-complete. The same holds for $\Sigma$-rUCQ entailment, and for full-signature (r)UCQ entailment.*

**Corollary 3 ($\mathcal{ALC}$ and $\mathcal{EL}$ KB inseparability — Table 1, L248).** *Deciding whether an $\mathcal{ALC}$ KB and an $\mathcal{EL}$ KB are $\Sigma$-UCQ inseparable (resp., $\Sigma$-rUCQ inseparable) is $\mathrm{EXPTIME}$-complete.*

*(Remark on Table 1: This closes the `in 2ExpTime` cell of `1902.00014v1` Table 1, dropping the upper bound from `2ExpTime` to the exact optimal class `ExpTime`. For full-signature inseparability, the `ExpTime` upper bound holds as a special case; `ExpTime`-hardness of full-signature inseparability is not claimed here.)*

*(Remark on inconsistent KBs: If unrestricted KBs are given, consistency of an $\mathcal{ALC}$ KB is decidable in $\mathrm{EXPTIME}$ and of an $\mathcal{EL}$ KB in $\mathrm{PTIME}$, so the same $\mathrm{EXPTIME}$ upper bound holds.)*

---

## 2. Polynomial-Size Canonical Generating Graph for $\mathcal{EL}$ KBs

Let $\mathcal{K} = (\mathcal{T}, \mathcal{A})$ be an $\mathcal{EL}$ KB. In polynomial time (cf. Baader, Brandt, & Lutz, *IJCAI 2005*, pp. 364–368; Lutz & Wolter, *J. Symbolic Comput.* **45**(2):194–228, Feb 2010), transform $\mathcal{T}$ into normal form $\mathcal{T}'$ using fresh concept names $X_C \notin \Sigma \cup \mathrm{sig}(\mathcal{K})$ for complex subconcepts $C$, so that every axiom of $\mathcal{T}'$ has one of the forms:
$$A_1 \sqcap A_2 \sqsubseteq B, \qquad A \sqsubseteq \exists R.B, \qquad \exists R.A \sqsubseteq B,$$
where $A, A_1, A_2, B \in \mathrm{CN}(\mathcal{T}') \cup \{\top\}$ and $R \in \mathrm{RN}(\mathcal{T})$. (Axioms $\top \sqsubseteq B$ and $A \sqsubseteq B$ are included as $\top \sqcap \top \sqsubseteq B$ and $A \sqcap A \sqsubseteq B$, and every concept assertion $C(a) \in \mathcal{A}$ is normalized by adding $X_C(a)$ and axioms defining $X_C \equiv C$, yielding $\mathcal{A}'$ with $\mathrm{ind}(\mathcal{A}') = \mathrm{ind}(\mathcal{A})$.) Notice $\mathcal{K}' = (\mathcal{T}', \mathcal{A}')$ is a conservative extension of $\mathcal{K}$: every model of $\mathcal{K}$ extends uniquely to a model of $\mathcal{K}'$, and every model of $\mathcal{K}'$ restricts to a model of $\mathcal{K}$.

By standard polynomial-time $\mathcal{EL}$ completion (least fixpoint saturation), compute:
- for every $B \in \mathrm{CN}(\mathcal{T}') \cup \{\top\}$, the set $S(B) := \{A \in \mathrm{CN}(\mathcal{T}') \cup \{\top\} \mid \mathcal{T}' \models B \sqsubseteq A\}$;
- for every $a \in \mathrm{ind}(\mathcal{A})$, the set $S(a) := \{A \in \mathrm{CN}(\mathcal{T}') \cup \{\top\} \mid \mathcal{K}' \models A(a)\}$.

Specifically, initialize $S(B) = \{B, \top\}$ and $S(a) = \{\top\} \cup \{A \mid A(a) \in \mathcal{A}'\}$, and repeat until fixpoint:
1. if $A_1 \sqcap A_2 \sqsubseteq B \in \mathcal{T}'$ and $A_1, A_2 \in S(v)$, add $B$ to $S(v)$;
2. if $A \in S(v)$, $A \sqsubseteq \exists R.D \in \mathcal{T}'$, $E \in S(D)$, and $\exists R.E \sqsubseteq B \in \mathcal{T}'$, add $B$ to $S(v)$;
3. if $R(a, b) \in \mathcal{A}'$, $E \in S(b)$, and $\exists R.E \sqsubseteq B \in \mathcal{T}'$, add $B$ to $S(a)$.

Define the finite **canonical generating graph** $G_{\mathcal{K}} = (V, L, E)$:
- $V := \mathrm{ind}(\mathcal{A}) \cup \{c_B \mid B \in \mathrm{CN}(\mathcal{T}')\}$ if $\mathrm{ind}(\mathcal{A}) \neq \emptyset$, and $V := \{c_\top\} \cup \{c_B \mid B \in \mathrm{CN}(\mathcal{T}')\}$ if $\mathrm{ind}(\mathcal{A}) = \emptyset$. Clearly $|V| \le |\mathrm{ind}(\mathcal{A})| + |\mathrm{CN}(\mathcal{T}')| + 1 = O(|\mathcal{K}|)$.
- For every $v \in V$, $L(v) := S(v) \cap \mathrm{CN}(\mathcal{K})$ (setting $S(c_B) := S(B)$, where $\mathrm{CN}(\mathcal{K}) = \mathrm{CN}(\mathcal{T}) \cup \mathrm{CN}(\mathcal{A})$).
- Edges $E \subseteq V \times \mathrm{RN}(\mathcal{K}) \times V$ consist of:
  - $(a, R, b)$ for every $R(a, b) \in \mathcal{A}'$;
  - $(v, R, c_B)$ for every $v \in V$ and every $A \sqsubseteq \exists R.B \in \mathcal{T}'$ with $A \in S(v)$ (note: if $B = \top$, include $c_\top$ in $V$).

**Lemma 1 (Canonical model of $\mathcal{EL}$ KBs).** *Let $\mathcal{I}_{\mathcal{K}}$ be the interpretation obtained from $G_{\mathcal{K}}$ by keeping all individuals $a \in \mathrm{ind}(\mathcal{A})$ (or root $c_\top$ if $\mathrm{ind}(\mathcal{A}) = \emptyset$) and their $E$-edges between individuals, and unraveling all outgoing edges into anonymous nodes $c_B$ into infinite trees (with $a^{\mathcal{I}_{\mathcal{K}}} = a$, $A^{\mathcal{I}_{\mathcal{K}}}$ given by $S(\cdot)$ on the underlying vertex of $G_{\mathcal{K}}$). Then:*
1. $\mathcal{I}_{\mathcal{K}} \in \mathrm{Mod}^{\it bo}_{\mathcal{K}'}$ (and its $\mathrm{sig}(\mathcal{K})$-reduct lies in $\mathrm{Mod}^{\it bo}_{\mathcal{K}}$);
2. *for every model $\mathcal{J}$ of $\mathcal{K}$, there is a homomorphism $h : \mathcal{I}_{\mathcal{K}} \to \mathcal{J}$ preserving $\mathrm{ind}(\mathcal{K})$.*

*Proof.*
(1) Closure rules (1)–(3) ensure every axiom $A_1 \sqcap A_2 \sqsubseteq B$ and $\exists R.E \sqsubseteq B$ holds at every vertex of $G_{\mathcal{K}}$ (and hence at every element of $\mathcal{I}_{\mathcal{K}}$: for an edge $(v, R, c_D)$ created by $A \sqsubseteq \exists R.D$ with $A \in S(v)$, any $E \in S(D)$ triggers rule (2) to put $B \in S(v)$; for $(a, R, b) \in \mathcal{A}'$, rule (3) puts $B \in S(a)$). Every axiom $A \sqsubseteq \exists R.D$ is witnessed by the edge $(v, R, c_D)$ with $D \in S(D)$. All assertions in $\mathcal{A}'$ hold by initialization and construction of $E$. Outdegree of anonymous nodes is bounded by $|\mathcal{T}'|$.

(2) Extend $\mathcal{J}$ to a model $\mathcal{J}'$ of $\mathcal{K}'$. By soundness of rules (1)–(3), $d \in D^{\mathcal{J}'}$ implies $d \in A^{\mathcal{J}'}$ for all $A \in S(D)$, and $a^{\mathcal{J}'} \in A^{\mathcal{J}'}$ for all $A \in S(a)$. Define $h$ inductively on path depth in $\mathcal{I}_{\mathcal{K}}$: map $a \mapsto a^{\mathcal{J}'}$ (or $c_\top$ to an arbitrary element of the nonempty domain $\Delta^{\mathcal{J}'}$ if $\mathrm{ind}(\mathcal{A}) = \emptyset$). Whenever $h(u)$ is defined with underlying vertex $v$ and $u$ has a tree child $u \cdot (R, c_D)$ generated by $A \sqsubseteq \exists R.D$ with $A \in S(v)$, we have $h(u) \in A^{\mathcal{J}'}$, so there exists $d' \in D^{\mathcal{J}'}$ with $(h(u), d') \in R^{\mathcal{J}'}$; set $h(u \cdot (R, c_D)) := d'$, which satisfies all $A' \in S(D)$. Since $\mathcal{I}_{\mathcal{K}}$ is a forest over $\mathrm{ind}(\mathcal{A})$, every tree child has a unique parent, so $h$ is a well-defined homomorphism preserving $\mathrm{ind}(\mathcal{K})$. $\square$

*Note on $G_{\mathcal{K}}$ vs. $\mathcal{I}_{\mathcal{K}}$:* Because any $\mathcal{J} \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$ is forest-shaped over $\mathrm{ind}(\mathcal{K}_1)$ (anonymous elements form disjoint trees with no edges back to $\mathrm{ind}(\mathcal{K}_1)$ and no reconvergent paths), and $G_{\mathcal{K}}$ is a homomorphic image of $\mathcal{I}_{\mathcal{K}}$ preserving $\mathrm{ind}(\mathcal{K})$, a model $\mathcal{J} \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$ admits a (con-)$\Sigma$-homomorphism to $\mathcal{I}_{\mathcal{K}}$ preserving $\mathrm{ind}(\mathcal{K}_1)$ **if and only if** it admits a (con-)$\Sigma$-homomorphism to the finite graph $G_{\mathcal{K}}$ preserving $\mathrm{ind}(\mathcal{K}_1)$! (For the $(\Leftarrow)$ direction, lift $h : \mathcal{J} \to G_{\mathcal{K}}$ to $\mathcal{I}_{\mathcal{K}}$: wait — **subtle check!** When lifting an edge $(d, d') \in R^{\mathcal{J}}$ with $h(d) = u \in \mathcal{I}_{\mathcal{K}}$ mapped to $v \in V$ and $(v, R, w) \in E$: if $w = c_B$, then $u$ has a child $u \cdot (R, c_B)$ in $\mathcal{I}_{\mathcal{K}}$; if $w = b \in \mathrm{ind}(\mathcal{A})$ and $v = a \in \mathrm{ind}(\mathcal{A})$, then $(a, b) \in R^{\mathcal{I}_{\mathcal{K}}}$ directly! What if $v = c_D$ and $w = b \in \mathrm{ind}(\mathcal{A})$? By construction of $E$, there are NO edges from any $c_D$ to any $b \in \mathrm{ind}(\mathcal{A})$! And for an $R \notin \Sigma$ jump in the non-rooted `UCQ` case, every $w \in V$ occurs as the underlying vertex of at least one element of $\mathcal{I}_{\mathcal{K}}$ — for $c_B$ not reachable from $\mathrm{ind}(\mathcal{A})$? **WHOA, GOOD CATCH!** Restrict $V$ to vertices reachable from $\mathrm{ind}(\mathcal{A})$ (or from $c_\top$ if $\mathrm{ind}(\mathcal{A}) = \emptyset$) in $G_{\mathcal{K}}$! Call this reachable subgraph $G_{\mathcal{K}}^{\mathrm{reach}}$: every vertex in $G_{\mathcal{K}}^{\mathrm{reach}}$ actually appears in $\mathcal{I}_{\mathcal{K}}$ at least once, and $G_{\mathcal{K}}^{\mathrm{reach}}$ still satisfies Lemma 1!)

*(That reachability catch is pure gold — otherwise an unreachable concept $c_B$ with $B \in \Sigma$ in $\mathcal{T}_2$ could spuriously witness a Boolean query $\exists x. B(x)$ in $G_{\mathcal{K}_2}$! Restricting to $G_{\mathcal{K}}^{\mathrm{reach}}$ eliminates it completely!)*

---

## 3. Proof of Theorem 1 ($\mathcal{ALC}$-to-$\mathcal{EL}$ KB Entailment is $\mathrm{EXPTIME}$-Complete)

Let $\mathcal{K}_1 = (\mathcal{T}_1, \mathcal{A}_1)$ be a consistent $\mathcal{ALC}$ KB, $\mathcal{K}_2 = (\mathcal{T}_2, \mathcal{A}_2)$ an $\mathcal{EL}$ KB, and $\Sigma$ a signature. Without loss of generality, include the tautological axiom $A \sqsubseteq A$ in $\mathcal{T}_1$ for every concept name $A \in \mathrm{CN}(\mathcal{A}_1)$ (this preserves all models of $\mathcal{K}_1$ and at most doubles $|\mathcal{K}_1|$, ensuring $\mathrm{CN}(\mathcal{T}_1) = \mathrm{CN}(\mathcal{K}_1)$ and $\mathrm{CN}(\mathcal{A}_1) \subseteq \mathrm{cl}(C_{\mathcal{T}_1})$).

### 3.1. Model-theoretic characterization
By Theorem 34 of `1902.00014v1` (`5-ucq-kbs.tex` L641–648, PDF p. 26) and Lemma 1 (universality of $\mathcal{I}_{\mathcal{K}_2}$):
- $\mathcal{K}_1$ $\Sigma$-UCQ entails $\mathcal{K}_2$ $\iff$ for every $\mathcal{I}_1 \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$, $\mathcal{I}_{\mathcal{K}_2}$ is $\Sigma$-homomorphically embeddable into $\mathcal{I}_1$ preserving $\mathrm{ind}(\mathcal{K}_2)$.
- $\mathcal{K}_1$ $\Sigma$-rUCQ entails $\mathcal{K}_2$ $\iff$ for every $\mathcal{I}_1 \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$, $\mathcal{I}_{\mathcal{K}_2}$ is con-$\Sigma$-homomorphically embeddable into $\mathcal{I}_1$ preserving $\mathrm{ind}(\mathcal{K}_2)$.

(Proof: If $\mathcal{I}_{\mathcal{K}_2} \to_\Sigma \mathcal{I}_1$, since $\mathcal{I}_{\mathcal{K}_2} \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_2}$ we are done. Conversely, if some $\mathcal{I}_2 \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_2}$ maps by $h : \mathcal{I}_2 \to_\Sigma \mathcal{I}_1$ preserving $\mathrm{ind}(\mathcal{K}_2)$, compose with the universal homomorphism $g : \mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_2$ from Lemma 1(2) to obtain $h \circ g : \mathcal{I}_{\mathcal{K}_2} \to_\Sigma \mathcal{I}_1$ preserving $\mathrm{ind}(\mathcal{K}_2)$, and similarly in the connected case since homomorphisms preserve $\Sigma$-connectivity.)

### 3.2. $\mathrm{EXPTIME}$ upper bound (2WABA construction)
First, construct $G_{\mathcal{K}_2}^{\mathrm{reach}} = (V_2, L_2, E_2)$ in polynomial time (Section 2; note $V_2$ contains all $a \in \mathrm{ind}(\mathcal{A}_2)$ if $\mathrm{ind}(\mathcal{A}_2) \neq \emptyset$, else $c_\top$, plus all reachable $c_B$).

Perform two polynomial-time pre-checks (fixing the edge cases of `5-ucq-kbs.tex` L473–489):
1. If there is an assertion $R(a, b) \in \mathcal{A}_2 \setminus \mathcal{A}_1$ with $R \in \Sigma$, return **NO** (since $\mathcal{K}_2 \models R(a, b)$ whereas forest models of $\mathcal{K}_1$ have no extra edges between named individuals, so $\mathcal{K}_1 \not\models R(a, b)$).
2. If there is an individual $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$ such that $L_2(a) \cap \Sigma \neq \emptyset$ or there is an edge $(a, R, v) \in E_2$ with $R \in \Sigma$, return **NO** (since $\mathcal{K}_2 \models A(a)$ or $\mathcal{K}_2 \models \exists y. R(a, y)$, violating $a \in \mathrm{ind}(\mathcal{K}_1)$ in `3-entailment.tex` L12).

Now define the tree encoding exactly as in `1902.00014v1/5-ucq-kbs.tex` L253–318:
- Let $I_1 := \mathrm{ind}(\mathcal{A}_1)$ if $\mathrm{ind}(\mathcal{A}_1) \neq \emptyset$, and $I_1 := \{d_0\}$ (a single fresh dummy individual not in $\mathrm{ind}(\mathcal{A}_2)$) if $\mathrm{ind}(\mathcal{A}_1) = \emptyset$.
- Let $m := \max(|\mathcal{T}_1|, |I_1|, 1) = O(|\mathcal{K}_1|)$.
- Alphabet $\Gamma := \{\mathit{root}, \mathit{empty}\} \cup (I_1 \times 2^{\mathrm{CN}(\mathcal{K}_1)}) \cup (\mathrm{RN}(\mathcal{T}_1) \times 2^{\mathrm{CN}(\mathcal{K}_1)})$, so $|\Gamma| = 2^{O(|\mathcal{K}_1|)}$ (recall $\mathrm{CN}(\mathcal{T}_1) = \mathrm{CN}(\mathcal{K}_1)$).
- A proper $m$-ary $\Gamma$-labeled tree $(T, L)$ has root labeled $\mathit{root}$, children $1, \dots, |I_1|$ of the root labeled $(a_1, U_1), \dots, (a_{|I_1|}, U_{|I_1|})$ (fixing an enumeration $I_1 = \{a_1, \dots, a_k\}$), remaining root children labeled $\mathit{empty}$, all deeper nodes labeled in $(\mathrm{RN}(\mathcal{T}_1) \times 2^{\mathrm{CN}(\mathcal{K}_1)}) \cup \{\mathit{empty}\}$, and $\mathit{empty}$ propagated downward. It encodes the forest interpretation $\mathcal{I}_{(T, L)}$ (`5-ucq-kbs.tex` L294–308; when $\mathrm{ind}(\mathcal{A}_1) = \emptyset$, take $\Delta^{\mathcal{I}_{(T, L)}} := \{d_0\} \cup \{x \in T \mid |x| > 1,\, L(x) \neq \mathit{empty}\}$, which represents every $\mathcal{I}_1 \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$ by taking the submodel generated from an arbitrary element $d_0 \in \Delta^{\mathcal{I}_1}$). Every $\mathcal{I}_1 \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$ is represented by a proper tree up to permutation of root children, and conversely every proper tree accepted by $\mathcal{A}_1$ yields a model in $\mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$.

Construct three 2-way alternating parity tree automata (2WAPAs):
1. **$\mathcal{A}_0$ (properness):** Checks the fixed enumeration $a_1, \dots, a_k$ on children $1, \dots, k$ of $\mathit{root}$, $\mathit{empty}$ on children $k+1, \dots, m$, valid labels deeper down, and downward propagation of $\mathit{empty}$. Number of states: $|Q_0| = k + 4 = O(|\mathcal{K}_1|)$, all with priority $0$.
2. **$\mathcal{A}_1$ ($\mathcal{I}_{(T,L)} \models \mathcal{K}_1$):** Exactly as in `5-ucq-kbs.tex` L374–450 (adding $\bigwedge_{A(a) \in \mathcal{A}_1} \bigvee_{i=1}^m (i, q^{a, A})$ to $\delta_1(q_0, \mathit{root})$ to enforce ABox concept assertions, where $A \in \mathrm{CN}(\mathcal{A}_1) \subseteq \mathrm{cl}(C_{\mathcal{T}_1})$; setting $\delta_1(q^\top, (x, U)) = \mathbf{true}$ and $\delta_1(q^\bot, (x, U)) = \mathbf{false}$; role assertions in $\mathcal{A}_1$ hold automatically by definition of $\mathcal{I}_{(T, L)}$). Number of states: $|Q_1| = 3 + (|I_1| + 1) \cdot |\mathrm{cl}(C_{\mathcal{T}_1})| + 2 \cdot |\mathrm{RN}(\mathcal{T}_1)| = O(|\mathcal{K}_1|^2)$, all with priority $0$.
3. **$\mathcal{A}_2$ ($\mathcal{I}_{\mathcal{K}_2}$ (con-)$\Sigma$-homomorphically embeds into $\mathcal{I}_{(T, L)}$ preserving $\mathrm{ind}(\mathcal{K}_2)$):**
   Let $V_2^{\mathrm{anon}} := V_2 \setminus \mathrm{ind}(\mathcal{A}_2)$ (the nodes $c_B$, plus $c_\top$ if $\mathrm{ind}(\mathcal{A}_2) = \emptyset$). Note $|V_2| = O(|\mathcal{K}_2|)$.
   Define $\mathcal{A}_2 = (Q_2, \Gamma, \delta_2, q_{0,2}, c_2)$ with
   $$Q_2 := \{q_{0,2}\} \cup \{q^{a, v} \mid a \in I_1,\; v \in V_2\} \cup \{q^{S, v} \mid S \in \mathrm{RN}(\mathcal{T}_1) \cup (\mathrm{RN}(\mathcal{T}_2) \cap \Sigma),\; v \in V_2^{\mathrm{anon}}\} \cup \{f^v \mid v \in V_2^{\mathrm{anon}}\}.$$
   Total states: $|Q_2| = O(|\mathcal{K}_1| \cdot |\mathcal{K}_2|)$.
   Priorities: $c_2(f^v) = 1$ for all $v \in V_2^{\mathrm{anon}}$, and $c_2(q) = 0$ for all other $q \in Q_2$ (a 2-priority Büchi condition).

   Transitions (for the **UCQ** case):
   - $\delta_2(q_{0,2}, \mathit{root})$ is the conjunction of:
     - $\bigvee_{i=1}^m (i, q^{a, a})$ for every $a \in \mathrm{ind}(\mathcal{A}_2) \cap \mathrm{ind}(\mathcal{A}_1)$;
     - $\bigvee_{i=1}^m (i, f^v)$ for every $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$ and every edge $(a, R, v) \in E_2$ with $R \notin \Sigma$ and $v \in V_2^{\mathrm{anon}}$ *(handles disconnected $\Sigma$-components reachable from $a \notin \mathrm{ind}(\mathcal{A}_1)$ via non-$\Sigma$ roles!)*;
     - $\bigvee_{i=1}^m (i, f^{c_\top})$ if $\mathrm{ind}(\mathcal{A}_2) = \emptyset$.
     *(An empty conjunction equals $\mathbf{true}$.)*
   - For $a \in I_1$ and $v \in V_2$, provided $L_2(v) \cap \Sigma \subseteq U$:
     $$\delta_2(q^{a, v}, (a, U)) := \bigwedge_{\substack{(v, R, w) \in E_2 \\ R \in \Sigma,\; w \in V_2^{\mathrm{anon}}}} \!\left( \bigvee_{i=1}^m (i, q^{R, w}) \lor \bigvee_{R(a, b) \in \mathcal{A}_1} (-1, q^{b, w}) \right) \;\land\; \bigwedge_{\substack{(v, R, w) \in E_2 \\ R \notin \Sigma,\; w \in V_2^{\mathrm{anon}}}} (0, f^w).$$
     *(Edges $(a, R, b) \in E_2$ with $a, b \in \mathrm{ind}(\mathcal{A}_2)$ and $R \in \Sigma$ are already satisfied by pre-check (1) and the top-level conjunct for $b$. Note every $R(a, b) \in \mathcal{A}_1$ satisfies $b \in \mathrm{ind}(\mathcal{A}_1) = I_1$, so $q^{b, w} \in Q_2$.)*
   - For $S \in \mathrm{RN}(\mathcal{T}_1)$ and $v \in V_2^{\mathrm{anon}}$, provided $L_2(v) \cap \Sigma \subseteq U$:
     $$\delta_2(q^{S, v}, (S, U)) := \bigwedge_{\substack{(v, R, w) \in E_2 \\ R \in \Sigma,\; w \in V_2^{\mathrm{anon}}}} \bigvee_{i=1}^m (i, q^{R, w}) \;\land\; \bigwedge_{\substack{(v, R, w) \in E_2 \\ R \notin \Sigma,\; w \in V_2^{\mathrm{anon}}}} (0, f^w).$$
   - For $v \in V_2^{\mathrm{anon}}$ and $x \in I_1 \cup \mathrm{RN}(\mathcal{T}_1)$:
     $$\delta_2(f^v, (x, U)) := (0, q^{x, v}) \lor \bigvee_{i=1}^m (i, f^v) \lor (-1, f^v), \qquad \delta_2(f^v, \mathit{root}) := \bigvee_{i=1}^m (i, f^v).$$
   - For $a \in I_1$ and $v \in V_2$: $\delta_2(q^{a, v}, \mathit{root}) := \bigvee_{i=1}^m (i, q^{a, v})$.
   - All other $(q, \gamma)$ have $\delta_2(q, \gamma) := \mathbf{false}$.

   For the **rUCQ** case, simply omit the states $f^v$, the $R \notin \Sigma$ conjuncts, the $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$ conjuncts, and the $\mathrm{ind}(\mathcal{A}_2) = \emptyset$ conjunct (making $\mathcal{A}_2$ a pure safety automaton with all priorities $0$).

   *Correctness of $\mathcal{A}_2$:* Identical to Lemma 31 of `1902.00014v1` (`5-ucq-kbs.tex` L564–614, PDF p. 25). An accepting run on a proper tree $(T, L)$ produces a $\Sigma$-homomorphism $h : \mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_{(T, L)}$ preserving $\mathrm{ind}(\mathcal{K}_2)$: every $a \in \mathrm{ind}(\mathcal{A}_2) \cap \mathrm{ind}(\mathcal{A}_1)$ maps to $a$; every tree node generated by an $R \in \Sigma$ edge maps along an $R$-edge in $\mathcal{I}_{(T, L)}$ (either to a child $(R, U')$ or across an assertion $R(a, b) \in \mathcal{A}_1$); every tree node generated by an $R \notin \Sigma$ edge (and every $c_\top$ when $\mathrm{ind}(\mathcal{A}_2) = \emptyset$, and every non-$\Sigma$ child of $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$) is routed via $f^w$, whose odd priority $1$ forces it to hit $(0, q^{x, w})$ at some node of $\mathcal{I}_{(T, L)}$ in finitely many steps (under `1902.00014v1`'s `min`-even parity condition, even a mixed cycle visiting both $q^{S, w}$ and $f^v$ infinitely often has minimum priority $\min(\{0, 1\}) = 0$, which is even and thus accepted). Note that if $a \in \mathrm{ind}(\mathcal{A}_2) \setminus \mathrm{ind}(\mathcal{A}_1)$, pre-checks (1) and (2) ensure $a$ has no $\Sigma$-concepts, no outgoing $\Sigma$-roles, and no *incoming* $\Sigma$-ABox edges $R(b, a)$ (and forest anonymous nodes have no edges back into the ABox), so $a$ is completely isolated in the $\Sigma$-reduct and cannot participate in any $\Sigma$-atom of any query (recall free variables occur in the query body). Conversely, any (con-)$\Sigma$-homomorphism $h : \mathcal{I}_{\mathcal{K}_2} \to \mathcal{I}_{(T, L)}$ preserving $\mathrm{ind}(\mathcal{K}_2)$ guides an accepting run of $\mathcal{A}_2$ directly (routing each $f^w$ along the unique shortest tree path to the node $h(u)$).

### 3.3. Complementation, intersection, and $\mathrm{EXPTIME}$ bound
By Theorem 29 of `1902.00014v1` (PDF p. 22; Vardi 1998, *ICALP 1998*, LNCS **1443**:628–641):
- Complement $\mathcal{A}_2$ to $\overline{\mathcal{A}_2}$ by dualizing $\delta_2$ ($\land \leftrightarrow \lor$, $\mathbf{true} \leftrightarrow \mathbf{false}$) and shifting priorities by $+1$: set $c'_2(f^v) = 2$ and $c'_2(q) = 1$ for all $q \neq f^v$ (a 2-priority **co-Büchi** condition $\{1, 2\}$ under `min`-even parity: accept iff priority $1$ is visited only finitely often on every infinite branch, i.e., every infinite branch stays in $\{f^v\}$ from some point on; $|Q(\overline{\mathcal{A}_2})| = |Q_2|$). Check: a mixed cycle visiting both $q^{S, w}$ and $f^v$ infinitely often has $\min(\{1, 2\}) = 1$ (odd, rejected by $\overline{\mathcal{A}_2}$), matching $\min(\{0, 1\}) = 0$ (even, accepted by $\mathcal{A}_2$), while an infinite tail inside $\{f^v\}$ has $\min(\{2\}) = 2$ (even, accepted by $\overline{\mathcal{A}_2}$), matching $\min(\{1\}) = 1$ (odd, rejected by $\mathcal{A}_2$).
- Form $\mathcal{A} := \mathcal{A}_0 \cap \mathcal{A}_1 \cap \overline{\mathcal{A}_2}$ by taking the disjoint union of state sets plus one fresh start state $q_{\mathrm{start}}$ with $\delta(q_{\mathrm{start}}, \mathit{root}) = \delta_0(q_{0,0}, \mathit{root}) \land \delta_1(q_{0,1}, \mathit{root}) \land \delta_{\overline{2}}(q_{0,2}, \mathit{root})$ and priority $0$ on $Q_0 \cup Q_1 \cup \{q_{\mathrm{start}}\}$ (since no transition ever returns from $\overline{\mathcal{A}_2}$ to $Q_0 \cup Q_1$, every branch staying in $Q_0 \cup Q_1$ sees only priority $0$, while every branch entering $\overline{\mathcal{A}_2}$ sees only $\{1, 2\}$).
- Then $\mathcal{L}(\mathcal{A}) = \emptyset \iff \mathcal{K}_1$ $\Sigma$-(r)UCQ entails $\mathcal{K}_2$.
- **Exact complexity check:**
  - State count: $n := |Q(\mathcal{A})| = 1 + |Q_0| + |Q_1| + |Q_2| = O(|\mathcal{K}_1|^2 + |\mathcal{K}_1| \cdot |\mathcal{K}_2|)$ (**polynomial**).
  - Priorities: $d := 3$ (priorities $\{0, 1, 2\}$ overall on $\mathcal{A}$, and $\{1, 2\}$ co-Büchi on $\overline{\mathcal{A}_2}$; **constant**). Setting priority $2$ instead of $0$ on $Q_0 \cup Q_1 \cup \{q_{\mathrm{start}}\}$ even makes $\mathcal{A}$ itself a 2-priority co-Büchi automaton (`2WACA`, priorities $\{1, 2\}$).
  - Tree arity: $m = \max(|\mathcal{T}_1|, |I_1|, 1) = O(|\mathcal{K}_1|)$ (**polynomial**).
  - Alphabet size: $|\Gamma| = 2 + (|I_1| + |\mathrm{RN}(\mathcal{T}_1)|) \cdot 2^{|\mathrm{CN}(\mathcal{T}_1)|} = 2^{O(|\mathcal{K}_1|)}$ (**single exponential**).
  - Each transition formula $\delta(q, \gamma)$ has size $O(|\mathcal{K}_1| + |\mathcal{K}_2|)$, so $|\delta| = \mathrm{poly}(|\mathcal{K}_1|, |\mathcal{K}_2|) \cdot |\Gamma| = 2^{O(|\mathcal{K}_1|)}$.
  - By Theorem 29(3) of `1902.00014v1` / Vardi (1998) Theorem 4.2, emptiness of a 2WAPA with $n$ states and constant priority index $d = 2$ (a 2WACA) over $m$-ary $\Gamma$-labeled trees runs in time single-exponential in $n$ (converting to an equivalent nondeterministic parity/Büchi tree automaton of size $|S_{\mathcal{N}}| = 2^{O(n^2)}$, independent of $|\Gamma|$, with $|\delta_{\mathcal{N}}| \le |\Gamma| \cdot |S_{\mathcal{N}}|^{m+1} = 2^{O(|\mathcal{K}_1| + m n^2)}$, and solving emptiness in time polynomial in $|S_{\mathcal{N}}|$ and $|\delta_{\mathcal{N}}|$).
  - Total runtime: $2^{O(\mathrm{poly}(|\mathcal{K}_1|, |\mathcal{K}_2|))} \in \mathrm{EXPTIME}$. $\square$

*(In the rUCQ case, $\mathcal{A}_2$ has priority $0$ everywhere, so $\overline{\mathcal{A}_2}$ has $c'_2(q) = 1$ everywhere — a pure alternating reachability condition where every accepting branch terminates at $\mathbf{true}$ in finitely many steps — still a 2-priority 2WACA with $n = O(|\mathcal{K}_1|^2 + |\mathcal{K}_1| \cdot |\mathcal{K}_2|)$, hence $\mathrm{EXPTIME}$.)*

---

## 4. Proof of Theorem 2 ($\mathcal{EL}$-to-$\mathcal{ALC}$ KB Entailment is $\mathrm{EXPTIME}$-Complete)

Let $\mathcal{K}_2 = (\mathcal{T}_2, \mathcal{A}_2)$ be an $\mathcal{EL}$ KB, $\mathcal{K}_1 = (\mathcal{T}_1, \mathcal{A}_1)$ a consistent $\mathcal{ALC}$ KB, and $\Sigma$ a signature. Again, assume WLOG that $A \sqsubseteq A \in \mathcal{T}_1$ for every $A \in \mathrm{CN}(\mathcal{A}_1)$, so $\mathrm{CN}(\mathcal{T}_1) = \mathrm{CN}(\mathcal{K}_1)$ and $\mathrm{CN}(\mathcal{A}_1) \subseteq \mathrm{cl}(C_{\mathcal{T}_1})$.

### 4.1. Model-theoretic characterization
By Theorem 34 of `1902.00014v1` (PDF p. 26) and Lemma 1 (universality of $\mathcal{I}_{\mathcal{K}_2}$), $\mathcal{K}_2$ $\Sigma$-(r)UCQ entails $\mathcal{K}_1$ iff there exists a model $\mathcal{I}_1 \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$ that (con-)$\Sigma$-homomorphically embeds into $\mathcal{I}_{\mathcal{K}_2}$ preserving $\mathrm{ind}(\mathcal{K}_1)$ — equivalently, into the finite reachable generating graph $G_{\mathcal{K}_2}^{\mathrm{reach}} = (V_2, L_2, E_2)$ preserving $\mathrm{ind}(\mathcal{K}_1)$ (by the lifting observation after Lemma 1, since $\mathcal{I}_1$ is forest-shaped, $G_{\mathcal{K}_2}^{\mathrm{reach}}$ has no edges from $V_2^{\mathrm{anon}}$ to $\mathrm{ind}(\mathcal{A}_2)$, and every $v \in V_2$ occurs in $\mathcal{I}_{\mathcal{K}_2}$).

### 4.2. $\mathrm{EXPTIME}$ upper bound (greatest-fixpoint type elimination)
First, construct $G_{\mathcal{K}_2}^{\mathrm{reach}} = (V_2, L_2, E_2)$ in polynomial time (Section 2).
Check pre-condition (1): if there is $R(a, b) \in \mathcal{A}_1 \setminus \mathcal{A}_2$ with $R \in \Sigma$, return **NO** (as $\mathcal{I}_{\mathcal{K}_2}$ contains no extra edges between named individuals).

Compute in single-exponential time in $|\mathcal{K}_1|$ (exactly as in `1902.00014v1/5-ucq-kbs.tex` L452–471):
- the set $\mathsf{types}(\mathcal{T}_1)$ of all $\mathcal{T}_1$-types ($|\mathsf{types}(\mathcal{T}_1)| \le 2^{|\mathrm{cl}(C_{\mathcal{T}_1})|}$);
- for each $t \in \mathsf{types}(\mathcal{T}_1)$ and $\exists R.C \in t$, the set $\mathrm{succ}_{\exists R.C}(t)$ of $\exists R.C$-witness types $s \in \mathsf{types}(\mathcal{T}_1)$ (such that $C \in s$ and $\bigsqcap t \sqcap \exists R.(\bigsqcap s)$ is satisfiable w.r.t. $\mathcal{T}_1$);
- the set $\mathsf{compl}(\mathcal{K}_1)$ of all completions $\tau : \mathrm{ind}(\mathcal{A}_1) \to \mathsf{types}(\mathcal{T}_1)$ of $\mathcal{K}_1$ ($|\mathsf{compl}(\mathcal{K}_1)| \le |\mathsf{types}(\mathcal{T}_1)|^{|\mathrm{ind}(\mathcal{A}_1)|} = 2^{O(|\mathcal{K}_1|^2)}$, each verified via $\mathcal{ALC}$ KB consistency in $\mathrm{EXPTIME}$).

Now compute the greatest fixpoint $W^* \subseteq \mathsf{types}(\mathcal{T}_1) \times V_2$ of the following monotone operator:
- **Initialize:**
  $$W_0 := \{(t, v) \in \mathsf{types}(\mathcal{T}_1) \times V_2 \mid (t \cap \mathrm{CN}(\mathcal{K}_1) \cap \Sigma) \subseteq L_2(v)\}.$$
- **Step ($W_{i+1}$ from $W_i$):** retain $(t, v) \in W_i$ iff for every $\exists R.C \in t$:
  - if $R \in \Sigma$: there exist $s \in \mathrm{succ}_{\exists R.C}(t)$ and $(v, R, v') \in E_2$ with $(s, v') \in W_i$;
  - if $R \notin \Sigma$ (**UCQ** case): there exist $s \in \mathrm{succ}_{\exists R.C}(t)$ and some $v' \in V_2$ with $(s, v') \in W_i$;
  - if $R \notin \Sigma$ (**rUCQ** case): no condition (since $\mathrm{succ}_{\exists R.C}(t) \neq \emptyset$ for every $t \in \mathsf{types}(\mathcal{T}_1)$).

Finally, accept (**YES**) iff:
- *If $\mathrm{ind}(\mathcal{A}_1) \neq \emptyset$:* there exists $\tau \in \mathsf{compl}(\mathcal{K}_1)$ such that:
  1. for every $a \in \mathrm{ind}(\mathcal{A}_1) \cap \mathrm{ind}(\mathcal{A}_2)$, $(\tau(a), a) \in W^*$;
  2. for every $a \in \mathrm{ind}(\mathcal{A}_1) \setminus \mathrm{ind}(\mathcal{A}_2)$: $\tau(a)$ contains no $\Sigma$-concept name and no $\exists R.C$ with $R \in \Sigma$, and (in the **UCQ** case only) for every $\exists R.C \in \tau(a)$ (so $R \notin \Sigma$) there exist $s \in \mathrm{succ}_{\exists R.C}(\tau(a))$ and $v' \in V_2$ with $(s, v') \in W^*$.
- *If $\mathrm{ind}(\mathcal{A}_1) = \emptyset$:*
  - in the **UCQ** case: $W^* \neq \emptyset$;
  - in the **rUCQ** case: always **YES** (since $\mathcal{K}_1$ is consistent and no query is rooted when there are no named individuals to anchor free variables).

*Correctness:*
- ($\Rightarrow$) Given $\mathcal{I}_1 \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$ and a (con-)$\Sigma$-homomorphism $h : \mathcal{I}_1 \to G_{\mathcal{K}_2}^{\mathrm{reach}}$ preserving $\mathrm{ind}(\mathcal{K}_1)$, set $\tau(a) := \mathrm{tp}_{\mathcal{I}_1}(a)$ and let $W_{\mathcal{I}_1} := \{(\mathrm{tp}_{\mathcal{I}_1}(u), h(u)) \mid u \in \mathrm{dom}(h)\}$. Clearly $W_{\mathcal{I}_1}$ is a post-fixpoint of the elimination operator ($W_{\mathcal{I}_1} \subseteq F(W_{\mathcal{I}_1})$ and $W_{\mathcal{I}_1} \subseteq W_0$), so by Knaster–Tarski $W_{\mathcal{I}_1} \subseteq W^*$, and conditions (1)–(2) (or $W^* \neq \emptyset$) hold. (Note: for $a \in \mathrm{ind}(\mathcal{A}_1) \setminus \mathrm{ind}(\mathcal{A}_2)$, $\mathcal{K}_1$ cannot entail any $\Sigma$-concept or $\exists y. R(a, y)$ with $R \in \Sigma$ at $a$, else $\mathcal{K}_2$ would violate `3-entailment.tex` L12 since $a \notin \mathrm{ind}(\mathcal{K}_2)$.)
- ($\Leftarrow$) Given a witness $\tau$ (or $(t_0, v_0) \in W^*$ when $\mathrm{ind}(\mathcal{A}_1) = \emptyset$), coinductively unravel a forest interpretation $\mathcal{I}_1 \in \mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$ together with a (con-)$\Sigma$-homomorphism $h : \mathcal{I}_1 \to G_{\mathcal{K}_2}^{\mathrm{reach}}$: start at each $a \in \mathrm{ind}(\mathcal{A}_1)$ with type $\tau(a)$ (mapped to $a$ if $a \in \mathrm{ind}(\mathcal{A}_2)$; if $a \in \mathrm{ind}(\mathcal{A}_1) \setminus \mathrm{ind}(\mathcal{A}_2)$, pre-check (1) rules out incoming $\Sigma$-ABox edges $R(b, a)$, condition (2) rules out $\Sigma$-concepts and outgoing $\Sigma$-roles at $a$, and forest anonymous nodes have no edges back into the ABox, so $a$ is completely isolated in the $\Sigma$-reduct and may be mapped arbitrarily while participating in no $\Sigma$-query atom), and whenever a node $u$ of type $t$ paired with $v \in V_2$ needs an $\exists R.C \in t$ witness, pick the surviving $(s, v') \in W^*$ (with $(v, R, v') \in E_2$ if $R \in \Sigma$, or any $v' \in V_2$ if $R \notin \Sigma$) and add an $R$-child of $u$ with type $s$ mapped to $v'$ (in the rUCQ case with $R \notin \Sigma$, attach any $\mathcal{T}_1$-model tree rooted at some $s \in \mathrm{succ}_{\exists R.C}(t)$, leaving it outside $\mathrm{dom}(h)$). Because every $(t, v) \in W^*$ satisfies the local $\Sigma$-concept condition and every $\exists R.C$ edge with $R \in \Sigma$ matches an edge of $E_2$, the resulting $\mathcal{I}_1$ is in $\mathrm{Mod}^{\it bo}_{\mathcal{K}_1}$ and $h$ is a valid (con-)$\Sigma$-homomorphism into $G_{\mathcal{K}_2}^{\mathrm{reach}}$ preserving $\mathrm{ind}(\mathcal{K}_1)$ (which lifts to $\mathcal{I}_{\mathcal{K}_2}$ as noted after Lemma 1).

*Runtime:* $|W_0| \le 2^{|\mathrm{cl}(C_{\mathcal{T}_1})|} \cdot O(|\mathcal{K}_2|)$, so the fixpoint terminates in at most $|W_0|$ rounds, each taking time $\mathrm{poly}(|W_0|, |\mathcal{K}_1|, |\mathcal{K}_2|) = 2^{O(\mathrm{poly}(|\mathcal{K}_1|, |\mathcal{K}_2|))}$. Checking all $\tau \in \mathsf{compl}(\mathcal{K}_1)$ takes time $2^{O(|\mathcal{K}_1|^2)} \cdot 2^{O(\mathrm{poly}(|\mathcal{K}_1|))}$. Hence the entire algorithm runs in **$\mathrm{EXPTIME}$**. $\square$

---

## 5. $\mathrm{EXPTIME}$-Hardness (Theorems 1, 2, and Corollary 3)

We reduce from $\mathcal{ALC}$ concept satisfiability with respect to a general TBox ($\mathrm{EXPTIME}$-complete, by the PDL correspondence of Schild, *IJCAI 1991*, pp. 466–470 together with `EXPTIME`-completeness of PDL, Fischer & Ladner, *JCSS* **18**(2):194–211, 1979 and Pratt, *FOCS 1979*, pp. 115–122). Given an $\mathcal{ALC}$ TBox $\mathcal{T}$ and a concept name $A \in \mathrm{CN}(\mathcal{T})$, let $G, B$ be fresh concept names not occurring in $\mathrm{CN}(\mathcal{T}) \cup \{A\}$, and define the $\mathcal{ALC}$ TBox:
$$\mathcal{T}_1 := \{G \sqcap C \sqsubseteq D \mid C \sqsubseteq D \in \mathcal{T}\} \cup \{G \sqsubseteq \forall R.G \mid R \in \mathrm{RN}(\mathcal{T})\} \cup \{A \sqcap \neg G \sqsubseteq B\},$$
and the $\mathcal{ALC}$ KB $\mathcal{K}_1 := (\mathcal{T}_1, \{A(a)\})$.

**Claim 1 (Always consistent).** $\mathcal{K}_1$ is always consistent: take a singleton domain $\{a\}$ with $A^{\mathcal{I}} = B^{\mathcal{I}} = \{a\}$, $G^{\mathcal{I}} = \emptyset$, and all other concept/role names empty. Every axiom $G \sqcap C \sqsubseteq D$ and $G \sqsubseteq \forall R.G$ holds vacuously, $A \sqcap \neg G \sqsubseteq B$ holds because $a \in B^{\mathcal{I}}$, and $A(a)$ holds.

**Claim 2 (Exact characterization of $\mathcal{K}_1 \models B(a)$).** $\mathcal{K}_1 \models B(a) \iff A$ is unsatisfiable w.r.t. $\mathcal{T}$.
- ($\Leftarrow$) Suppose $A$ is unsatisfiable w.r.t. $\mathcal{T}$, and let $\mathcal{I}$ be any model of $\mathcal{K}_1$. If $a^{\mathcal{I}} \in G^{\mathcal{I}}$, let $\mathcal{J}$ be the subinterpretation of $\mathcal{I}$ induced by the nonempty set $G^{\mathcal{I}}$. Because $G \sqsubseteq \forall R.G$ holds for all $R \in \mathrm{RN}(\mathcal{T})$, every $R^{\mathcal{I}}$-successor of any $d \in G^{\mathcal{I}}$ belongs to $G^{\mathcal{I}}$; by structural induction on $\mathcal{ALC}$ concepts over $\mathrm{RN}(\mathcal{T})$, $d \in E^{\mathcal{J}} \iff d \in E^{\mathcal{I}}$ for all $d \in G^{\mathcal{I}}$. Hence $\mathcal{J} \models \mathcal{T}$ and $a^{\mathcal{I}} \in A^{\mathcal{J}}$, contradicting unsatisfiability of $A$. Thus $a^{\mathcal{I}} \notin G^{\mathcal{I}}$, so $A \sqcap \neg G \sqsubseteq B$ forces $a^{\mathcal{I}} \in B^{\mathcal{I}}$.
- ($\Rightarrow$) Conversely, if $\mathcal{J} \models \mathcal{T}$ has $d_0 \in A^{\mathcal{J}}$, take the $\mathrm{sig}(\mathcal{K}_1)$-reduct of $\mathcal{J}$ (setting stray concepts/roles outside $\mathrm{sig}(\mathcal{T}) \cup \{A\}$ empty) and extend it by setting $a^{\mathcal{J}} := d_0$, $G^{\mathcal{J}} := \Delta^{\mathcal{J}}$, and $B^{\mathcal{J}} := \emptyset$. This satisfies $\mathcal{K}_1$ with $a^{\mathcal{J}} \notin B^{\mathcal{J}}$, so $\mathcal{K}_1 \not\models B(a)$.

Now let $\Sigma := \{A, B\}$ (all four problems share this 3-line reduction!):
1. **$\mathcal{ALC}$-to-$\mathcal{EL}$ $\Sigma$-(r)UCQ/(r)CQ (and full-signature) entailment:** Set $\mathcal{K}_2 := (\emptyset, \{A(a), B(a)\}) \in \mathcal{EL}$. Then $\mathcal{K}_1$ $\Sigma$-(r)UCQ entails $\mathcal{K}_2$ (and full-signature (r)UCQ entails $\mathcal{K}_2$) iff $\mathcal{K}_1 \models B(a)$ iff $A$ is unsatisfiable w.r.t. $\mathcal{T}$ (since $\mathcal{I}_{\mathcal{K}_2}$ has singleton domain $\{a\}$ with $L(a) = \{A, B\}$ and no role edges).
2. **$\mathcal{EL}$-to-$\mathcal{ALC}$ $\Sigma$-(r)UCQ entailment:** Set $\mathcal{K}'_2 := (\emptyset, \{A(a)\}) \in \mathcal{EL}$. If $A$ is unsatisfiable w.r.t. $\mathcal{T}$, then $\mathcal{K}_1 \models B(a)$ while $\mathcal{K}'_2 \not\models B(a)$, so $\mathcal{K}'_2$ does not $\Sigma$-(r)UCQ entail $\mathcal{K}_1$. If $A$ is satisfiable w.r.t. $\mathcal{T}$, take the $\mathrm{sig}(\mathcal{K}_1)$-reduct model $\mathcal{I}_1 \models \mathcal{K}_1$ with $B^{\mathcal{I}_1} = \emptyset$ from Claim 2; since $\Sigma = \{A, B\}$ has no roles, the constant map $h(d) = a$ is a $\Sigma$-homomorphism from $\mathcal{I}_1$ to $\mathcal{I}_{\mathcal{K}'_2}$ preserving $a$, so $\mathcal{K}'_2$ $\Sigma$-(r)UCQ entails $\mathcal{K}_1$.
   *(For **full-signature** $\mathcal{EL}$-to-$\mathcal{ALC}$ entailment: set $\mathcal{K}^{\mathrm{full}}_2 := (\emptyset, \{A(a), G(a)\} \cup \{C(a) \mid C \in \mathrm{CN}(\mathcal{T})\} \cup \{R(a, a) \mid R \in \mathrm{RN}(\mathcal{T})\}) \in \mathcal{EL}$; the same constant map $h(d) = a$ from the $\mathrm{sig}(\mathcal{K}_1)$-reduct $\mathcal{I}_1$ is a full-signature homomorphism iff $B^{\mathcal{I}_1} = \emptyset$!)*
3. **$\mathcal{ALC}$ and $\mathcal{EL}$ KB $\Sigma$-(r)UCQ inseparability (Corollary 3):** Set $\mathcal{K}_2 := (\emptyset, \{A(a), B(a)\}) \in \mathcal{EL}$ and $\Sigma := \{A, B\}$. The constant map $h(d) = a$ is *always* a $\Sigma$-homomorphism from any model of $\mathcal{K}_1$ to $\mathcal{I}_{\mathcal{K}_2}$ (since $a \in A^{\mathcal{I}_{\mathcal{K}_2}} \cap B^{\mathcal{I}_{\mathcal{K}_2}}$ and $\Sigma$ has no roles), so $\mathcal{K}_2$ always $\Sigma$-(r)UCQ entails $\mathcal{K}_1$. Thus $\mathcal{K}_1$ and $\mathcal{K}_2$ are $\Sigma$-(r)UCQ inseparable iff $\mathcal{K}_1$ $\Sigma$-(r)UCQ entails $\mathcal{K}_2$ iff $A$ is unsatisfiable w.r.t. $\mathcal{T}$. $\square$

*(All reductions run in linear time and logspace, and both KBs are always consistent.)*

---

## 6. Exact Verification (`verify.py`)

`targets/botoeva-1902.00014-alc-el-ucq-exptime/verify.py` (pure Python stdlib, zero floating point, self-AST-audited) checks:
1. `suite_0_ast_audit`: verifies zero forbidden constructs.
2. `suite_1_el_canonical_model`: implements $\mathcal{EL}$ normal-form saturation + $G_{\mathcal{K}}^{\mathrm{reach}}$, checks satisfaction of all axioms/assertions, verifies reachability pruning (preventing unreachable $\Sigma$-concepts from firing Boolean queries), and verifies $|V_2| \le |\mathrm{ind}(\mathcal{A}_2)| + |\mathrm{CN}(\mathcal{T}'_2)| + 1$.
3. `suite_2_el_to_alc_vs_naive`: implements the exact greatest-fixpoint solver on $\mathsf{types}(\mathcal{T}_1) \times V_2$ + $\mathsf{compl}(\mathcal{K}_1)$ and checks exact answers across 16 tricky cases (incl. `R ∉ Σ` jumps, empty ABoxes, `a ∈ ind(A_1) \ ind(A_2)`, `A ⊑ B ⊔ C`, `∀R.B`, self-loops, and cycles).
4. `suite_3_alc_to_el_2waba`: builds the exact 2WACA $\mathcal{A} = \mathcal{A}_0 \cap \mathcal{A}_1 \cap \overline{\mathcal{A}_2}$ metadata (with $\mathrm{CN}(\mathcal{A}_1)$ included in `cl1`), verifies exact state-count bound $|Q| = O(|\mathcal{K}_1|^2 + |\mathcal{K}_1| \cdot |\mathcal{K}_2|)$ (with $q^{S, v}$ indexed over $\mathrm{RN}(\mathcal{T}_1) \cup (\mathrm{RN}(\mathcal{T}_2) \cap \Sigma)$) and co-Büchi priorities $\{1, 2\}$ under `min`-even parity, and verifies exact acceptance/rejection across 18 tricky cases via the exact finite game solver (fixed to enforce ABox role assertions in global $H$-blocking and simultaneous `H | B` blocking; includes `a ∈ ind(A_2) \ ind(A_1)` with `R ∉ Σ, B ∈ Σ`, infinite `R ∈ Σ` and `R ∉ Σ` cycles, `ind(A_1) = ∅`, `ind(A_2) = ∅`, `R(a, b) ∈ A_2 \ A_1`, and both ABox-edge global-$H$-blocking regressions).
5. `suite_4_exptime_hardness`: verifies the $G$-relativized $\mathcal{ALC}$ satisfiability reduction (consistency always holds, exact equivalence for `ALC→EL`, `EL→ALC`, `ALC↔EL` inseparability, and full-signature entailment) on 6 $\mathcal{ALC}$ TBoxes (3 sat, 3 unsat).
6. `suite_5_scaling`: verifies polynomial state count $|Q(\mathcal{A})|$ and single-exponential type-space size $|W_0|$ as $|\mathcal{K}_1|, |\mathcal{K}_2|$ scale ($n = 1, 2, 4, 8$).

---

## 7. References

- `[1]` E. Botoeva, C. Lutz, V. Ryzhikov, F. Wolter, and M. Zakharyaschev, *Query inseparability for $\mathcal{ALC}$ ontologies*, *Artificial Intelligence* **272**:1–51, July 2019 (`doi:10.1016/j.artint.2018.09.003`; `arXiv:1902.00014v1`). Preliminary version: *Proc. 25th IJCAI*, pp. 1001–1006, 2016 (`arXiv:1604.04164v2`).
- `[2]` F. Baader, S. Brandt, and C. Lutz, *Pushing the $\mathcal{EL}$ envelope*, *Proc. 19th IJCAI*, pp. 364–368, 2005.
- `[3]` C. Lutz and F. Wolter, *Deciding inseparability and conservative extensions in the description logic $\mathcal{EL}$*, *J. Symbolic Comput.* **45**(2):194–228, Feb 2010 (`doi:10.1016/j.jsc.2008.10.007`).
- `[4]` M. Y. Vardi, *Reasoning about the past with two-way automata*, *Proc. 25th ICALP*, *LNCS* **1443**:628–641, 1998 (`doi:10.1007/BFb0055090`).
- `[5]` K. Schild, *A correspondence theory for terminological logics: Preliminary report*, *Proc. 12th IJCAI*, pp. 466–470, 1991.
- `[6]` M. J. Fischer and R. E. Ladner, *Propositional dynamic logic of regular programs*, *J. Comput. Syst. Sci.* **18**(2):194–211, April 1979 (`doi:10.1016/0022-0000(79)90046-1`).
- `[7]` V. R. Pratt, *Models of program logics*, *Proc. 20th FOCS*, pp. 115–122, Oct 1979 (`doi:10.1109/SFCS.1979.24`).
